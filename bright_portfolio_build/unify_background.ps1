$ErrorActionPreference = 'Stop'
$deck = 'C:\AleFrontier\outputs\Ahn_Seongchan_Portfolio_1_Light.pptx'
$staging = 'C:\AleFrontier\bright_portfolio_build\bright_unified_background.pptx'
function Rgb([int]$r, [int]$g, [int]$b) { $r + (256 * $g) + (65536 * $b) }
$background = Rgb 247 249 252

$app = New-Object -ComObject PowerPoint.Application
$app.Visible = -1
$presentation = $null
try {
  $presentation = $app.Presentations.Open($deck, $false, $false, $false)
  $canvasWidth = [double]$presentation.PageSetup.SlideWidth
  $canvasHeight = [double]$presentation.PageSetup.SlideHeight
  foreach ($slide in $presentation.Slides) {
    $slide.FollowMasterBackground = 0
    $slide.Background.Fill.Solid()
    $slide.Background.Fill.ForeColor.RGB = $background
    foreach ($shape in $slide.Shapes) {
      if ($shape.Type -eq 13 -or $shape.Fill.Visible -eq 0) { continue }
      $isFullCanvas = ($shape.Left -le 1 -and $shape.Top -le 1 -and $shape.Width -ge ($canvasWidth - 2) -and $shape.Height -ge ($canvasHeight - 2))
      if ($isFullCanvas) {
        $shape.Fill.Solid()
        $shape.Fill.ForeColor.RGB = $background
        $shape.Fill.Transparency = 0
        $shape.Line.Visible = 0
      }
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
