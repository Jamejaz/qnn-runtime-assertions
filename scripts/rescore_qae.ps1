<#  Re-score the QAE++ rows of finished runs with the 4 Dec 2026 fix (the margin term is now measured with
    S shots instead of being computed exactly). Uses the saved QAEs; every other row stays as it is, and the
    previous file is kept as rq2\results_before_qae_fix.json. Runs that already have the fix are skipped.
    About 1-2 minutes per run. From the repo folder:
        .\scripts\rescore_qae.ps1                                                         #>
param([int]$Threads = 0)
. (Join-Path $PSScriptRoot "_common.ps1")
Set-Threads $Threads

$runs = @(Get-ChildItem "runs/rq1", "runs/rq3" -Directory -ErrorAction SilentlyContinue |
          Where-Object { Test-Path (Join-Path $_.FullName "rq2/results.json") })
$done = 0; $skipped = 0; $failed = @()
foreach ($r in $runs) {
    $rel = "runs/$($r.Parent.Name)/$($r.Name)"
    if (Select-String -Path (Join-Path $r.FullName "rq2/results.json") -Pattern '"qae_margin"' -SimpleMatch -Quiet) {
        Write-Host "skip (already fixed): $rel"; $skipped++; continue
    }
    try {
        Invoke-Py "experiments.rq2_shadow_detect" @("--run", $rel, "--qae-only")
        Invoke-Py "experiments.rq2_report" @("$rel/rq2/results.json") "$rel/rq2/summary.md"
        $done++
    } catch { Write-Warning "FAILED $rel : $_"; $failed += $rel }
}
Write-Host "QAE++ re-scored: $done, already fixed: $skipped, failed: $($failed.Count)"
