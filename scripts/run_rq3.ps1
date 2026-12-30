<#  RQ3: fidelity-limited ("full") and adaptive real-amplitude ("real") QS-UAP triggers at F* = 0.5, 0.75, 0.9, 0.99.
    Each run reuses the clean model of the RQ1 run with the same seed, then trains the trigger, poisons, trains the
    victim, and runs every RQ2 detector.

    From the repo folder (after scripts\setup.ps1):
        .\scripts\run_rq3.ps1                              # seed 0, both triggers, all four levels (8 runs)
        .\scripts\run_rq3.ps1 -Triggers full -Threads 4    # one trigger per window when running two windows
        .\scripts\run_rq3.ps1 -Seeds 1,2                   # later seeds

    Finished runs are skipped, so after a stop (Ctrl+C, reboot) the same command resumes.
    After each run (about 20 min): controls (P1 / C0 / P2, realness test, trusted-set sweep), the
    independent clean-model check with three models (runs\rq1\independent_clean_s1..3.pt; each trained once
    if missing) and the realness test with per-input p-values.
    Pre-registered rule (Option_B_Research_Plan.md, 5f): if F* = 0.99 is still detected by our detector at
    AUC >= 0.95 within 1,024 copies, a 0.999 stress-test run is added for that trigger. -NoStressTest turns it off. #>
param(
    [string[]]$Seeds = @("0"),
    [string[]]$Triggers = @("full", "real"),
    [string[]]$Levels = @("0.5", "0.75", "0.9", "0.99"),
    [int]$Threads = 0,
    [switch]$NoStressTest
)
. (Join-Path $PSScriptRoot "_common.ps1")
Set-Threads $Threads

$Seeds = Split-List $Seeds
$Triggers = Split-List $Triggers
foreach ($t in $Triggers) { if ($t -notin @("full", "real")) { throw "Unknown trigger '$t'. Use full or real." } }
# Python names the run folder with str(float(F)), e.g. 0.5 -> "0.5"; normalise the same way so the folders match.
$Tags = @(foreach ($L in (Split-List $Levels)) {
    $f = [double]::Parse($L, [Globalization.NumberStyles]::Float, $Inv)
    if ($f -le 0 -or $f -ge 1) { throw "Fidelity level $L must be between 0 and 1." }
    $f.ToString("R", $Inv)
})

$stamp = Get-Date -Format "yyyyMMdd_HHmm"
Write-MachineInfo "runs/rq3/machine_${stamp}_$([Environment]::MachineName).txt"
Write-Host "RQ3 plan: seeds $($Seeds -join ', ') | triggers $($Triggers -join ', ') | F* $($Tags -join ', ') | threads $(if ($Threads) { $Threads } else { 'default' })"

$done = @(); $skipped = @(); $failed = @()
foreach ($s in $Seeds) {
    $cleanFrom = "runs/rq1/qnn1_d10_p10_s$s"
    if (-not (Test-Path (Join-Path $cleanFrom "clean.pt"))) {
        Write-Warning "Seed ${s}: $cleanFrom/clean.pt not found. Run .\scripts\run_seed.ps1 -Seeds $s first. Skipping seed $s."
        continue
    }
    foreach ($t in $Triggers) {
        $queue = New-Object System.Collections.Generic.List[string]
        foreach ($x in $Tags) { $queue.Add($x) }
        for ($i = 0; $i -lt $queue.Count; $i++) {
            $F = $queue[$i]
            $run = "runs/rq3/qnn1_d10_p10_s${s}_${t}_F$F"
            if (Test-Path "$run/rq2/summary.md") {
                Write-Host "skip (already finished): $run"; $skipped += $run
            } else {
                $t0 = Get-Date
                Write-Host ""
                Write-Host "=== $run  (started $(Get-Date -Format 'ddd HH:mm')) ==="
                try {
                    $a = @("--arch", "qnn1", "--depth", "10", "--seed", $s, "--fidelity", $F, "--trigger", $t, "--clean-from", $cleanFrom)
                    if ($Threads -gt 0) { $a += @("--threads", "$Threads") }
                    Invoke-Py "experiments.rq1_qsuap" $a
                    Invoke-Py "experiments.rq2_shadow_detect" @("--run", $run)
                    Invoke-Py "experiments.rq1_report" @("$run/results.json") "$run/summary.md"
                    Invoke-Py "experiments.rq2_report" @("$run/rq2/results.json") "$run/rq2/summary.md"
                    Write-Host ("done {0} in {1:N0} min" -f $run, ((Get-Date) - $t0).TotalMinutes)
                    $done += $run
                } catch {
                    Write-Warning "FAILED $run : $_"; $failed += $run
                    continue
                }
            }
            Invoke-Controls $run
            # Pre-registered stress-test rule, applied by script (same criterion as E1 in rq2_report.decide).
            if ($F -eq "0.99" -and -not $NoStressTest -and -not $queue.Contains("0.999")) {
                $v = & $Py -c "import json, sys; from experiments.rq2_report import decide; print(decide(json.load(open(sys.argv[1])))[:2])" "$run/rq2/results.json"
                if ($LASTEXITCODE -ne 0) { Write-Warning "Could not apply the 0.999 rule for $run" }
                elseif ("$v".Trim() -eq "E1") {
                    Write-Host "Rule: F*=0.99 is still detected (AUC >= 0.95 within 1,024 copies) -> adding the F*=0.999 stress test"
                    $queue.Add("0.999")
                } else {
                    Write-Host "Rule: F*=0.99 is not detected within 1,024 copies -> no 0.999 run"
                }
            }
        }
    }
}

Write-Host ""
Write-Host "Finished: $($done.Count) new, $($skipped.Count) already done, $($failed.Count) failed."
if ($failed.Count) { Write-Host "Failed runs (see log.txt inside each folder):"; $failed | ForEach-Object { Write-Host "  $_" } }
try { Invoke-Py "experiments.controls_report" @("--root", "runs") "runs/controls_summary.md" } catch { Write-Warning "controls summary failed: $_" }
Write-Host "Results are in runs\rq3 (controls summary: runs\controls_summary.md)."
