#!/usr/bin/env python3
"""eval-kit statistics. Standard library only; no LLM calls.

  bound    --confidence 0.9 --rate 0.10            trials needed to claim "failure rate < rate" with zero failures
  rate     results.jsonl [--confidence 0.9]        pass rate per version (Wilson interval), pass@k / pass^k, flaky cases
  paired   before.jsonl after.jsonl [--confidence 0.9 --rate 0.10]
                                                   paired before/after comparison; counts pass->fail pairs and decides
  discrim  results1.jsonl results2.jsonl ...       cases with the same result in every version
  judge    labels.jsonl [--judged-rate p]          judge TPR / TNR and the bias-corrected pass rate

results.jsonl, one line per trial: {"case": id, "trial": i, "version": v, "pass": bool}
labels.jsonl, one line per labeled output: {"human": bool, "judge": bool}
"""
import argparse
import json
import math
import sys
from collections import defaultdict


def load(path):
    with open(path, encoding="utf-8") as f:
        return [json.loads(line) for line in f if line.strip()]


def z_of(conf):
    # two-sided z via bisection on the normal CDF
    target = 1 - (1 - conf) / 2
    lo, hi = 0.0, 10.0
    for _ in range(100):
        mid = (lo + hi) / 2
        if 0.5 * (1 + math.erf(mid / math.sqrt(2))) < target:
            lo = mid
        else:
            hi = mid
    return (lo + hi) / 2


def wilson(k, n, conf):
    if n == 0:
        return (0.0, 1.0)
    z = z_of(conf)
    p = k / n
    d = 1 + z * z / n
    c = (p + z * z / (2 * n)) / d
    h = z * math.sqrt(p * (1 - p) / n + z * z / (4 * n * n)) / d
    return (max(0.0, c - h), min(1.0, c + h))


def zero_fail_bound(n, conf):
    """One-sided upper bound on the failure rate after n trials with zero failures: 1-(1-conf)^(1/n)."""
    return 1 - (1 - conf) ** (1 / n) if n else 1.0


def needed(conf, rate):
    """Trials needed to claim failure rate < rate at confidence conf with zero failures: n >= ln(1-conf)/ln(1-rate)."""
    return math.ceil(math.log(1 - conf) / math.log(1 - rate) - 1e-9)


def cmd_bound(a):
    n = needed(a.confidence, a.rate)
    print(json.dumps({"confidence": a.confidence, "rate": a.rate, "trials_needed_with_zero_failures": n}))


def by_case(rows):
    d = defaultdict(list)
    for r in rows:
        d[r["case"]].append(bool(r["pass"]))
    return d


def cmd_rate(a):
    rows = load(a.results)
    out = {}
    for v in sorted({r.get("version", "") for r in rows}):
        rs = [r for r in rows if r.get("version", "") == v]
        k = sum(bool(r["pass"]) for r in rs)
        lo, hi = wilson(k, len(rs), a.confidence)
        cases = by_case(rs)
        out[v or "(none)"] = {
            "trials": len(rs), "pass_rate": round(k / len(rs), 3),
            "interval": [round(lo, 3), round(hi, 3)],
            "pass_at_k": round(sum(any(x) for x in cases.values()) / len(cases), 3),
            "pass_hat_k": round(sum(all(x) for x in cases.values()) / len(cases), 3),
            "flaky_cases": sorted(c for c, x in cases.items() if any(x) and not all(x)),
        }
    print(json.dumps(out, ensure_ascii=False, indent=1))


def cmd_paired(a):
    before, after = load(a.before), load(a.after)
    key = lambda r: (r["case"], r.get("trial", 0))
    b = {key(r): bool(r["pass"]) for r in before}
    pairs = [(b[key(r)], bool(r["pass"]), r["case"]) for r in after if key(r) in b]
    after_keys = {key(r) for r in after}
    missing = sorted({k[0] for k in b if k not in after_keys})   # a crash or hang leaves no after result
    n_missing = sum(1 for k in b if k not in after_keys)
    n = sum(1 for x, _, _ in pairs if x)   # only before-pass pairs can regress
    regress = sorted({c for x, y, c in pairs if x and not y})
    improve = sorted({c for x, y, c in pairs if y and not x})
    n_reg = sum(1 for x, y, _ in pairs if x and not y)
    need = needed(a.confidence, a.rate)
    if n_reg:
        verdict = "reject: some pairs passed before and failed after; restore half of the removed group and rerun"
    elif n_missing:
        verdict = f"undecided: {n_missing} before trials have no after result; rerun them before deciding"
    elif n < need:
        verdict = f"undecided: {n} before-pass pairs; need {need} with zero regressions"
    else:
        verdict = f"accept: regression rate < {a.rate:.0%} at confidence {a.confidence}"
    print(json.dumps({
        "paired_trials": len(pairs), "paired_trials_before_pass": n, "regressions": n_reg, "improvements": sum(1 for x, y, _ in pairs if y and not x),
        "regressed_cases": regress, "improved_cases": improve,
        "upper_bound_regression_rate": round(zero_fail_bound(n, a.confidence), 3) if n_reg == 0 else None,
        "verdict": verdict,
        "unpaired_after": len(after) - len(pairs),
        "unpaired_before": n_missing, "cases_missing_after": missing,
    }, ensure_ascii=False, indent=1))


def cmd_discrim(a):
    per = defaultdict(dict)
    for path in a.results:
        for c, xs in by_case(load(path)).items():
            per[c][path] = sum(xs) / len(xs)
    same = sorted(c for c, d in per.items() if len(d) == len(a.results) and len(set(d.values())) == 1)
    always_pass = [c for c in same if list(per[c].values())[0] == 1.0]
    always_fail = [c for c in same if list(per[c].values())[0] == 0.0]
    print(json.dumps({"versions": len(a.results), "cases": len(per),
                      "always_pass_graduate_to_regression": always_pass,
                      "always_fail_check_task_or_grader": always_fail,
                      "discriminating": sorted(set(per) - set(same))}, ensure_ascii=False, indent=1))


def cmd_judge(a):
    rows = load(a.labels)
    tp = sum(r["human"] and r["judge"] for r in rows)
    fn = sum(r["human"] and not r["judge"] for r in rows)
    tn = sum((not r["human"]) and (not r["judge"]) for r in rows)
    fp = sum((not r["human"]) and r["judge"] for r in rows)
    tpr = tp / (tp + fn) if tp + fn else None
    tnr = tn / (tn + fp) if tn + fp else None
    out = {"n": len(rows), "human_pass": tp + fn, "human_fail": tn + fp, "TPR": tpr, "TNR": tnr,
           "raw_agreement": (tp + tn) / len(rows) if rows else None}
    warn = []
    if (tn + fp) < 30 or (tp + fn) < 30:
        warn.append("fewer than 30 human pass or fail labels; TPR/TNR intervals are too wide to rely on")
    if a.judged_rate is not None and tpr is not None and tnr is not None and tpr + tnr - 1 > 0.05:
        theta = (a.judged_rate + tnr - 1) / (tpr + tnr - 1)
        out["corrected_pass_rate"] = round(min(1.0, max(0.0, theta)), 3)
    out["warnings"] = warn
    print(json.dumps(out, ensure_ascii=False, indent=1))


def main():
    ap = argparse.ArgumentParser(description=__doc__, formatter_class=argparse.RawDescriptionHelpFormatter)
    sp = ap.add_subparsers(dest="cmd", required=True)
    p = sp.add_parser("bound"); p.add_argument("--confidence", type=float, default=0.9); p.add_argument("--rate", type=float, default=0.10); p.set_defaults(f=cmd_bound)
    p = sp.add_parser("rate"); p.add_argument("results"); p.add_argument("--confidence", type=float, default=0.9); p.set_defaults(f=cmd_rate)
    p = sp.add_parser("paired"); p.add_argument("before"); p.add_argument("after"); p.add_argument("--confidence", type=float, default=0.9); p.add_argument("--rate", type=float, default=0.10); p.set_defaults(f=cmd_paired)
    p = sp.add_parser("discrim"); p.add_argument("results", nargs="+"); p.set_defaults(f=cmd_discrim)
    p = sp.add_parser("judge"); p.add_argument("labels"); p.add_argument("--judged-rate", type=float); p.set_defaults(f=cmd_judge)
    a = ap.parse_args()
    a.f(a)


if __name__ == "__main__":
    sys.exit(main())
