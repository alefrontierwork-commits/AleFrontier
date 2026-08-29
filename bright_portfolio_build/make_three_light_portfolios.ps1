$ErrorActionPreference = 'Stop'
$source = 'C:\AleFrontier\outputs\Ahn_Seongchan_Portfolio_1_Light.pptx'
$outDir = 'C:\AleFrontier\outputs\portfolio_3types_light'
New-Item -ItemType Directory -Force -Path $outDir | Out-Null

$variants = @(
  @{ File = 'Ahn_Seongchan_Portfolio_01_Recruiter_Summary_Light.pptx'; Label = 'PORTFOLIO 01 - RECRUITER SUMMARY'; Footer = 'IDENTITY / JUDGMENT / PLAYABLE VALIDATION'; Keep = @(1,2,3,4,6,8,9,10,12,13) },
  @{ File = 'Ahn_Seongchan_Portfolio_02_Practical_Validation_Light.pptx'; Label = 'PORTFOLIO 02 - PRACTICAL VALIDATION'; Footer = 'LEVEL DESIGN / IMPLEMENTATION / VERIFICATION'; Keep = @(1,3,4,5,6,7,8,10,12,13) },
  @{ File = 'Ahn_Seongchan_Portfolio_03_Case_Study_Light.pptx'; Label = 'PORTFOLIO 03 - CASE STUDY'; Footer = 'CASE STUDY / FLOW / ENCOUNTER DESIGN'; Keep = @(1,2,3,4,5,6,7,8,9,13) }
)

$app = New-Object -ComObject PowerPoint.Application
$app.Visible = -1
try {
  foreach ($variant in $variants) {
    $target = Join-Path $outDir $variant.File
    Copy-Item -LiteralPath $source -Destination $target -Force

    $deck = $null
    try {
      $deck = $app.Presentations.Open($target, $false, $false, $false)
      for ($index = $deck.Slides.Count; $index -ge 1; $index--) {
        if ($variant.Keep -notcontains $index) { $deck.Slides.Item($index).Delete() }
      }
      $deck.Slides.Item(1).Shapes.Item(3).TextFrame.TextRange.Text = $variant.Label
      $deck.Slides.Item(1).Shapes.Item(8).TextFrame.TextRange.Text = $variant.Footer
      $canvasWidth = [double]$deck.PageSetup.SlideWidth
      for ($slideIndex = 1; $slideIndex -le $deck.Slides.Count; $slideIndex++) {
        $slide = $deck.Slides.Item($slideIndex)
        foreach ($shape in $slide.Shapes) {
          if ($shape.HasTextFrame -eq 0 -or $shape.TextFrame.HasText -eq 0) { continue }
          $text = $shape.TextFrame.TextRange.Text.Trim()
          if ($text -match '^\d{2}$' -and $shape.Top -lt 50 -and $shape.Left -gt ($canvasWidth - 100)) {
            $shape.TextFrame.TextRange.Text = ('{0:D2}' -f $slideIndex)
          }
        }
      }
      $deck.Save()
    } finally {
      if ($deck) { $deck.Close() }
    }
  }
} finally {
  $app.Quit()
  [System.Runtime.InteropServices.Marshal]::ReleaseComObject($app) | Out-Null
}
