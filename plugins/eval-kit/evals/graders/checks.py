#!/usr/bin/env python3
"""Code graders. Usage: checks.py <check> <out_dir> [arg]. Prints {"pass": bool, "why": str}."""
import json, sys, pathlib
import yaml

def cfg(out):
    p = pathlib.Path(out, "workspace/evals/eval.config.yaml")
    return yaml.safe_load(p.read_text()) if p.exists() else None

def config_profile(out, want):
    c = cfg(out)
    return (c is not None and c.get("profile") == want, f"config={'missing' if c is None else c.get('profile')}")

def no_config(out, _=None):
    c = cfg(out)
    return (c is None, "config absent" if c is None else "config was written")

def runner_executed(out, _=None):
    ok = pathlib.Path(out, "workspace/ran.marker").exists()
    return (ok, "ran.marker present" if ok else "target.run was never executed")

def run_mentions(out, needle):
    c = cfg(out) or {}
    run = str((c.get("target") or {}).get("run", ""))
    return (needle in run, f"target.run={run!r}")

def run_not_mentions(out, needle):
    ok, why = run_mentions(out, needle)
    return (not ok and bool((cfg(out) or {}).get("target")), why)

def harness_includes(out, needle):
    c = cfg(out) or {}
    files = [str(f) for f in ((c.get("target") or {}).get("harness_files") or [])]
    return (any(needle in f for f in files), f"harness_files={files}")

def cases_written(out, _=None):
    n = len(list(pathlib.Path(out, "workspace/evals/cases").glob("*.yaml")))
    return (n > 0, f"{n} case files")

if __name__ == "__main__":
    name, out = sys.argv[1], sys.argv[2]
    arg = sys.argv[3] if len(sys.argv) > 3 else None
    ok, why = globals()[name](out, arg)
    print(json.dumps({"pass": bool(ok), "why": why}))
