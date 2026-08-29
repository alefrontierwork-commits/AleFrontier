$ErrorActionPreference = 'Stop'
$deck = 'C:\AleFrontier\outputs\Ahn_Seongchan_Portfolio_1_Light.pptx'
$staging = 'C:\AleFrontier\bright_portfolio_build\bright_panel_fixed.pptx'
function Rgb([int]$r, [int]$g, [int]$b) { $r + (256 * $g) + (65536 * $b) }
$panel = Rgb 234 242 248
$app = New-Object -ComObject PowerPoint.Application
$app.Visible = -1
$presentation = $null
try {
  $presentation = $app.Presentations.Open($deck, $false, $false, $false)
  $slide = $presentation.Slides.Item(6)
  foreach ($shape in $slide.Shapes) {
    if ($shape.Type -eq 13 -or $shape.Fill.Visible -eq 0) { continue }
    $rgb = [int]$shape.Fill.ForeColor.RGB
    $r = $rgb -band 255; $g = ($rgb -shr 8) -band 255; $b = ($rgb -shr 16) -band 255
    if (($r + $g + $b) -lt 280) {
      $shape.Fill.Solid()
      $shape.Fill.ForeColor.RGB = $panel
      $shape.Fill.Transparency = 0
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
