param(
    [Parameter(Mandatory = $true)][int]$ProcessId,
    [int]$Seconds = 20,
    [int]$Fps = 8,
    [string]$Output = 'C:\AleFrontier\outputs\77st_ld_20261012\evidence\tuning_live_play.mp4'
)

$ErrorActionPreference = 'Stop'
Add-Type -AssemblyName System.Drawing
Add-Type @'
using System;
using System.Text;
using System.Runtime.InteropServices;
public class TuningWindow {
    public delegate bool Callback(IntPtr h, IntPtr l);
    [DllImport("user32.dll")] public static extern bool EnumWindows(Callback cb, IntPtr l);
    [DllImport("user32.dll")] public static extern uint GetWindowThreadProcessId(IntPtr h, out uint p);
    [DllImport("user32.dll")] public static extern int GetWindowText(IntPtr h, StringBuilder s, int n);
    [DllImport("user32.dll")] public static extern bool GetWindowRect(IntPtr h, out Rect r);
    [DllImport("user32.dll")] public static extern bool PrintWindow(IntPtr h, IntPtr dc, uint flags);
    [StructLayout(LayoutKind.Sequential)] public struct Rect { public int Left, Top, Right, Bottom; }
    public static IntPtr Find(uint pid) {
        IntPtr found = IntPtr.Zero;
        EnumWindows((h, l) => {
            uint p; GetWindowThreadProcessId(h, out p);
            if (p == pid) {
                var s = new StringBuilder(300); GetWindowText(h, s, 300);
                if (s.ToString().StartsWith("Foundry")) found = h;
            }
            return true;
        }, IntPtr.Zero);
        return found;
    }
}
'@

$handle = [TuningWindow]::Find([uint32]$ProcessId)
if ($handle -eq [IntPtr]::Zero) { throw "Foundry game window not found for PID $ProcessId" }
$rect = New-Object TuningWindow+Rect
if (-not [TuningWindow]::GetWindowRect($handle, [ref]$rect)) { throw 'Window bounds unavailable' }
$width = $rect.Right - $rect.Left
$height = $rect.Bottom - $rect.Top
if ($width -lt 640 -or $height -lt 360) { throw "Game window too small: ${width}x${height}" }

$outputPath = [IO.Path]::GetFullPath($Output)
$frameDir = Join-Path ([IO.Path]::GetDirectoryName($outputPath)) ('frames_' + (Get-Date -Format 'yyyyMMdd_HHmmss'))
New-Item -ItemType Directory -Path $frameDir -Force | Out-Null
$frameCount = $Seconds * $Fps
$watch = [Diagnostics.Stopwatch]::StartNew()
for ($i = 0; $i -lt $frameCount; $i++) {
    $bitmap = New-Object System.Drawing.Bitmap($width, $height)
    $graphics = [System.Drawing.Graphics]::FromImage($bitmap)
    $dc = $graphics.GetHdc()
    $ok = [TuningWindow]::PrintWindow($handle, $dc, 2)
    $graphics.ReleaseHdc($dc)
    if (-not $ok) { throw "PrintWindow failed at frame $i" }
    $frame = Join-Path $frameDir ('frame_{0:D4}.jpg' -f $i)
    $bitmap.Save($frame, [System.Drawing.Imaging.ImageFormat]::Jpeg)
    $graphics.Dispose()
    $bitmap.Dispose()
    $waitMs = [math]::Floor((($i + 1) * 1000 / $Fps) - $watch.ElapsedMilliseconds)
    if ($waitMs -gt 0) { Start-Sleep -Milliseconds $waitMs }
}

$python = 'C:\AleFrontier\phi-worker\.venv\Scripts\python.exe'
$encoder = 'C:\AleFrontier\outputs\77st_ld_20261012\encode_tuning_frames.py'
& $python $encoder $frameDir $outputPath $Fps
if ($LASTEXITCODE -ne 0) { throw "Video encoding failed: exit $LASTEXITCODE" }
Write-Output "Captured $frameCount frames in $($watch.Elapsed.TotalSeconds.ToString('F1')) s: $outputPath"
