$ErrorActionPreference='Stop'
$taskRoot='C:/AleFrontier/outputs/77st_ld_20261012/presentation/intel_revision'
$taskDeck=Join-Path $taskRoot 'final_v3/안성찬_레벨디자인_문서.pptx'
$taskPdf=Join-Path $taskRoot 'final_v3/안성찬_레벨디자인_문서.pdf'
$taskExistingPowerPoint=@(Get-Process POWERPNT -ErrorAction SilentlyContinue).Count -gt 0
$taskPowerPoint=New-Object -ComObject PowerPoint.Application
$taskPresentation=$null
try {
    $taskPresentation=$taskPowerPoint.Presentations.Open($taskDeck,$true,$false,$false)
    $taskPresentation.SaveAs($taskPdf,32)
    $taskRender=Join-Path $taskRoot 'build/powerpoint_render_v3'
    New-Item -ItemType Directory -Force -Path $taskRender | Out-Null
    for($taskIndex=1;$taskIndex -le $taskPresentation.Slides.Count;$taskIndex++) {
        $taskPresentation.Slides.Item($taskIndex).Export((Join-Path $taskRender ('slide-{0:D2}.png' -f $taskIndex)),'PNG',1600,900)
    }
    & C:/AleFrontier/scripts/log_obsidian_event.ps1 -Event MODIFIED -Task '77ST intel presentation' -Summary 'Exported final PDF and rendered all ten slides through PowerPoint' -Artifact $taskPdf,$taskRender
    Write-Output ('POWERPOINT_EXPORT_PASS slides={0}' -f $taskPresentation.Slides.Count)
} finally {
    if($null -ne $taskPresentation){$taskPresentation.Close()}
    if(-not $taskExistingPowerPoint){$taskPowerPoint.Quit()}
    [void][System.Runtime.InteropServices.Marshal]::ReleaseComObject($taskPowerPoint)
}

