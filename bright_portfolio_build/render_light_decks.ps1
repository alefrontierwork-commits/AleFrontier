$ErrorActionPreference = 'Stop'

$items = @(
  @{ Deck = 'C:\AleFrontier\outputs\Ahn_Seongchan_Portfolio_2_Light.pptx'; Folder = 'C:\AleFrontier\bright_portfolio_build\qa\portfolio_2_light' },
  @{ Deck = 'C:\AleFrontier\outputs\Ahn_Seongchan_Portfolio_3_Light.pptx'; Folder = 'C:\AleFrontier\bright_portfolio_build\qa\portfolio_3_light' }
)

$app = New-Object -ComObject PowerPoint.Application
$app.Visible = -1
try {
  foreach ($item in $items) {
    New-Item -ItemType Directory -Path $item.Folder -Force | Out-Null
    $deck = $app.Presentations.Open($item.Deck, $false, $false, $false)
    try { $deck.SaveAs($item.Folder, 18) } finally { $deck.Close() }
  }
} finally {
  $app.Quit()
  [System.Runtime.InteropServices.Marshal]::ReleaseComObject($app) | Out-Null
}

Get-ChildItem -LiteralPath 'C:\AleFrontier\bright_portfolio_build\qa\portfolio_2_light','C:\AleFrontier\bright_portfolio_build\qa\portfolio_3_light' -Filter '*.PNG' | Group-Object DirectoryName | Select-Object Name,Count
