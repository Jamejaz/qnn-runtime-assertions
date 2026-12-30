"""The rescored held-out files differ from the k-orig ones only in the QAE++ entries (and qae_k, seconds)."""
import json, sys
QAE = {"QAE++ fid. (trusted)", "QAE++ full (trusted)"}
bad = 0
for run in sys.argv[1:]:
    for new_f, old_f in (("heldout.json", "heldout_korig.json"), ("heldout_deploy.json", "heldout_deploy_korig.json")):
        try:
            n, o = json.load(open(f"{run}/rq2/{new_f}")), json.load(open(f"{run}/rq2/{old_f}"))
        except FileNotFoundError:
            continue
        diffs = []
        def walk(a, b, path):
            if isinstance(a, dict):
                for k in set(a) | set(b):
                    if k in ("seconds", "qae_k"):
                        continue
                    if k not in a or k not in b:
                        diffs.append(path + [k]); continue
                    walk(a[k], b[k], path + [k])
            elif isinstance(a, list):
                if len(a) != len(b) or any(x != y for x, y in zip(a, b)):
                    diffs.append(path)
            elif a != b:
                diffs.append(path)
        walk(n, o, [])
        other = [d for d in diffs if not any(str(x) in QAE for x in d)]
        bad += len(other)
        print(run, new_f, "QAE++ entries changed:", len(diffs) - len(other), "other entries changed:", len(other), other[:3])
sys.exit(1 if bad else 0)
