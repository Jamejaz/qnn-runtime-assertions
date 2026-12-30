<#  Controls for every finished run that does not have them yet (P1 / C0 / P2, realness test, trusted-set
    sweep, independent clean-model check, realness test with per-input p-values), then runs\controls_summary.md.
    Safe to rerun: finished parts are skipped. About 15 min per run. From the repo folder:
        .\scripts\run_controls.ps1 [-Threads 4]                                                    #>
param([int]$Threads = 0)
. (Join-Path $PSScriptRoot "_common.ps1")
Set-Threads $Threads
$runs = @(Get-ChildItem "runs/rq1", "runs/rq3" -Directory -ErrorAction SilentlyContinue |
          Where-Object { Test-Path (Join-Path $_.FullName "rq2/results.json") } |
          ForEach-Object { "runs/$($_.Parent.Name)/$($_.Name)" })
foreach ($r in $runs) { Invoke-Controls $r }
Invoke-Py "experiments.controls_report" @("--root", "runs") "runs/controls_summary.md"
Write-Host "Controls done for $($runs.Count) runs. Summary: runs\controls_summary.md"
