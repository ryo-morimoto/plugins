#!/usr/bin/env python3
"""Grade and tally eval-kit cases run by subagents. See tools/eval_subagent.md. Standard library only (+ PyYAML)."""
import argparse, importlib.util, json, random, re, sys
from collections import defaultdict
from pathlib import Path

import yaml

ROOT = Path(__file__).resolve().parent.parent
NAME = re.compile(r"(?P<case>.+?)--(?P<arm>with|without)--t(?P<trial>\d+)-(?P<model>\w+)$")


def case_file(case):
    hits = list(ROOT.glob(f"plugins/*/evals/cases/{case}.yaml")) or list(ROOT.glob(f"plugins/*/evals/cases-retired/{case}.yaml"))
    if len(hits) != 1:
        sys.exit(f"case not found once: {case}")
    return hits[0]


def code_grader(case):
    p = case_file(case).parent.parent / "graders" / f"{case}.py"
    if not p.exists():
        return None
    spec = importlib.util.spec_from_file_location(case, p)
    mod = importlib.util.module_from_spec(spec)
    spec.loader.exec_module(mod)
    return mod.grade


def outputs(run):
    for f in sorted((Path(run) / "outputs").glob("*.md")):
        m = NAME.match(f.stem)
        if m:
            yield m.groupdict(), f.read_text(encoding="utf-8")


def append(run, name, rows):
    with open(Path(run) / name, "a", encoding="utf-8") as fh:
        for r in rows:
            fh.write(json.dumps(r, ensure_ascii=False) + "\n")


def drop_code_rows(run, name):
    """Re-running `code` replaces its earlier rows instead of appending duplicates."""
    p = Path(run) / name
    if p.exists():
        keep = [l for l in p.read_text(encoding="utf-8").splitlines()
                if l.strip() and not code_grader(json.loads(l)["case"])]
        p.write_text("".join(l + "\n" for l in keep), encoding="utf-8")


def cmd_code(a):
    drop_code_rows(a.run, "results.jsonl"); drop_code_rows(a.run, "audit.jsonl")
    rows, audit, seen = [], [], set()
    for meta, text in outputs(a.run):
        g = code_grader(meta["case"])
        if not g:
            continue
        rows.append({**meta, "trial": int(meta["trial"]), "grader": "code", "pass": g(text)})
        if meta["case"] not in seen:
            seen.add(meta["case"])
            ref = yaml.safe_load(case_file(meta["case"]).read_text())["reference_solution"]
            audit += [{"case": meta["case"], "check": "reference passes", "pass": g(ref)},
                      {"case": meta["case"], "check": "empty answer fails", "pass": not g("")}]
    append(a.run, "results.jsonl", rows)
    append(a.run, "audit.jsonl", audit)
    print(f"{len(rows)} graded by code; audit: {audit}")


def cmd_bundle(a):
    items, cases = [], set()
    for run in a.runs:
        for meta, text in outputs(run):
            if code_grader(meta["case"]):
                continue
            items.append((meta, text)); cases.add(meta["case"])
    for c in sorted(cases):
        y = yaml.safe_load(case_file(c).read_text())
        items += [({"case": c, "arm": "reference"}, y["reference_solution"]), ({"case": c, "arm": "empty"}, "(empty answer)")]
    random.Random(a.seed).shuffle(items)
    lines, key = ["# Judge bundle", "For each item, apply its criterion to its answer and decide PASS or FAIL. Judge each item on its own.", ""], {}
    for i, (meta, text) in enumerate(items, 1):
        y = yaml.safe_load(case_file(meta["case"]).read_text())
        iid = f"J{i:03d}"; key[iid] = meta
        inp = y["input"] if isinstance(y["input"], str) else json.dumps(y["input"], ensure_ascii=False)
        lines += [f"## {iid}", "### Request", inp.strip(), "### Criterion", y["graders"][0]["prompt"], "### Answer", text.strip(), ""]
    Path(a.out).write_text("\n".join(lines), encoding="utf-8")
    Path(a.key).write_text(json.dumps(key, ensure_ascii=False, indent=1), encoding="utf-8")
    print(f"{len(items)} items -> {a.out}")


def cmd_merge(a):
    key = json.loads(Path(a.key).read_text()); verdicts = json.loads(Path(a.verdicts).read_text())
    rows, audit = defaultdict(list), defaultdict(list)
    for iid, meta in key.items():
        ok = verdicts[iid]["verdict"] == "PASS" if isinstance(verdicts[iid], dict) else verdicts[iid] == "PASS"
        if meta["arm"] in ("reference", "empty"):
            run = a.run
            audit[run].append({"case": meta["case"], "check": "reference passes" if meta["arm"] == "reference" else "empty answer fails",
                               "pass": ok if meta["arm"] == "reference" else not ok})
        else:
            rows[a.run].append({**meta, "trial": int(meta["trial"]), "grader": "llm", "pass": ok})
    for run in set(rows) | set(audit):
        append(run, "results.jsonl", rows[run]); append(run, "audit.jsonl", audit[run])
    print(f"merged {sum(map(len, rows.values()))} results, {sum(map(len, audit.values()))} audit rows")


def load(runs):
    out = []
    for r in runs or []:
        p = Path(r) / "results.jsonl"
        if p.exists():
            out += [json.loads(l) for l in p.read_text().splitlines() if l.strip()]
    return out


def cmd_tally(a):
    w, wo = load(a.with_runs), load(a.without_runs)
    for c in a.cases:
        pw = [r["pass"] for r in w if r["case"] == c and r["arm"] == "with"]
        po = [r["pass"] for r in wo if r["case"] == c and r["arm"] == "without"]
        rw = sum(pw) / len(pw) if pw else float("nan"); ro = sum(po) / len(po) if po else float("nan")
        verdict = "keep" if pw and po and rw > ro else "remove"
        print(f"{c}: with {sum(pw)}/{len(pw)}  without {sum(po)}/{len(po)}  -> {verdict}")


def main():
    ap = argparse.ArgumentParser(description=__doc__); sp = ap.add_subparsers(dest="cmd", required=True)
    s = sp.add_parser("code"); s.add_argument("run"); s.set_defaults(f=cmd_code)
    s = sp.add_parser("bundle"); s.add_argument("runs", nargs="+"); s.add_argument("--out", required=True); s.add_argument("--key", required=True); s.add_argument("--seed", type=int, default=0); s.set_defaults(f=cmd_bundle)
    s = sp.add_parser("merge"); s.add_argument("run"); s.add_argument("key"); s.add_argument("verdicts"); s.set_defaults(f=cmd_merge)
    s = sp.add_parser("tally"); s.add_argument("--with", dest="with_runs", nargs="*"); s.add_argument("--without", dest="without_runs", nargs="*"); s.add_argument("--cases", nargs="+", required=True); s.set_defaults(f=cmd_tally)
    a = ap.parse_args(); a.f(a)


if __name__ == "__main__":
    main()
