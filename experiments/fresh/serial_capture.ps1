# Reads a robot's USB console during F7 (--serial). Asks for the robot's clock ({"cmd":"time"},
# answered by the same loop that runs the program's ticks) every EveryMs, and writes every console
# line with the host time it was read (ms since the capture started, Stopwatch). A program log line
# then sits between two readings of the robot's clock. Writes "# late" when this loop itself sent
# a request over 3 x EveryMs after the last one, so that its own pauses are not taken for the
# robot's. DTR and RTS stay off, so the robot is not reset. Stops at the stop flag or MaxSeconds.
param([string]$Port, [string]$Out, [string]$StopFlag, [int]$MaxSeconds = 7200, [int]$EveryMs = 10)

Add-Type -Namespace PxW -Name Tm -MemberDefinition '[DllImport("winmm.dll")] public static extern uint timeBeginPeriod(uint p); [DllImport("winmm.dll")] public static extern uint timeEndPeriod(uint p);'
[PxW.Tm]::timeBeginPeriod(1) | Out-Null
$inv = [Globalization.CultureInfo]::InvariantCulture
$p = New-Object System.IO.Ports.SerialPort $Port, 115200
$p.DtrEnable = $false
$p.RtsEnable = $false
$p.ReadBufferSize = 1048576
$p.Open()
Start-Sleep -Milliseconds 300
$p.DiscardInBuffer()
$w = New-Object System.IO.StreamWriter($Out, $false)
$sw = [Diagnostics.Stopwatch]::StartNew()
$w.WriteLine("# start " + (Get-Date -Format "yyyy-MM-ddTHH:mm:ss.fff") + " port " + $Port + " every " + $EveryMs + " ms")
$hello = [Text.Encoding]::ASCII.GetBytes("@ps {`"cmd`":`"hello`"}`n")
$cmd = [Text.Encoding]::ASCII.GetBytes("@ps {`"cmd`":`"time`"}`n")
$p.Write($hello, 0, $hello.Length)
$pending = ""
$lastSend = 0.0
$lastCheck = 0
$lines = 0
$late = 0
$checks = 0
try {
  while ($sw.Elapsed.TotalSeconds -lt $MaxSeconds) {
    $now = $sw.Elapsed.TotalMilliseconds
    if ($now - $lastSend -ge $EveryMs) {
      if ($lastSend -gt 0 -and $now - $lastSend -gt 3 * $EveryMs) {
        $w.WriteLine("# late " + $now.ToString("F3", $inv) + " " + ($now - $lastSend).ToString("F1", $inv))
        $late++
      }
      $p.Write($cmd, 0, $cmd.Length)
      $lastSend = $now
    }
    if ($p.BytesToRead -gt 0) {
      $chunk = $p.ReadExisting()
      $t = $sw.Elapsed.TotalMilliseconds.ToString("F3", $inv)
      $s = $pending + $chunk
      $i = $s.LastIndexOf("`n")
      if ($i -ge 0) {
        foreach ($line in $s.Substring(0, $i).Split("`n")) {
          $line = $line.TrimEnd("`r")
          if ($line.Length -gt 0) { $w.WriteLine($t + " " + $line); $lines++ }
        }
        $pending = $s.Substring($i + 1)
      } else {
        $pending = $s
      }
    } else {
      [Threading.Thread]::Sleep(1)
    }
    if ($sw.ElapsedMilliseconds - $lastCheck -gt 1000) {
      $lastCheck = $sw.ElapsedMilliseconds
      $w.Flush()
      if (Test-Path $StopFlag) { break }
      $checks++
      if ($checks % 30 -eq 0) { $p.Write($hello, 0, $hello.Length) }  # names the robot again now and then
    }
  }
} finally {
  $w.WriteLine("# end " + (Get-Date -Format "yyyy-MM-ddTHH:mm:ss.fff") + " lines " + $lines + " late " + $late)
  $w.Close()
  $p.Close()
  [PxW.Tm]::timeEndPeriod(1) | Out-Null
}
