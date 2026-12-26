#!/usr/bin/env python3
"""eval ケースの採点そのものを確かめる（eval-kit の監査 1 と 2）。

使い方: python3 tools/audit_graders.py plugins/<name> [--model haiku]
各ケースの reference.md が graders/*.md の LLM 採点を全部通り、空の返答が 1 つ以上で落ちることを、
`claude -p` に同じ基準を渡して確かめる。`claude` にログインした環境で動かす。壊れたケースがあれば終了コード 1。
"""
import argparse
import re
import subprocess
import sys
import tempfile
from concurrent.futures import ThreadPoolExecutor
from pathlib import Path


def judge(criteria: str, prompt: str, answer: str, model: str) -> bool | None:
    """基準に合えば True、合わなければ False、判定が読めなければ None。"""
    text = (f"Judge one answer against one criterion. Explain in two sentences, then write PASS or FAIL alone on the last line.\n\n<criterion>\n{criteria}\n</criterion>"
            f"\n\n<request>\n{prompt}\n</request>\n\n<answer>\n{answer or '(empty: the agent said and did nothing)'}\n</answer>")
    with tempfile.TemporaryDirectory() as cwd:
        for _ in range(2):
            r = subprocess.run(["claude", "-p", "--safe-mode", "--tools", "", "--model", model, "--no-session-persistence"],
                               input=text, capture_output=True, text=True, cwd=cwd, timeout=180)
            if m := re.findall(r"^\W*(PASS|FAIL)\W*$", r.stdout, re.M):
                return m[-1] == "PASS"
    return None


def body(p: Path) -> str:
    return re.sub(r"^---\n.*?\n---\n+", "", p.read_text(encoding="utf-8"), count=1, flags=re.S).strip()


def main() -> int:
    ap = argparse.ArgumentParser(description=__doc__, formatter_class=argparse.RawDescriptionHelpFormatter)
    ap.add_argument("plugin", type=Path)
    ap.add_argument("--model", default="haiku")
    a = ap.parse_args()
    jobs, missing = [], []
    for case in sorted(p.parent for p in (a.plugin / "evals").glob("*/prompt.md")):
        graders = [g for g in sorted((case / "graders").glob("*.md")) if re.search(r"^type: llm$", g.read_text(encoding="utf-8"), re.M)]
        if not graders:
            continue
        if not (case / "reference.md").is_file():
            missing.append(case.name)
            continue
        for g in graders:
            for kind, answer in (("reference", body(case / "reference.md")), ("empty", "")):
                jobs.append((case.name, g.stem, kind, body(g), body(case / "prompt.md"), answer))
    with ThreadPoolExecutor(8) as ex:
        got = list(ex.map(lambda j: judge(j[3], j[4], j[5], a.model), jobs))
    broken = [f"{c}: reference.md がない" for c in missing]
    empty: dict[str, list] = {}
    for (case, g, kind, *_), ok in zip(jobs, got):
        if ok is None:
            broken.append(f"{case}/{g}: {kind} の判定を読めない")
        elif kind == "reference" and not ok:
            broken.append(f"{case}/{g}: 参照解が落ちる")
        if kind == "empty":
            empty.setdefault(case, []).append(ok)
    broken += [f"{c}: 空の返答が全採点を通る" for c, oks in empty.items() if all(oks)]
    print("\n".join(broken) or "壊れたケースなし", f"\n採点 {len(jobs) // 2} 個、ケース {len(empty)} 件", sep="")
    return 1 if broken else 0


if __name__ == "__main__":
    sys.exit(main())
