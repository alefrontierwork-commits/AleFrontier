$ErrorActionPreference = 'Stop'

function Rgb([int]$r, [int]$g, [int]$b) { return $r + (256 * $g) + (65536 * $b) }

$colors = @{
  Background = Rgb 247 249 252
  Navy       = Rgb 23 63 102
  Body       = Rgb 68 81 95
  Panel      = Rgb 234 242 248
  Teal       = Rgb 26 174 159
  Orange     = Rgb 232 120 44
  Border     = Rgb 200 216 229
}

$jobs = @(
  @{ Source = 'C:\Users\ahnse\OneDrive\바탕 화면\입사 지원\상시공개 포트폴리오\안성찬_포트폴리오_2.pptx'; Output = 'C:\AleFrontier\outputs\Ahn_Seongchan_Portfolio_2_Light.pptx' },
  @{ Source = 'C:\Users\ahnse\OneDrive\바탕 화면\입사 지원\상시공개 포트폴리오\안성찬_포트폴리오_3.pptx'; Output = 'C:\AleFrontier\outputs\Ahn_Seongchan_Portfolio_3_Light.pptx' }
)

function LightFill([int]$rgb) {
  $r = $rgb -band 255; $g = ($rgb -shr 8) -band 255; $b = ($rgb -shr 16) -band 255
  if (($r -gt 170) -and ($g -lt 170) -and ($b -lt 130)) { return $colors.Orange }
  if (($g -gt 115) -and ($b -gt 105) -and ($r -lt 130)) { return $colors.Teal }
  if (($r + $g + $b) -lt 300) { return $colors.Panel }
  if (($r + $g + $b) -gt 660) { return $colors.Background }
  return $colors.Panel
}

function LightLine([int]$rgb) {
  $r = $rgb -band 255; $g = ($rgb -shr 8) -band 255; $b = ($rgb -shr 16) -band 255
  if (($r -gt 170) -and ($g -lt 170) -and ($b -lt 130)) { return $colors.Orange }
  if (($g -gt 115) -and ($b -gt 105) -and ($r -lt 130)) { return $colors.Teal }
  return $colors.Border
}

function UpdateShape($shape) {
  try {
    if ($shape.Type -eq 6) {
      for ($i = 1; $i -le $shape.GroupItems.Count; $i++) { UpdateShape $shape.GroupItems.Item($i) }
      return
    }
    if ($shape.Type -notin @(13, 14, 15, 16)) {
      if ($shape.Fill.Visible -ne 0) {
        $shape.Fill.Solid()
        $shape.Fill.ForeColor.RGB = LightFill $shape.Fill.ForeColor.RGB
        $shape.Fill.Transparency = 0
      }
      if ($shape.Line.Visible -ne 0) { $shape.Line.ForeColor.RGB = LightLine $shape.Line.ForeColor.RGB }
      try { $shape.Shadow.Visible = 0 } catch {}
    }
    if ($shape.HasTextFrame -ne 0 -and $shape.TextFrame.HasText -ne 0) {
      $size = 18
      try { $size = [double]$shape.TextFrame.TextRange.Font.Size } catch {}
      $text = $shape.TextFrame.TextRange.Text
      $color = if ($size -ge 24) { $colors.Navy } else { $colors.Body }
      if ($text -match 'RISK|PRESSURE|ENCOUNTER|ACTION|RESULT') { $color = $colors.Orange }
      if ($text -match 'SAFE|LEARN|GOAL|VERIFY|PLAYABLE|DESIGN|BUILD') { $color = $colors.Teal }
      try { $shape.TextFrame.TextRange.Font.Color.RGB = $color } catch {}
      try {
        $shape.TextFrame2.TextRange.Font.Fill.Solid()
        $shape.TextFrame2.TextRange.Font.Fill.Transparency = 0
        $shape.TextFrame2.TextRange.Font.Fill.ForeColor.RGB = $color
      } catch {}
    }
  } catch {}
}

$app = New-Object -ComObject PowerPoint.Application
$app.Visible = -1
try {
  foreach ($job in $jobs) {
    Copy-Item -LiteralPath $job.Source -Destination $job.Output -Force
    $deck = $app.Presentations.Open($job.Output, $false, $false, $false)
    try {
      $w = [double]$deck.PageSetup.SlideWidth; $h = [double]$deck.PageSetup.SlideHeight
      foreach ($slide in $deck.Slides) {
        $slide.FollowMasterBackground = 0
        $slide.Background.Fill.Solid()
        $slide.Background.Fill.ForeColor.RGB = $colors.Background
        foreach ($shape in $slide.Shapes) {
          $full = ($shape.Left -le 1 -and $shape.Top -le 1 -and $shape.Width -ge ($w - 2) -and $shape.Height -ge ($h - 2))
          if ($full -and $shape.Type -ne 13) {
            try { $shape.Fill.Solid(); $shape.Fill.ForeColor.RGB = $colors.Background; $shape.Fill.Transparency = 0; $shape.Line.Visible = 0 } catch {}
          } else { UpdateShape $shape }
        }
      }
      $deck.Save()
    } finally { $deck.Close() }
  }
} finally {
  $app.Quit()
  [System.Runtime.InteropServices.Marshal]::ReleaseComObject($app) | Out-Null
  [GC]::Collect(); [GC]::WaitForPendingFinalizers()
}

Get-Item -LiteralPath 'C:\AleFrontier\outputs\Ahn_Seongchan_Portfolio_2_Light.pptx','C:\AleFrontier\outputs\Ahn_Seongchan_Portfolio_3_Light.pptx' | Select-Object FullName,Length,LastWriteTime
