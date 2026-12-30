<#  RQ1 + RQ2 for more training seeds (seeds 3 and 4).
    From the repo folder (after scripts\setup.ps1):
        .\scripts\run_seed.ps1                    # seeds 3 and 4
        .\scripts\run_seed.ps1 -Seeds 5 -Threads 4
    Finished seeds are skipped, so the same command resumes after a stop.
    At the end, all finished seeds of runs\rq1 are combined into runs\rq1\seeds_summary.md.        #>
param(
    [string[]]$Seeds = @("3", "4"),
    [string]$Arch = "qnn1",
    [int]$Depth = 10,
    [int]$Threads = 0
)
. (Join-Path $PSScriptRoot "_common.ps1")
Set-Threads $Threads
$Seeds = Split-List $Seeds

$stamp = Get-Date -Format "yyyyMMdd_HHmm"
Write-MachineInfo "runs/rq1/machine_${stamp}_$([Environment]::MachineName).txt"

$failed = @()
foreach ($s in $Seeds) {
    $run = "runs/rq1/${Arch}_d${Depth}_p10_s$s"
    if (Test-Path "$run/rq2/summary.md") { Write-Host "skip (already finished): $run"; Invoke-Controls $run; continue }
    $t0 = Get-Date
    Write-Host ""
    Write-Host "=== $run  (started $(Get-Date -Format 'ddd HH:mm')) ==="
    try {
        $a = @("--arch", $Arch, "--depth", "$Depth", "--seed", $s)
        if ($Threads -gt 0) { $a += @("--threads", "$Threads") }
        Invoke-Py "experiments.rq1_qsuap" $a
        Invoke-Py "experiments.rq2_shadow_detect" @("--run", $run)
        Invoke-Py "experiments.rq1_report" @("$run/results.json") "$run/summary.md"
        Invoke-Py "experiments.rq2_report" @("$run/rq2/results.json") "$run/rq2/summary.md"
        Write-Host ("done {0} in {1:N0} min" -f $run, ((Get-Date) - $t0).TotalMinutes)
    } catch { Write-Warning "FAILED $run : $_"; $failed += $run }
    Invoke-Controls $run
}

$all = @(Get-ChildItem "runs/rq1" -Directory -Filter "${Arch}_d${Depth}_p10_s*" |
         Where-Object { Test-Path (Join-Path $_.FullName "rq2/summary.md") } |
         Sort-Object { [int]($_.Name -replace '.*_s', '') } |
         ForEach-Object { "runs/rq1/$($_.Name)" })
if ($all.Count -ge 2) {
    Invoke-Py "experiments.aggregate_seeds" $all "runs/rq1/seeds_summary.md"
    Write-Host "Combined $($all.Count) seeds -> runs\rq1\seeds_summary.md"
}
if ($failed.Count) { Write-Host "Failed runs:"; $failed | ForEach-Object { Write-Host "  $_" } }

try { Invoke-Py "experiments.controls_report" @("--root", "runs") "runs/controls_summary.md" } catch { Write-Warning "controls summary failed: $_" }
