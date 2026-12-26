# Probes a robot's main loop over USB serial while the Wi-Fi runs go on: asks for the robot's
# clock ({"cmd":"time"}, answered by the same loop that takes the MQTT messages) about 50 times
# a second, and logs when each answer came, its round trip, and the robot's microseconds since
# boot (the clock its arrival records use). DTR and RTS stay off, so the robot is not reset.
# Stops when the stop flag file appears, or after MaxSeconds.
param([string]$Port, [string]$Out, [string]$StopFlag, [int]$MaxSeconds = 1500)

$p = New-Object System.IO.Ports.SerialPort $Port, 115200
$p.DtrEnable = $false
$p.RtsEnable = $false
$p.NewLine = "`n"
$p.ReadTimeout = 200
$p.Open()
Start-Sleep -Milliseconds 300
$p.DiscardInBuffer()
$w = New-Object System.IO.StreamWriter($Out, $false)
$w.WriteLine("host_time,rtt_ms,robot_us")
$total = [Diagnostics.Stopwatch]::StartNew()
$n = 0
$lost = 0
$lastCheck = 0
try {
  while ($total.Elapsed.TotalSeconds -lt $MaxSeconds) {
    if ($total.ElapsedMilliseconds - $lastCheck -gt 2000) {
      $lastCheck = $total.ElapsedMilliseconds
      if (Test-Path $StopFlag) { break }
      $w.Flush()
    }
    $t0 = [Diagnostics.Stopwatch]::StartNew()
    $p.WriteLine('@ps {"cmd":"time"}')
    $got = $false
    while ($t0.ElapsedMilliseconds -lt 3000) {
      try { $r = $p.ReadLine() } catch [TimeoutException] { continue }
      if ($r -like '*"event":"boot"*') { $w.WriteLine("# boot " + (Get-Date -Format "yyyy-MM-ddTHH:mm:ss.fff") + " " + $r.Trim()) }
      $i = $r.IndexOf('"us":')
      if ($r -like '*"event":"time"*' -and $i -ge 0) {
        $us = $r.Substring($i + 5).Trim().TrimEnd('}')
        $line = "{0},{1:F2},{2}" -f (Get-Date -Format "yyyy-MM-ddTHH:mm:ss.fff"), $t0.Elapsed.TotalMilliseconds, $us
        $w.WriteLine($line)
        $n++
        $got = $true
        break
      }
    }
    if (-not $got) {
      $lost++
      $line = "{0},,lost" -f (Get-Date -Format "yyyy-MM-ddTHH:mm:ss.fff")
      $w.WriteLine($line)
    }
    Start-Sleep -Milliseconds 5
  }
} finally {
  $w.Close()
  $p.Close()
}
"{0}: {1} answers, {2} lost, {3:N0} s" -f $Port, $n, $lost, $total.Elapsed.TotalSeconds
