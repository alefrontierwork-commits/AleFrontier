$ErrorActionPreference = 'Stop'
$deck = 'C:\AleFrontier\outputs\Ahn_Seongchan_Portfolio_1_Light.pptx'
$staging = 'C:\AleFrontier\bright_portfolio_build\bright_text_fixed.pptx'

function Rgb([int]$r, [int]$g, [int]$b) { $r + (256 * $g) + (65536 * $b) }
$navy = Rgb 23 63 102
$body = Rgb 68 81 95
$teal = Rgb 26 174 159
$orange = Rgb 232 120 44

$app = New-Object -ComObject PowerPoint.Application
$app.Visible = -1
$presentation = $null
try {
  $presentation = $app.Presentations.Open($deck, $false, $false, $false)
  foreach ($slide in $presentation.Slides) {
    foreach ($shape in $slide.Shapes) {
      if ($shape.HasTextFrame -eq 0 -or $shape.TextFrame.HasText -eq 0) { continue }
      $text = $shape.TextFrame.TextRange.Text
      $color = $body
      $size = 0
      try { $size = [double]$shape.TextFrame.TextRange.Font.Size } catch {}
      if ($size -ge 24) { $color = $navy }
      if ($text -match 'PRESSURE|RISK|ENCOUNTER') { $color = $orange }
      if ($text -match 'SAFE|LEARN|GOAL|VERIFY|PLAYABLE') { $color = $teal }
      $shape.TextFrame.TextRange.Font.Color.RGB = $color
      try {
        $shape.TextFrame2.TextRange.Font.Fill.Solid()
        $shape.TextFrame2.TextRange.Font.Fill.Transparency = 0
        $shape.TextFrame2.TextRange.Font.Fill.ForeColor.RGB = $color
      } catch {}
    }
  }
  if (Test-Path -LiteralPath $staging) { Remove-Item -LiteralPath $staging -Force }
  $presentation.SaveCopyAs($staging, 24, $false)
} finally {
  if ($presentation) { $presentation.Close() }
  $app.Quit()
  [System.Runtime.InteropServices.Marshal]::ReleaseComObject($app) | Out-Null
}
Copy-Item -LiteralPath $staging -Destination $deck -Force
