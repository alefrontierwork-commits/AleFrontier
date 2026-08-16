[CmdletBinding()]
param(
    [switch]$SkipTests
)

$ErrorActionPreference = 'Stop'
$requiredVersion = '3.12'
$root = (Resolve-Path -LiteralPath (Join-Path $PSScriptRoot '..')).Path
$venv = Join-Path $PSScriptRoot '.venv'
$requirements = Join-Path $root 'requirements-lock.txt'

if (-not (Test-Path -LiteralPath $requirements)) {
    throw "Dependency lock file not found: $requirements"
}

& py "-$requiredVersion" -c "import sys; assert sys.version_info[:2] == (3, 12), sys.version; print(sys.executable); print(sys.version)"
if ($LASTEXITCODE -ne 0) {
    throw "Python $requiredVersion is required. Install it, then run this script again."
}

if (-not (Test-Path -LiteralPath (Join-Path $venv 'Scripts\\python.exe'))) {
    & py "-$requiredVersion" -m venv $venv
    if ($LASTEXITCODE -ne 0) { throw 'Failed to create the project virtual environment.' }
}

$python = Join-Path $venv 'Scripts\\python.exe'
& $python -c "import sys; assert sys.version_info[:2] == (3, 12), sys.version"
if ($LASTEXITCODE -ne 0) {
    throw 'The existing virtual environment does not use Python 3.12. Remove only phi-worker/.venv, then rerun this script.'
}
& $python -m pip install --upgrade pip
if ($LASTEXITCODE -ne 0) { throw 'Failed to update pip.' }
& $python -m pip install -r $requirements
if ($LASTEXITCODE -ne 0) { throw 'Failed to install project dependencies.' }

& $python --version
& $python -m pytest --version

if (-not $SkipTests) {
    & (Join-Path $PSScriptRoot 'run_tests.cmd')
    if ($LASTEXITCODE -ne 0) { throw 'The AleFrontier test suite failed.' }
}
