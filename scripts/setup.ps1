<#  One-time setup on Windows. From the repo folder:
        powershell -ExecutionPolicy Bypass -File scripts\setup.ps1
    Creates .venv, installs the requirements, downloads MNIST, runs the 26 tests,
    and says whether this machine can run two jobs side by side.                       #>

$Root = Split-Path -Parent $PSScriptRoot
Set-Location $Root

$venvPy = @((Join-Path $Root ".venv\Scripts\python.exe"), (Join-Path $Root ".venv/bin/python")) |
          Where-Object { Test-Path $_ } | Select-Object -First 1
if (-not $venvPy) {
    if (Get-Command py -ErrorAction SilentlyContinue) { $exe = "py"; $pre = @("-3") }
    elseif (Get-Command python -ErrorAction SilentlyContinue) { $exe = "python"; $pre = @() }
    else { throw "Python not found. Install Python 3.12 from python.org (tick 'Add python.exe to PATH'), then reopen PowerShell." }
    & $exe @pre -c "import sys; sys.exit(0 if sys.version_info >= (3, 10) else 1)"
    if ($LASTEXITCODE -ne 0) { throw "Python 3.10 or newer is needed. Install Python 3.12 from python.org (tick 'Add python.exe to PATH'), then reopen PowerShell." }
    Write-Host "Creating .venv ..."
    & $exe @pre -m venv .venv
    if ($LASTEXITCODE -ne 0) { throw "Could not create .venv" }
    $venvPy = @((Join-Path $Root ".venv\Scripts\python.exe"), (Join-Path $Root ".venv/bin/python")) |
              Where-Object { Test-Path $_ } | Select-Object -First 1
}

Write-Host "Installing requirements (torch is about 200 MB) ..."
& $venvPy -m pip install --upgrade pip
& $venvPy -m pip install -r requirements.txt
if ($LASTEXITCODE -ne 0) { throw "pip install failed" }

$env:PYTHONPATH = Join-Path $Root "src"
$env:PYTHONUTF8 = "1"
Write-Host "Downloading MNIST (first time only) ..."
& $venvPy -c "from experiments.data import load_dataset; load_dataset('mnist'); print('MNIST ready')"
if ($LASTEXITCODE -ne 0) { throw "MNIST download failed. Check the internet connection and run setup again." }

Write-Host "Running the tests ..."
& $venvPy -m pytest -q
if ($LASTEXITCODE -ne 0) { throw "Some tests failed. Fix them before running experiments." }

$cores = [Environment]::ProcessorCount
$ram = 0
try { $ram = [math]::Round((Get-CimInstance Win32_ComputerSystem).TotalPhysicalMemory / 1GB) } catch { }
Write-Host ""
Write-Host "Setup OK. This machine: $cores logical cores, $ram GB RAM."
# Two jobs at the 4,096-copy stage did not fit in 8 GB on the cloud machine, so 16 GB is the bar for two at once.
if ($ram -ge 16 -and $cores -ge 4) {
    $half = [math]::Floor($cores / 2)
    Write-Host "You can run two PowerShell windows side by side:"
    Write-Host "  window 1:  .\scripts\run_rq3.ps1 -Triggers full -Threads $half"
    Write-Host "  window 2:  .\scripts\run_rq3.ps1 -Triggers real -Threads $half"
} else {
    Write-Host "Run one job at a time:  .\scripts\run_rq3.ps1"
}
