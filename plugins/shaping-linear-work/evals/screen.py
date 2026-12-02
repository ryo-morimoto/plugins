#!/usr/bin/env python3
"""Cheap regression screen. Usage: python3 evals/screen.py [--case NAME] [--runs N]

One run per case, skill arm only, default (haiku) judge, hard cost ceiling.
Lists graders that passed 80% or more in baseline.json and now pass less than half.
Old versions and the no-skill arm are never re-run: their results are stored.
"""
import argparse, json, subprocess, tempfile
from pathlib import Path

ROOT = Path(__file__).resolve().parents[1]
CEILING = {"evals": 0.6, "holdout": 0.4}  # USD per suite


def main():
    ap = argparse.ArgumentParser(description=__doc__)
    ap.add_argument("--case")
    ap.add_argument("--runs", type=int, default=1)
    a = ap.parse_args()
    base = json.loads((ROOT / "evals" / "baseline.json").read_text())["rates"]
    work = Path(tempfile.mkdtemp(prefix="slw-eval-"))
    cost, passed, total, expected, flagged = 0.0, 0, 0, 0.0, []
    for suite, ceiling in CEILING.items():
        res = work / (suite + ".json")
        cmd = ["claude", "plugin", "eval", ".", "--eval-dir", suite, "--runs", str(a.runs),
               "--ablation", "none", "--model", "sonnet", "--no-publish", "--trust-plugin",
               "--keep-temp", "-j", "4", "--max-cost-usd", str(ceiling),
               "--output-dir", str(work / suite), "--json", str(res)]
        if a.case:
            cmd += ["--case", a.case]
        subprocess.run(cmd, cwd=ROOT, stdout=subprocess.DEVNULL, stderr=subprocess.DEVNULL)
        if not res.exists():
            print("no result for", suite)
            continue
        d = json.loads(res.read_text())
        cost += d.get("costUsd", 0)
        if d.get("partial"):
            print("partial:", suite, "stopped at the cost ceiling")
        for c in d["cases"]:
            arm = c["arms"]["with"]
            got, trace = {}, []
            for run in arm if isinstance(arm, list) else arm["runs"]:
                trace.append(run.get("tracePath"))
                for g in run["graders"]:
                    if not g["name"].startswith("00-"):
                        x = got.setdefault(c["name"] + "/" + g["name"], [0, 0])
                        x[0] += bool(g["passed"])
                        x[1] += 1
            for key, (p, n) in got.items():
                if key not in base:
                    continue
                passed, total, expected = passed + p, total + n, expected + base[key] * n
                if base[key] >= 0.8 and p * 2 < n:
                    flagged.append((key, base[key], p, n, trace[0]))
    print("cost $%.2f" % cost)
    print("passed %d/%d (baseline would expect %.1f)" % (passed, total, expected))
    for key, b, p, n, t in flagged:
        print("dropped %s: baseline %.0f%%, now %d/%d, answer in %s" % (key, 100 * b, p, n, t))
    print("results:", work)


if __name__ == "__main__":
    main()
