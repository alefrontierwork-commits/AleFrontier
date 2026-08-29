$ErrorActionPreference = 'Stop'

$source = 'C:\AleFrontier\bright_portfolio_build\source.pptx'
$output = 'C:\AleFrontier\outputs\Ahn_Seongchan_Portfolio_1_Light.pptx'
$staging = 'C:\AleFrontier\bright_portfolio_build\bright_version_staging.pptx'

function Rgb([int]$r, [int]$g, [int]$b) {
  return $r + (256 * $g) + (65536 * $b)
}

$colors = @{
  Background = Rgb 247 249 252
  Navy       = Rgb 23 63 102
  Body       = Rgb 68 81 95
  Panel      = Rgb 234 242 248
  Teal       = Rgb 26 174 159
  Orange     = Rgb 232 120 44
  Border     = Rgb 200 216 229
}

function Bright-FillColor([int]$rgb) {
  $r = $rgb -band 255
  $g = ($rgb -shr 8) -band 255
  $b = ($rgb -shr 16) -band 255
  if (($r -gt 170) -and ($g -lt 170) -and ($b -lt 120)) { return $colors.Orange }
  if (($g -gt 125) -and ($b -gt 120) -and ($r -lt 120)) { return $colors.Teal }
  if (($r + $g + $b) -lt 280) { return $colors.Panel }
  if (($r + $g + $b) -gt 660) { return $colors.Background }
  return $colors.Panel
}

function Bright-LineColor([int]$rgb) {
  $r = $rgb -band 255
  $g = ($rgb -shr 8) -band 255
  $b = ($rgb -shr 16) -band 255
  if (($r -gt 170) -and ($g -lt 170) -and ($b -lt 120)) { return $colors.Orange }
  if (($g -gt 125) -and ($b -gt 120) -and ($r -lt 120)) { return $colors.Teal }
  return $colors.Border
}

function Update-Shape($shape) {
  try {
    if ($shape.Type -eq 6) {
      for ($i = 1; $i -le $shape.GroupItems.Count; $i++) { Update-Shape $shape.GroupItems.Item($i) }
      return
    }

    # Set text before fill operations: some no-fill text shapes raise a COM error when a fill is queried.
    if ($shape.HasTextFrame -ne 0 -and $shape.TextFrame.HasText -ne 0) {
      $fontSize = 18
      try { $fontSize = $shape.TextFrame2.TextRange.Font.Size } catch {}
      [int]$fontColor = if ($fontSize -ge 24) { $colors.Navy } else { $colors.Body }
      $text = $shape.TextFrame.TextRange.Text
      if ($text -match 'PRESSURE|문제|RISK|위험') { $fontColor = $colors.Orange }
      if ($text -match 'SAFE|LEARN|GOAL|VERIFY|검증|설계|구현') { $fontColor = $colors.Teal }
      try { $shape.TextFrame.TextRange.Font.Color.RGB = $fontColor } catch {}
      try {
        $shape.TextFrame2.TextRange.Font.Fill.Solid()
        $shape.TextFrame2.TextRange.Font.Fill.Transparency = 0
        $shape.TextFrame2.TextRange.Font.Fill.ForeColor.RGB = $fontColor
      } catch {}
    }

    # Keep pictures, video, and embedded media untouched so the original game assets retain contrast.
    if ($shape.Type -notin @(13, 14, 15, 16)) {
      if ($shape.Fill.Visible -ne 0) {
        $shape.Fill.Solid()
        $shape.Fill.ForeColor.RGB = Bright-FillColor $shape.Fill.ForeColor.RGB
        $shape.Fill.Transparency = 0
      }
      if ($shape.Line.Visible -ne 0) {
        $shape.Line.ForeColor.RGB = Bright-LineColor $shape.Line.ForeColor.RGB
      }
      try { $shape.Shadow.Visible = 0 } catch {}
    }

    if ($shape.HasTextFrame -ne 0 -and $shape.TextFrame.HasText -ne 0) {
      $fontSize = 18
      try { $fontSize = $shape.TextFrame2.TextRange.Font.Size } catch {}
      $fontColor = if ($fontSize -ge 24) { $colors.Navy } else { $colors.Body }
      $text = $shape.TextFrame.TextRange.Text
      if ($text -match 'PRESSURE|문제|RISK|위험') { $fontColor = $colors.Orange }
      if ($text -match 'SAFE|LEARN|GOAL|VERIFY|검증|설계|구현') { $fontColor = $colors.Teal }
      try {
        $shape.TextFrame2.TextRange.Font.Fill.Solid()
        $shape.TextFrame2.TextRange.Font.Fill.Transparency = 0
        $shape.TextFrame2.TextRange.Font.Fill.ForeColor.RGB = $fontColor
      } catch {}
      try { $shape.TextFrame.TextRange.Font.Color.RGB = $fontColor } catch {}
    }
  } catch {}
}

$app = New-Object -ComObject PowerPoint.Application
$app.Visible = -1
$presentation = $null
try {
  $presentation = $app.Presentations.Open($source, $false, $false, $false)
  foreach ($slide in $presentation.Slides) {
    $slide.FollowMasterBackground = 0
    $slide.Background.Fill.Solid()
    $slide.Background.Fill.ForeColor.RGB = $colors.Background
    foreach ($shape in $slide.Shapes) { Update-Shape $shape }
  }
  if (Test-Path -LiteralPath $staging) { Remove-Item -LiteralPath $staging -Force }
  $presentation.SaveCopyAs($staging, 24, $false)
} finally {
  if ($presentation) { $presentation.Close() }
  $app.Quit()
  [System.Runtime.InteropServices.Marshal]::ReleaseComObject($app) | Out-Null
  [GC]::Collect()
  [GC]::WaitForPendingFinalizers()
}

if (-not (Test-Path -LiteralPath $staging)) { throw 'Staging copy was not created.' }
Move-Item -LiteralPath $staging -Destination $output -Force
