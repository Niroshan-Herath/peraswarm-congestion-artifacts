# The Wi-Fi's and the Ethernet's byte counters every second (Unix ms), to check which way each run's
# commands left the laptop (F10, F14) and that nothing else ran (F13), and the Wi-Fi's link rates
# (Mbit/s, read every 10 s; from F13 on). Stops when -StopFlag appears.
param([Parameter(Mandatory)][string]$Out, [Parameter(Mandatory)][string]$StopFlag)
if (-not (Test-Path $Out)) { "unix_ms,adapter,rx_bytes,tx_bytes,rx_mbps,tx_mbps" | Out-File -FilePath $Out -Encoding ascii }
$rates = ','; $k = 0
while (-not (Test-Path $StopFlag)) {
  if ($k++ % 10 -eq 0) {
    try {
      $w = Get-NetAdapter -Name 'Wi-Fi' -ErrorAction Stop
      $rates = "{0:0.0},{1:0.0}" -f ($w.ReceiveLinkSpeed / 1e6), ($w.TransmitLinkSpeed / 1e6)
    } catch { $rates = ',' }
  }
  $t = [DateTimeOffset]::UtcNow.ToUnixTimeMilliseconds()
  try {
    foreach ($s in (Get-NetAdapterStatistics -Name 'Wi-Fi', 'Ethernet' -ErrorAction Stop)) {
      $r = if ($s.Name -eq 'Wi-Fi') { $rates } else { ',' }
      "{0},{1},{2},{3},{4}" -f $t, $s.Name, $s.ReceivedBytes, $s.SentBytes, $r | Out-File -FilePath $Out -Append -Encoding ascii
    }
  } catch {}
  Start-Sleep -Milliseconds 1000
}
