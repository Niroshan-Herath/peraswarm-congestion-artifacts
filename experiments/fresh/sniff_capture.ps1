# Windows side of the over-the-air capture: reads the sniffer board (sniffer/, a spare ESP32 on USB)
# and writes its records as they come.
#   <Out>.bin  the board's records, raw (sniff_parse.py decodes them)
#   <Out>.idx  every 50 ms or so: this host's clock (QPC, us), UTC (ms), the bytes written so far
#   <Out>.mk   markers sent to 127.0.0.1:<MarkPort> (one line per TCP connection, e.g. from f8.py):
#              QPC (us), UTC (ms), the bytes written so far, the marker's text
# -Macs names a local file of "name address role" lines (role 0 the access point, 1 a device; # starts
# a comment). Only the addresses and roles go to the board, which keeps them in RAM only. Stops when
# -StopFlag appears, or after -Seconds. -Undecoded also keeps the times, lengths and strengths of the
# frames the board sees but cannot decode (F13). -FollowChannel asks Windows every 30 s for the
# network's channel, and moves the board if the access point has changed it (a marker records each move).
#   powershell -File sniff_capture.ps1 -Port COM6 -Macs <file> -Channel 7 -Out <dir>\cap -StopFlag <dir>\STOP
param([string]$Port = 'COM6', [int]$Baud = 921600, [Parameter(Mandatory)][string]$Out,
      [Parameter(Mandatory)][string]$Macs, [int]$Channel = 7, [int]$MarkPort = 5578, [string]$StopFlag = '',
      [int]$Seconds = 0, [switch]$Reset, [switch]$Undecoded, [switch]$FollowChannel)
$ErrorActionPreference = 'Stop'
$sp = New-Object System.IO.Ports.SerialPort $Port, $Baud
$sp.ReadBufferSize = 4MB
$sp.ReadTimeout = 50
$sp.DtrEnable = $false
$sp.RtsEnable = $false
$sp.Open()
if ($Reset) {
  $sp.RtsEnable = $true; Start-Sleep -Milliseconds 120; $sp.RtsEnable = $false
  Start-Sleep -Milliseconds 1500
}
$bin = [System.IO.File]::Open("$Out.bin", 'Create', 'Write', 'Read')
$idx = New-Object System.IO.StreamWriter("$Out.idx", $false)
$mk = New-Object System.IO.StreamWriter("$Out.mk", $false)
$idx.AutoFlush = $true
$mk.AutoFlush = $true
$freq = [System.Diagnostics.Stopwatch]::Frequency
function Get-Us { [long]([System.Diagnostics.Stopwatch]::GetTimestamp() * 1000000.0 / $freq) }
function Get-UtcMs { [long]([DateTime]::UtcNow - [DateTime]'1970-01-01').TotalMilliseconds }
$total = [long]0
$buf = New-Object byte[] 262144
function Save-Input {
  $n = $sp.BytesToRead
  if ($n -le 0) { return $false }
  $n = $sp.Read($buf, 0, [Math]::Min($buf.Length, $n))
  $bin.Write($buf, 0, $n)
  $script:total += $n
  return $true
}
function Send-Line([string]$s) { $sp.Write("$s`n"); Start-Sleep -Milliseconds 60; $null = Save-Input }
# The listener first, so that a marker never waits on it
$listener = [System.Net.Sockets.TcpListener]::new([System.Net.IPAddress]::Loopback, $MarkPort)
$listener.Start()
# (A format inside a method call needs its own parentheses: there a comma separates the method's arguments)
$mk.WriteLine(("{0},{1},{2},capture start {3} channel {4}" -f (Get-Us), (Get-UtcMs), $total, $Port, $Channel))
Send-Line 'X'
Send-Line 'R'
Send-Line "C $Channel"
foreach ($l in Get-Content $Macs) {
  $f = ($l -replace '#.*$', '').Trim() -split '\s+'
  if ($f.Count -ge 3) { Send-Line ("M {0} {1}" -f $f[1], $f[2]) }
}
Send-Line "U $([int][bool]$Undecoded)"
Send-Line '?'
Send-Line 'G'
$t0 = Get-Date
$nextIdx = 0
$nextCh = (Get-Us) + 30000000
function Get-Channel {
  $m = (netsh wlan show interfaces) | Select-String '^\s*Channel\s*:\s*(\d+)' | Select-Object -First 1
  if ($m) { [int]$m.Matches[0].Groups[1].Value } else { 0 }
}
try {
  while ($true) {
    $did = Save-Input
    $now = Get-Us
    if ($now -ge $nextIdx) { $idx.WriteLine(("{0},{1},{2}" -f $now, (Get-UtcMs), $total)); $nextIdx = $now + 50000 }
    if ($listener.Pending()) {
      $c = $listener.AcceptTcpClient()
      $c.ReceiveTimeout = 500
      try {
        $r = New-Object System.IO.StreamReader($c.GetStream())
        $text = $r.ReadLine()
        $mk.WriteLine(("{0},{1},{2},{3}" -f (Get-Us), (Get-UtcMs), $total, $text))
      } catch {} finally { $c.Close() }
    }
    if ($FollowChannel -and $now -ge $nextCh) {
      $ch = 0
      try { $ch = Get-Channel } catch {}  # a failed look must not end the capture
      if ($ch -ge 1 -and $ch -le 13 -and $ch -ne $Channel) {
        $sp.Write("C $ch`n")
        $mk.WriteLine(("{0},{1},{2},channel {3} to {4}" -f (Get-Us), (Get-UtcMs), $total, $Channel, $ch))
        $Channel = $ch
      }
      $nextCh = (Get-Us) + 30000000
    }
    if ($StopFlag -and (Test-Path $StopFlag)) { break }
    if ($Seconds -gt 0 -and ((Get-Date) - $t0).TotalSeconds -ge $Seconds) { break }
    if (-not $did) { Start-Sleep -Milliseconds 2 }
  }
} finally {
  try { $sp.Write("X`n"); Start-Sleep -Milliseconds 200; $null = Save-Input } catch {}
  $mk.WriteLine(("{0},{1},{2},capture end" -f (Get-Us), (Get-UtcMs), $total))
  $listener.Stop(); $sp.Close(); $bin.Close(); $idx.Close(); $mk.Close()
}
