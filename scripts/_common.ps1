# Shared helpers for the Windows run scripts. Dot-sourced by run_rq3.ps1 and run_seed.ps1; not run on its own.
# Works in Windows PowerShell 5.1 and PowerShell 7.

$Root = Split-Path -Parent $PSScriptRoot
Set-Location $Root

$Py = @((Join-Path $Root ".venv\Scripts\python.exe"), (Join-Path $Root ".venv/bin/python")) |
      Where-Object { Test-Path $_ } | Select-Object -First 1
if (-not $Py) { throw "No .venv found in $Root. Run scripts\setup.ps1 first." }

$env:PYTHONPATH = Join-Path $Root "src"
$env:PYTHONUTF8 = "1"            # log files and reports contain characters such as plus-minus and >= signs
$env:PYTHONIOENCODING = "utf-8"
try { [Console]::OutputEncoding = New-Object System.Text.UTF8Encoding $false } catch { }
$Inv = [Globalization.CultureInfo]::InvariantCulture

function Split-List([string[]]$Items) {
    # Accepts "-Seeds 0,1", "-Seeds 0 1" and "-File ... -Seeds 0,1" (which arrives as one string).
    @($Items | ForEach-Object { "$_" -split "[,\s]+" } | Where-Object { $_ -ne "" })
}

function Set-Threads([int]$Threads) {
    if ($Threads -gt 0) { $env:OMP_NUM_THREADS = "$Threads"; $env:MKL_NUM_THREADS = "$Threads" }
}

function Invoke-Py {
    # python -m <Module> <PyArgs>. Throws on a non-zero exit code. With -OutFile, saves stdout as UTF-8.
    param([string]$Module, [string[]]$PyArgs = @(), [string]$OutFile = "")
    Write-Host ("[{0}] {1} {2}" -f (Get-Date -Format "HH:mm"), $Module, ($PyArgs -join " "))
    if ($OutFile) {
        $text = & $Py -m $Module @PyArgs
        if ($LASTEXITCODE -ne 0) { throw "$Module failed (exit code $LASTEXITCODE)" }
        [IO.File]::WriteAllLines((Join-Path $Root $OutFile), [string[]]@($text), (New-Object System.Text.UTF8Encoding $false))
    } else {
        & $Py -m $Module @PyArgs
        if ($LASTEXITCODE -ne 0) { throw "$Module failed (exit code $LASTEXITCODE)" }
    }
}

function Write-MachineInfo([string]$Path) {
    # Records where a batch of runs was produced (for the paper's reproducibility statement).
    $lines = @(("date: " + (Get-Date -Format "yyyy-MM-dd HH:mm")),
               ("machine: " + [Environment]::MachineName),
               ("os: " + [Environment]::OSVersion.VersionString),
               ("logical cores: " + [Environment]::ProcessorCount),
               ("OMP_NUM_THREADS: " + $env:OMP_NUM_THREADS))
    try { $lines += ("RAM GB: " + [math]::Round((Get-CimInstance Win32_ComputerSystem).TotalPhysicalMemory / 1GB, 1)) } catch { }
    $lines += @(& $Py -c "import platform, torch, numpy, scipy, sklearn, pennylane as q; print('python', platform.python_version()); print('torch', torch.__version__, '| torch threads', torch.get_num_threads()); print('numpy', numpy.__version__, '| scipy', scipy.__version__, '| scikit-learn', sklearn.__version__, '| pennylane', q.__version__)")
    New-Item -ItemType Directory -Force -Path (Split-Path -Parent (Join-Path $Root $Path)) | Out-Null
    [IO.File]::WriteAllLines((Join-Path $Root $Path), [string[]]$lines, (New-Object System.Text.UTF8Encoding $false))
}

function Invoke-Controls([string]$Run) {
    # Standard controls for a finished run (P1 / C0 / P2, realness test, trusted-set sweep) and the
    # independent clean-model check. Skipped when already done; a failure here does not stop the batch.
    if (-not (Test-Path "$Run/rq2/results.json")) { return }
    try {
        if (-not (Test-Path "$Run/rq2/controls.json")) { Invoke-Py "experiments.rq2_controls" @("--run", $Run) }
        foreach ($s in 1, 2, 3) {  # three independent clean models (cached in runs/rq1/independent_clean_s*.pt)
            if (-not (Test-Path "$Run/control_s$s.json")) { Invoke-Py "experiments.rq1_control" @("--run", $Run, "--seed", "$s") }
        }
        if (-not (Test-Path "$Run/rq2/realness_null.json")) { Invoke-Py "experiments.realness_null" @("--run", $Run) }
    } catch { Write-Warning "Controls FAILED for $Run : $_" }
}
