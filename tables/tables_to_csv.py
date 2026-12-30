"""Write the result tables as CSV (Tables 5, 6, 7 and S1-S16) from tables/values.txt.

The cells are the printed values with the typesetting marks removed. Tables 3 and 4 describe the tests and the study
design; they hold no results and are kept as fixed CSV files. Run from the package root after
`python tables/compute_values.py`:

    python tables/tables_to_csv.py
"""
import csv
import re
from pathlib import Path

ROOT = Path(__file__).resolve().parent.parent
FILLED = (ROOT / "tables" / "values.txt").read_text()
HEAD = {
    "table5_attack_validity": ("ATTACK_ROWS", ["group", "trigger_Fstar", "measured_fidelity", "ASR", "CA_(dCA)", "valid_seeds", "transfer", "m_circ", "KT_copies"]),
    "table6_detection_rates": ("OPP_ROWS", ["test_TPR/FPR_percent", "MNIST_real_0.9", "Ising_complex_0.99", "Ising_real_0.99", "Ising_complex_0.999", "Ising_real_0.999"]),
    "tableS1_detection_P2_AUC_4096": ("DETECT_ROWS", ["group", "trigger_Fstar", "shadow_IF", "realness", "sign_shadows", "sign_X_basis", "QAE++_fid", "QAE++_full_2m", "readout_IF"]),
    "tableS2_deployment": ("DEPLOY_ROWS", ["group", "trigger_Fstar", "shadow_IF", "realness", "sign_shadows", "sign_X_basis", "QAE++_fid", "readout_IF"]),
    "tableS3_attack_details": ("ATTACKX_ROWS", ["group", "trigger_Fstar", "CA_clean", "CA_victim", "base_rate_mean;max", "min_recall", "F_range_5-95", "ASR_1024;4096_shots", "valid_1024;4096_shots"]),
    "tableS4_generality": ("GEN_ROWS", ["group", "variant", "ASR", "valid", "shadow_IF", "realness", "sign_shadows", "sign_X_basis", "QAE++_fid", "readout_IF"]),
    "tableS5_noise_realness": ("NOISE_ROWS", ["noise", "strength", "FPR_MNIST", "FPR_Ising", "TPR_MNIST"]),
    "tableS6_readout_error": ("READOUT_ROWS", ["readout", "a,b", "FPR_realness_MNIST", "FPR_realness_Ising", "FPR_sign_shadows_MNIST", "FPR_sign_shadows_Ising", "FPR_sign_X_MNIST", "FPR_sign_X_Ising", "TPR_realness", "TPR_sign_shadows", "TPR_sign_X"]),
    "tableS7_training_pairs": ("TRAINPAIR_ROWS", ["group", "trigger_Fstar", "shadow_IF", "realness", "sign_shadows", "sign_X_basis", "QAE++_fid", "QAE++_full_2m", "readout_IF", "max_paired_diff"]),
    "tableS8_calibrated_thresholds": ("CALIB_ROWS", ["data", "trigger_Fstar", "shadow_IF_TPR/FPR", "QAE++_fid_TPR/FPR", "QAE++_full_TPR/FPR", "readout_IF_TPR/FPR"]),
    "tableS9_subspace_checks": ("SUB_ROWS", ["trigger_Fstar", "AUC_256_[min]", "AUC_1024_[min]", "AUC_4096_[min]", "copies_grid", "copies_pow2", "KT_copies", "TPR/FPR_max", "AUC_readout_0.005", "AUC_readout_0.01"]),
    "tableS10_parity_sensitivity": ("PS_ROWS", ["trigger_Fstar", "all500_AUC_1024_[min]", "all500_AUC_4096_[min]", "all500_copies", "all500_FPR_max", "definite_parity_AUC_1024_[min]", "definite_parity_AUC_4096_[min]", "definite_parity_copies", "definite_parity_FPR_max"]),
    "tableS11_ising_parity_populations": ("PARPOP_ROWS", ["set", "states", "even_le_1e-9", "even_1e-9_to_1e-6", "no_definite_parity", "odd", "largest_g_without_parity"]),
    "tableS12_mirror_and_learned_support": ("MIRSUP_ROWS", ["group", "trigger_Fstar", "AUC_256_[min]", "AUC_1024_[min]", "AUC_4096_[min]", "copies", "TPR/FPR_max"]),
    "tableS13_learned_support_settings": ("LSVAR_ROWS", ["setting", "dimensions"] + [f"{a}_AUC_{m}" for a in ("parity_preserving", "mirror_symmetric", "support_trained") for m in (1024, 4096)] + ["FPR"]),
    "tableS14_all_500_pairs": ("ALL500_ROWS", ["trigger_Fstar", "parity", "mirror", "learned_support", "realness", "sign_shadows", "sign_X_basis", "shadow_IF", "QAE++_fid", "QAE++_full_2m", "readout_IF"]),
    "table7_attackers": ("YZ_TAB_ROWS", ["group", "Fstar", "valid_exact,4096_shots", "parity", "mirror", "learned_support", "realness", "sign_X_basis", "best_other"]),
    "tableS15_attackers": ("YZ_SUPP_ROWS", ["group", "row", "real_0.9", "real_0.99", "parity_preserving_0.9", "parity_preserving_0.99", "mirror_symmetric_0.99", "support_trained_0.99"]),
    "tableS16_dose_thresholds": ("DOSESENS_ROWS", ["data", "model", "tau,tau_cold", "pi_0.1", "pi_0.2", "pi_0.3", "pi_0.5", "pi_1"]),
}


def rows_of(key):
    m = re.search(r"^" + key + r": (.*?)(?=^[A-Z0-9_]+: |\Z)", FILLED, re.S | re.M)
    return m.group(1).strip().split("\n")


def clean(c):
    c = re.sub(r"\{\\tiny\$\\,\\pm\$\.?(\d+)\}", r" ±0.\1", c)
    c = re.sub(r"\{\\tiny\$\\,\\pm\$(\d[\d.]*)\}", r" ±\1", c)
    c = re.sub(r"\\textbf\{([^{}]*)\}", r"\1", c)
    c = re.sub(r"\\(emph|textit)\{([^{}]*)\}", r"\2", c)
    c = re.sub(r"\{\\tiny\s*([^{}]*)\}", r"\1", c)
    c = c.replace("\\quad ", "").replace("$^{\\ddagger}$", " (backdoor not valid)").replace("$^{\\S}$", " (at most half valid with 4,096 shots)")
    c = c.replace("$>$", ">").replace("$\\star$", "*").replace("\\%", "%").replace("--", "-").replace("$", "")
    c = re.sub(r"\\multirow\{\d+\}\{\*\}\{([^{}]*)\}", r"\1", c)
    c = c.replace("\\,", "").replace("\\", "").replace("{", "").replace("}", "")
    return " ".join(c.split())


(ROOT / "tables").mkdir(exist_ok=True)
for name, (key, head) in HEAD.items():
    group, out = "", []
    for line in rows_of(key):
        line = line.strip()
        if not line or line.startswith("\\midrule"):
            continue
        m = re.match(r"\\multicolumn\{\d+\}\{@\{\}l\}\{(.*)\}\s*\\\\", line)
        if m:
            group = clean(m.group(1))
            continue
        cells = [clean(c) for c in re.split(r"\s*&\s*", re.sub(r"\\\\\s*$", "", line))]
        if head[0] == "group":
            if cells and cells[0] and len(cells) == len(head):        # first cell carries the group (multirow)
                group = cells[0] or group
                cells = cells[1:]
            elif cells and cells[0] == "":
                cells = cells[1:]
            cells = [group] + cells
        out.append(cells)
    with open(ROOT / "tables" / f"{name}.csv", "w", newline="") as f:
        w = csv.writer(f)
        w.writerow(head)
        w.writerows(out)
    print(name, len(out), "rows")
