# F10: the Wi-Fi's and the Ethernet's byte counters every second (Unix ms), to check which way each
# run's commands left the laptop. Stops when -StopFlag appears.
param([Parameter(Mandatory)][string]$Out, [Parameter(Mandatory)][string]$StopFlag)
if (-not (Test-Path $Out)) { "unix_ms,adapter,rx_bytes,tx_bytes" | Out-File -FilePath $Out -Encoding ascii }
while (-not (Test-Path $StopFlag)) {
  $t = [DateTimeOffset]::UtcNow.ToUnixTimeMilliseconds()
  try {
    foreach ($s in (Get-NetAdapterStatistics -Name 'Wi-Fi', 'Ethernet' -ErrorAction Stop)) {
      "{0},{1},{2},{3}" -f $t, $s.Name, $s.ReceivedBytes, $s.SentBytes | Out-File -FilePath $Out -Append -Encoding ascii
    }
  } catch {}
  Start-Sleep -Milliseconds 1000
}
