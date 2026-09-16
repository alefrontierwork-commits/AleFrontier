$ErrorActionPreference='Stop'
$taskDir='C:\AleFrontier\outputs\ably-resume'
$word=$null
$document=$null
try {
  $word=New-Object -ComObject Word.Application
  $word.Visible=$false
  $word.DisplayAlerts=0
  $inputFile=Get-ChildItem -LiteralPath $taskDir -Filter '*.docx'
  if(@($inputFile).Count -ne 1){throw 'Expected exactly one resume'}
  $document=$word.Documents.Open($inputFile.FullName,$false,$true)
  $document.ExportAsFixedFormat((Join-Path $taskDir 'qa\resume.pdf'),17)
  Write-Output ('Pages: '+$document.ComputeStatistics(2))
} finally {
  if($document){$document.Close(0)}
  if($word){$word.Quit()}
}
& 'C:\Users\ahnse\.cache\codex-runtimes\codex-primary-runtime\dependencies\native\poppler\Library\bin\pdftoppm.exe' -png -scale-to 1600 (Join-Path $taskDir 'qa\resume.pdf') (Join-Path $taskDir 'qa\page')
if($LASTEXITCODE -ne 0){throw 'PDF rendering failed'}
