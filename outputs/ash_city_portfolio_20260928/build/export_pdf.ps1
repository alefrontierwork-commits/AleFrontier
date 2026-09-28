$ErrorActionPreference='Stop'
$taskRoot='C:/AleFrontier/outputs/ash_city_portfolio_20260928'
$taskDeck=Join-Path $taskRoot 'final/안성찬_포트폴리오_AshCity_검수본.pptx'
$taskPdf=Join-Path $taskRoot 'final/안성찬_포트폴리오_AshCity_검수본.pdf'
$taskExistingPowerPoint=@(Get-Process POWERPNT -ErrorAction SilentlyContinue).Count -gt 0
$taskPowerPoint=New-Object -ComObject PowerPoint.Application
$taskPresentation=$null
try {
    $taskPresentation=$taskPowerPoint.Presentations.Open($taskDeck,$true,$false,$false)
    $taskPresentation.SaveAs($taskPdf,32)
    & C:/AleFrontier/scripts/log_obsidian_event.ps1 -Event MODIFIED -Task 'Ash City Unreal portfolio' -Summary 'Exported final PDF through PowerPoint' -Artifact $taskPdf
    $taskRender=Join-Path $taskRoot 'build/powerpoint_render'
    New-Item -ItemType Directory -Force -Path $taskRender | Out-Null
    for($taskIndex=1;$taskIndex -le $taskPresentation.Slides.Count;$taskIndex++) {
        $taskPath=Join-Path $taskRender ('slide-{0:D2}.png' -f $taskIndex)
        $taskPresentation.Slides.Item($taskIndex).Export($taskPath,'PNG',1600,900)
        & C:/AleFrontier/scripts/log_obsidian_event.ps1 -Event MODIFIED -Task 'Ash City Unreal portfolio' -Summary 'Rendered final slide in PowerPoint' -Artifact $taskPath
    }
    Write-Output ('PowerPoint PDF and slide render completed: {0} slides' -f $taskPresentation.Slides.Count)
} finally {
    if($null -ne $taskPresentation){$taskPresentation.Close()}
    if(-not $taskExistingPowerPoint){$taskPowerPoint.Quit()}
    [void][System.Runtime.InteropServices.Marshal]::ReleaseComObject($taskPowerPoint)
}
