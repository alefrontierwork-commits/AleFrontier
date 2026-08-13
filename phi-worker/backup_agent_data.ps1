param([string]$Target = "$env:USERPROFILE\AleFrontier\backup")
$source = "$env:USERPROFILE\AleFrontier"
New-Item -ItemType Directory -Force -Path $Target | Out-Null
foreach ($name in @('agent_records.json','scenario_reviews.json','phi_learning.jsonl','review_cases.json','audit.jsonl')) {
  $path = Join-Path $source $name
  if (Test-Path -LiteralPath $path) { Copy-Item -LiteralPath $path -Destination $Target -Force }
}
Write-Output "Backup completed: $Target"
