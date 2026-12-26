// A passive Wi-Fi capture for paper 2: an ESP32 in promiscuous mode on one channel keeps the frames
// to and from a list of devices, given over USB at run time and never stored, and streams them over
// USB as compact binary records. It never transmits (Wi-Fi mode NULL).
//
// Host -> board, text lines at SNIFF_BAUD:
//   C <channel>                       listen on this channel (20 MHz)
//   M <aa:bb:cc:dd:ee:ff> <role>      add an address: role 0 the access point, 1 a device, 2 a device
//                                     whose own RTS, CTS and ACK are not kept (at most 16)
//   R                                 forget the addresses
//   G, X                              start, stop keeping frames
//   ?                                 a status line
// Board -> host: records [0xA5][kind][n][n bytes][XOR of the n + 3 bytes before]
//   'F' a frame: rx time (us, the Wi-Fi clock) u32; frame control u8 u8; addr1, addr2 as indices
//       (0-15 the list, 0xFE a group address, 0xFF another, 0xFD none) u8 u8; duration u16;
//       sequence control u16 (BA, BAR: the starting sequence control); QoS control u16 (BA, BAR:
//       the BA control); PSDU length u16; PHY u8 (sig_mode << 6 | cwb << 5 | sgi << 4 |
//       aggregation << 3 | stbc << 1 | fec); rate (non-HT) or MCS u8; RSSI i8; A-MPDU count u8;
//       esp_timer at the callback, its low 32 bits (us: the rx time is not kept fresh for 11b
//       frames) u32; then 8 bytes for a compressed BA (its bitmap) or an action frame (its first
//       body bytes). (Before 25 December 2026, 19:30, records had no callback time.)
//   'R' an RTS: rx time u32; addr1, addr2 u8 u8; duration u16; PHY u8; rate or MCS u8; RSSI i8;
//       callback time u32
//   'A' a CTS or an ACK: rx time u32; frame control's first byte u8; addr1 u8; PHY u8; rate or MCS u8;
//       RSSI i8; callback time u32
//   'T' every second: esp_timer now i64; the latest frame's rx time u32 and esp_timer at its callback i64
//   'S' every second: frames seen, kept, dropped (buffer full), the buffer's free bytes, u32 each
//   'L' a text line
// A frame is kept if either address is a device of the list, or if it is a beacon of the access point;
// an RTS, CTS or ACK only if an address is a role 1 device's, or (CTS, ACK) the access point's (from
// any station: whose they are comes from their timing); a CF-End or CF-End+CF-Ack (as 'F') if its
// BSSID (TA) is listed (from the F10 capture on, 25 December 2026; F9's firmware did not see them).
#include <Arduino.h>
#include <esp_timer.h>
#include <esp_wifi.h>
#include <freertos/ringbuf.h>

#ifndef SNIFF_BAUD
#define SNIFF_BAUD 921600
#endif

static const uint8_t SYNC = 0xA5;
static const int MAX_MACS = 16;
static RingbufHandle_t rb;
static uint8_t macs[MAX_MACS][6];
static uint8_t roles[MAX_MACS];
static volatile int nmacs = 0;
static volatile bool running = false;
static volatile uint32_t seen = 0, kept = 0, dropped = 0;
static volatile uint32_t last_rx = 0;
static volatile int64_t last_cb = 0;
static int channel = 1;

static void put(uint8_t kind, const uint8_t *p, uint8_t n) {
  uint8_t b[64];
  b[0] = SYNC;
  b[1] = kind;
  b[2] = n;
  memcpy(b + 3, p, n);
  uint8_t x = 0;
  for (int i = 0; i < n + 3; i++) x ^= b[i];
  b[n + 3] = x;
  if (xRingbufferSend(rb, b, n + 4, 0) != pdTRUE) dropped++;
}

static void line(const char *s) {
  size_t n = strlen(s);
  put('L', (const uint8_t *)s, n > 60 ? 60 : n);
}

static inline uint8_t index_of(const uint8_t *a) {
  if (a[0] & 1) return 0xFE;
  int n = nmacs;
  for (int i = 0; i < n; i++)
    if (memcmp(a, macs[i], 6) == 0) return i;
  return 0xFF;
}

static inline bool device(uint8_t i) { return i < MAX_MACS && i < nmacs && roles[i] >= 1; }
static inline bool full(uint8_t i) { return i < MAX_MACS && i < nmacs && roles[i] == 1; }

static void on_rx(void *buf, wifi_promiscuous_pkt_type_t type) {
  const wifi_promiscuous_pkt_t *pk = (const wifi_promiscuous_pkt_t *)buf;
  const wifi_pkt_rx_ctrl_t *rx = &pk->rx_ctrl;
  seen++;
  const int64_t cb = esp_timer_get_time();
  last_rx = rx->timestamp;
  last_cb = cb;
  if (!running) return;
  const int len = rx->sig_len;
  const uint8_t *f = pk->payload;
  if (len < 14) return;
  const uint8_t fc0 = f[0], fc1 = f[1];
  const uint8_t ftype = (fc0 >> 2) & 3, sub = fc0 >> 4;
  const bool ra_only = ftype == 1 && (sub == 12 || sub == 13);
  const uint8_t a1 = index_of(f + 4);
  const uint8_t a2 = ra_only ? 0xFD : (len >= 20 ? index_of(f + 10) : 0xFD);
  const bool beacon = ftype == 0 && sub == 8 && a2 < nmacs && roles[a2] == 0;
  const bool to_ap = ra_only && a1 < nmacs && roles[a1] == 0;
  const bool rts = ftype == 1 && sub == 11;
  // A CF-End (or CF-End+CF-Ack) ends a TXOP early and resets the NAV of those that hear it; kept
  // when its BSSID (TA) is a listed address, the access point's included
  const bool cfend = ftype == 1 && (sub == 14 || sub == 15) && a2 < nmacs;
  // RTS, CTS and ACK: kept for full devices (role 1) and to the access point; the others: for any device
  if (rts || ra_only ? !(full(a1) || full(a2) || to_ap) : !(device(a1) || device(a2) || beacon || cfend)) return;
  uint8_t r[40];
  int n = 0;
  const uint32_t ts = rx->timestamp;
  const uint32_t cb32 = (uint32_t)cb;
  const uint8_t phy = (rx->sig_mode << 6) | (rx->cwb << 5) | (rx->sgi << 4) | (rx->aggregation << 3) |
                      ((rx->stbc & 3) << 1) | rx->fec_coding;
  const uint8_t rate = rx->sig_mode ? rx->mcs : rx->rate;
  memcpy(r + n, &ts, 4); n += 4;
  if (rts || ra_only) {  // compact: 'R' RTS (both addresses, duration), 'A' CTS or ACK (its subtype in fc0)
    if (rts) {
      r[n++] = a1;
      r[n++] = a2;
      r[n++] = f[2];
      r[n++] = f[3];
    } else {
      r[n++] = fc0;
      r[n++] = a1;
    }
    r[n++] = phy;
    r[n++] = rate;
    r[n++] = (uint8_t)(int8_t)rx->rssi;
    memcpy(r + n, &cb32, 4); n += 4;
    put(rts ? 'R' : 'A', r, n);
    kept++;
    return;
  }
  r[n++] = fc0;
  r[n++] = fc1;
  r[n++] = a1;
  r[n++] = a2;
  r[n++] = f[2];
  r[n++] = f[3];
  uint16_t seq = 0, qos = 0;
  if (ftype == 1 && (sub == 8 || sub == 9) && len >= 24) {
    qos = f[16] | f[17] << 8;
    seq = f[18] | f[19] << 8;
  } else if (ftype != 1 && len >= 28) {
    seq = f[22] | f[23] << 8;
    if (ftype == 2 && (sub & 8)) {
      const int off = (fc1 & 3) == 3 ? 30 : 24;
      if (len >= off + 6) qos = f[off] | f[off + 1] << 8;
    }
  }
  memcpy(r + n, &seq, 2); n += 2;
  memcpy(r + n, &qos, 2); n += 2;
  const uint16_t l = len;
  memcpy(r + n, &l, 2); n += 2;
  r[n++] = phy;
  r[n++] = rate;
  r[n++] = (uint8_t)(int8_t)rx->rssi;
  r[n++] = rx->ampdu_cnt;
  memcpy(r + n, &cb32, 4); n += 4;
  if (ftype == 1 && sub == 9 && len >= 32) {
    memcpy(r + n, f + 20, 8); n += 8;  // a compressed BA's bitmap
  } else if (ftype == 0 && sub == 13 && len >= 36) {
    memcpy(r + n, f + 24, 8); n += 8;  // an action frame: category, action, then its fields (ADDBA, DELBA)
  }
  put('F', r, n);
  kept++;
}

static void start_wifi() {
  esp_event_loop_create_default();  // may exist already
  wifi_init_config_t cfg = WIFI_INIT_CONFIG_DEFAULT();
  esp_wifi_init(&cfg);
  esp_wifi_set_storage(WIFI_STORAGE_RAM);
  esp_wifi_set_mode(WIFI_MODE_NULL);
  esp_wifi_start();
  esp_wifi_set_ps(WIFI_PS_NONE);
  wifi_promiscuous_filter_t flt = {};
  flt.filter_mask = WIFI_PROMIS_FILTER_MASK_MGMT | WIFI_PROMIS_FILTER_MASK_DATA | WIFI_PROMIS_FILTER_MASK_CTRL;
  esp_wifi_set_promiscuous_filter(&flt);
  wifi_promiscuous_filter_t cf = {};
  cf.filter_mask = WIFI_PROMIS_CTRL_FILTER_MASK_BA | WIFI_PROMIS_CTRL_FILTER_MASK_BAR |
                   WIFI_PROMIS_CTRL_FILTER_MASK_ACK | WIFI_PROMIS_CTRL_FILTER_MASK_RTS |
                   WIFI_PROMIS_CTRL_FILTER_MASK_CTS | WIFI_PROMIS_CTRL_FILTER_MASK_CFEND |
                   WIFI_PROMIS_CTRL_FILTER_MASK_CFENDACK;
  esp_wifi_set_promiscuous_ctrl_filter(&cf);
  esp_wifi_set_promiscuous_rx_cb(on_rx);
  esp_wifi_set_promiscuous(true);
  esp_wifi_set_channel(channel, WIFI_SECOND_CHAN_NONE);
}

static void handle(char *s) {
  char msg[64];
  if (s[0] == 'C') {
    int ch = atoi(s + 1);
    if (ch >= 1 && ch <= 13) {
      channel = ch;
      esp_wifi_set_channel(channel, WIFI_SECOND_CHAN_NONE);
    }
    snprintf(msg, sizeof msg, "channel %d", channel);
  } else if (s[0] == 'M') {
    unsigned m[6];
    int role = 1;
    if (nmacs < MAX_MACS && sscanf(s + 1, " %x:%x:%x:%x:%x:%x %d", &m[0], &m[1], &m[2], &m[3], &m[4], &m[5], &role) >= 6) {
      for (int i = 0; i < 6; i++) macs[nmacs][i] = m[i];
      roles[nmacs] = role < 0 ? 0 : (role > 2 ? 2 : role);
      nmacs = nmacs + 1;
      snprintf(msg, sizeof msg, "address %d role %d", nmacs - 1, (int)roles[nmacs - 1]);
    } else {
      snprintf(msg, sizeof msg, "address refused");
    }
  } else if (s[0] == 'R') {
    running = false;
    nmacs = 0;
    snprintf(msg, sizeof msg, "addresses forgotten");
  } else if (s[0] == 'G') {
    running = true;
    snprintf(msg, sizeof msg, "running");
  } else if (s[0] == 'X') {
    running = false;
    snprintf(msg, sizeof msg, "stopped");
  } else {
    snprintf(msg, sizeof msg, "sniffer ch %d addrs %d run %d seen %lu kept %lu drop %lu", channel, (int)nmacs,
             (int)running, (unsigned long)seen, (unsigned long)kept, (unsigned long)dropped);
  }
  line(msg);
}

void setup() {
  Serial.setRxBufferSize(1024);
  Serial.setTxBufferSize(16384);
  Serial.begin(SNIFF_BAUD);
  rb = xRingbufferCreate(65536, RINGBUF_TYPE_BYTEBUF);
  start_wifi();
  line("sniffer ready");
}

void loop() {
  static char cmd[80];
  static int cl = 0;
  static uint32_t next_ms = 0;
  size_t n = 0;
  void *p = xRingbufferReceiveUpTo(rb, &n, pdMS_TO_TICKS(2), 4096);
  if (p) {
    Serial.write((const uint8_t *)p, n);
    vRingbufferReturnItem(rb, p);
  }
  while (Serial.available()) {
    int c = Serial.read();
    if (c == '\n' || c == '\r') {
      if (cl) {
        cmd[cl] = 0;
        handle(cmd);
      }
      cl = 0;
    } else if (cl < (int)sizeof cmd - 1) {
      cmd[cl++] = (char)c;
    }
  }
  const uint32_t ms = millis();
  if ((int32_t)(ms - next_ms) >= 0) {
    next_ms = ms + 1000;
    uint8_t t[20];
    const int64_t now = esp_timer_get_time();
    const uint32_t rx = last_rx;
    const int64_t cb = last_cb;
    memcpy(t, &now, 8);
    memcpy(t + 8, &rx, 4);
    memcpy(t + 12, &cb, 8);
    put('T', t, 20);
    uint32_t s[4] = {seen, kept, dropped, (uint32_t)xRingbufferGetCurFreeSize(rb)};
    put('S', (const uint8_t *)s, 16);
  }
}
