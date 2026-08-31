$ErrorActionPreference='Stop'
$root='C:\AleFrontier\outputs\career_portfolios_20260831'
$files=@(
 @{Name=(Get-ChildItem -LiteralPath $root -Filter '*_01_*.pptx').Name; Pages=8; Id='01'},
 @{Name=(Get-ChildItem -LiteralPath $root -Filter '*_02_*.pptx').Name; Pages=12; Id='02'},
 @{Name=(Get-ChildItem -LiteralPath $root -Filter '*_03_*.pptx').Name; Pages=10; Id='03'}
)
$app=New-Object -ComObject PowerPoint.Application
$report=@()
try {
 foreach($f in $files){
  $p=$app.Presentations.Open((Join-Path $root $f.Name),$true,$false,$false)
  try {
   if($p.Slides.Count -ne $f.Pages){throw "Unexpected slide count: $($f.Name)"}
   $renderDir=Join-Path $root ('build\powerpoint_renders\'+$f.Id)
   New-Item -ItemType Directory -Path $renderDir -Force | Out-Null
   $textCount=0
   $imageCount=0
   $warnings=@()
   foreach($slide in $p.Slides){
    foreach($shape in $slide.Shapes){
     if($shape.Type -eq 13){$imageCount++}
     if($shape.HasTextFrame -eq -1 -and $shape.TextFrame.HasText -eq -1){
      $textCount++
      $range=$shape.TextFrame2.TextRange
      if($range.BoundHeight -gt $shape.Height+2 -or $range.BoundWidth -gt $shape.Width+2){
       $warnings+=@{page=$slide.SlideIndex;name=$shape.Name;text=$range.Text;boundWidth=$range.BoundWidth;boxWidth=$shape.Width;boundHeight=$range.BoundHeight;boxHeight=$shape.Height}
      }
     }
    }
    $slide.Export((Join-Path $renderDir ('slide-'+$slide.SlideIndex+'.png')),'PNG',1600,900)
   }
   $report+=@{file=$f.Name;slides=$p.Slides.Count;textShapes=$textCount;imageShapes=$imageCount;overflowWarnings=$warnings}
   Write-Output ($f.Name+': opened '+$p.Slides.Count+' slides; editable texts '+$textCount+'; images '+$imageCount+'; overflow warnings '+$warnings.Count)
  } finally {$p.Close();[void][Runtime.InteropServices.Marshal]::ReleaseComObject($p)}
 }
 $report | ConvertTo-Json -Depth 8 | Out-File -LiteralPath (Join-Path $root 'build\powerpoint_qa.json') -Encoding utf8
 if(@($report | ForEach-Object {$_.overflowWarnings}).Count -gt 0){exit 2}
} finally {
 [void][Runtime.InteropServices.Marshal]::ReleaseComObject($app)
}
