#!/usr/bin/env python3
"""変更を預ける範囲の線（.agents/entrusting.json）を、使う相手ごとの形にし、効かせ、実績を数える。

依存は標準ライブラリと git だけ（Python 3.11+）。調べるリポジトリの中で動かす。

    entrust.py check <range> [--line <path>]             変更を「聞く・別の確認・通す」に分ける。聞く物があれば終了コード 1
    entrust.py board <range> <out.html> [--line <path>]  人が扱いを動かし、過去の変更への効き方を見る画面
    entrust.py brief [--line <path>]                     AI への指示の文
    entrust.py record <range> [--line <path>]            預けた後の件数と間違いから、広げてよいか、戻すかを見る
    entrust.py passed <key> --by <誰> --note <見た所>    書いた者でない読み手が通したことを残す
    entrust.py hook-start / hook-land                    Claude Code のフックが呼ぶ

線は、変更の前の版を使う。だから、変更が自分にかかる線をゆるめても効かない。
--line は、リポジトリに置く前の下書きを読むとき。前の版に線があれば、そちらが勝つ。
"""

from __future__ import annotations

import argparse
import hashlib
import json
import os
import re
import shlex
import subprocess
import sys
from datetime import datetime, timezone
from functools import lru_cache
from pathlib import Path

HOME = ".agents/entrusting.json"  # リポジトリの中の正本
ROUTE = {"A": "ask", "B": "verify", "C": "pass", "D": "pass"}
WORD = {"ask": "あなたに聞く", "verify": "別の確認を通す", "pass": "そのまま通す"}


def git(*args: str, cwd: str | None = None) -> str:
    r = subprocess.run(["git", "-c", "core.quotePath=false", *args], cwd=cwd, capture_output=True, text=True, encoding="utf-8")
    if r.returncode:
        raise RuntimeError(f"git {args[0]}: {r.stderr.strip()}")
    return r.stdout


@lru_cache(maxsize=None)
def pattern(glob: str) -> re.Pattern:
    """`**/` は 0 段以上のフォルダ、末尾の `**` は残り全部、`*` と `?` は「/」をまたがない。"""
    out = re.sub(r"\*\*/|\*\*|\*|\?|[^*?]+", lambda m: {"**/": "(?:.*/)?", "**": ".*", "*": "[^/]*", "?": "[^/]"}.get(m[0]) or re.escape(m[0]), glob)
    return re.compile(out)


def hit(file: str, globs: list[str]) -> bool:
    return any(pattern(g).fullmatch(file) for g in globs)


def parse(text: str) -> dict:
    line = json.loads(text)
    bad = [] if line.get("events") else ["events が無い"]
    for e in line.get("events", []):
        name = e.get("id", "id の無い出来事")
        if e.get("tier") not in ROUTE:
            bad.append(f"{name}: tier が A〜D でない")
        if not e.get("id") or not e.get("what") or not isinstance(e.get("paths"), list):
            bad.append(f"{name}: id、what、paths のどれかが無い")
    if bad:
        raise ValueError("線を読めません: " + "、".join(bad))
    return line


def line_at(rev: str, cwd: str | None = None) -> dict | None:
    """その版の線。無いときだけ None。あるのに読めないときは、無いことにせず止まる。"""
    try:
        text = git("show", f"{rev}:{HOME}", cwd=cwd)
    except RuntimeError:
        return None
    return parse(text)


def commits(rng: str) -> list[dict]:
    raw = git("log", "--no-merges", "--name-only", "--no-renames", "--format=%x1e%h%x1f%cI%x1f%s%x1f%b%x1f", rng)
    out = []
    for block in raw.split("\x1e")[1:]:
        cid, at, subject, body, files = block.split("\x1f")
        out.append({"id": cid, "at": datetime.fromisoformat(at), "subject": subject, "body": body, "files": [f for f in files.split("\n") if f]})
    return out


def touched(line: dict, files: list[str]) -> list[dict]:
    """変更が当たりうる出来事を、重い順に。場所で決まる下限で、これより軽くは扱わない。"""
    return sorted((e for e in line["events"] if any(hit(f, e["paths"]) for f in files)), key=lambda e: e["tier"])


def route(line: dict, files: list[str]) -> tuple[str, list[str]]:
    if HOME in files:
        return "ask", ["線そのものを変える"]
    events = touched(line, files)
    if not events:
        return "ask", ["どの出来事にも当たらない場所。線に足りない所がある"]
    top = [e for e in events if e["tier"] == events[0]["tier"]]
    to = ROUTE[top[0]["tier"]]
    if to == "ask" and all(e.get("closed") for e in top):  # 機械で塞いだ A は、人でなく別の確認へ
        to = "verify"
    return to, [e["what"] for e in top]


def check(draft: dict | None, rng: str) -> int:
    count, all_ = dict.fromkeys(WORD, 0), commits(rng)
    for c in all_:
        line = line_at(c["id"] + "^") or draft
        if not line:
            raise ValueError(f"線がありません: {HOME}")
        to, why = route(line, c["files"])
        count[to] += 1
        if to != "pass":
            print(f"{WORD[to]}\t{c['id']}\t{c['subject'][:70]}", *(f"\t{w}" for w in why), sep="\n")
    for e in (draft or {}).get("events", []):
        if not any(hit(f, e["paths"]) for c in all_ for f in c["files"]):
            print(f"注意: 「{e['what']}」に当たる変更が 1 件も無い。paths の書き間違いか、起きたことが無いかを見る")
    print(" / ".join(f"{WORD[k]} {n}" for k, n in count.items()))
    return 1 if count["ask"] else 0


def brief(line: dict) -> str:
    def of(*tiers: str) -> str:
        return "\n".join(f"- {e['what']}" for e in line["events"] if e["tier"] in tiers) or "- （なし）"

    return f"""## 預かっている変更の扱い

{line.get('summary', '')}

次のことが起きうる変更は、入れる前に、何ができるようになり、何ができなくなり、どう戻すかを 1 文ずつで伝え、返事を待つ。
{of('A')}

次のことが起きうる変更は、書いた者でない agent に読ませてから入れる。読むのは、この変更のせいで実際に起きるかだけ。直して読み直すのは 1 回まで。残れば、そう伝えて止まる。
{of('B')}

それ以外は、聞かずに進めてよい。場所だけを見ると軽くても、上のことが起きうるなら重く扱う。逆に、軽くはしない。
詳しくは `{HOME}`。"""


def day(text: str) -> datetime:
    return datetime.fromisoformat(text).astimezone()  # 日付だけなら、この機械の時刻で、その日の始まり


def worst_rate(misses: int, n: int) -> float:
    """n 件のうち misses 件が間違いだったとき、失敗率がありうる上限（95%、片側）。"""
    if misses >= n:
        return 1.0
    lo, hi = 0.0, 1.0
    for _ in range(40):
        p = (lo + hi) / 2
        term = tail = (1 - p) ** n
        for k in range(misses):
            term *= (n - k) / (k + 1) * p / (1 - p)
            tail += term
        lo, hi = (p, hi) if tail > 0.05 else (lo, p)
    return hi


def evidence(line: dict, cs: list[dict]) -> dict[str, dict]:
    """出来事ごとの、最後に扱いを決めてからの件数と、後で見つかった間違い。預けた日（agreed）が無ければ空。"""
    if not line.get("agreed"):
        return {}
    out = {}
    for e in line["events"]:
        since = max([day(line["agreed"])] + [day(m["date"]) for m in line.get("moves", []) if m["event"] == e["id"]])
        n = sum(1 for c in cs if c["at"] >= since and any(hit(f, e["paths"]) for f in c["files"]))
        misses = sum(1 for m in line.get("misses", []) if m["event"] == e["id"] and day(m["date"]) >= since)
        out[e["id"]] = {"n": n, "misses": misses, "worst": round(worst_rate(misses, max(n, misses)) * 100) if n or misses else None}
    return out


def record(line: dict, rng: str) -> None:
    seen = evidence(line, commits(rng))
    if not seen:
        raise ValueError("預けた日（agreed）がありません。人が線を認めた日を書いてください")
    for e in line["events"]:
        x = seen[e["id"]]
        if x["misses"]:
            say = "戻す。見逃した検査を直すまで、広げない" if e["tier"] != "A" else "広げない。見逃した検査を直す"
        elif e["tier"] in "CD":
            say = "このまま"
        elif x["n"] < 25:
            say = f"まだ分からない（間違い 0 のまま 25 件が目安。あと {25 - x['n']} 件）"
        else:
            say = "広げる案を出せる。自動で気づけて、すぐ戻せるときだけ。決めるのは人"
        rate = "" if x["worst"] is None else f"、失敗率は高くて {x['worst']}%"
        print(f"{e['tier']}  {e['what']}\n   {x['n']} 件、後で見つかった間違い {x['misses']} 件{rate}\n   → {say}")


def today(line: dict, c: dict) -> str:
    """比べるための、今の扱い。ask: 門で止まった、gate: 門を通った、slip: 聞く場所だが門を通っていない、none: 判定なし。"""
    now = line.get("today")
    if not now:
        return "none"
    asks = any(hit(f, now["ask"]) for f in c["files"])
    if re.search(now["gated"], c["body"]):
        return "ask" if asks else "gate"
    return "slip" if asks else "none"


def board(line: dict, rng: str, out: Path) -> None:
    found = commits(rng)
    cs = [{"id": c["id"], "s": c["subject"][:90], "e": [e["id"] for e in touched(line, c["files"])], "today": today(line, c)} for c in found]
    data = json.dumps({"line": line, "cs": cs, "seen": evidence(line, found)}, ensure_ascii=False).replace("<", "\\u003c")
    html = (Path(__file__).parent / "board.html").read_text(encoding="utf-8")
    out.write_text(html.replace("/*DATA*/null", data, 1), encoding="utf-8")
    print(f"{out}: 出来事 {len(line['events'])}、変更 {len(cs)}")


# ここから下は、取り込む直前に効かせる所 -------------------------------------------------

def default_branch(cwd: str) -> str:
    try:
        return git("symbolic-ref", "--short", "refs/remotes/origin/HEAD", cwd=cwd).strip().removeprefix("origin/")
    except RuntimeError:
        names = git("for-each-ref", "--format=%(refname:short)", "refs/heads/main", "refs/heads/master", cwd=cwd).split()
        return names[0] if names else ""


def blobs(cwd: str, base: str, head: str | None, adds: tuple[str, ...] = ()) -> dict[str, str]:
    """base から変わった file と、その中身の番号。head が None なら、これから commit する物。adds は、同じ命令の中でこれから add する場所。"""
    if head:
        raw = git("diff", "--raw", "-z", "--no-renames", "--no-abbrev", f"{base}...{head}", cwd=cwd)
    else:
        raw = git("diff", "--raw", "-z", "--no-renames", "--no-abbrev", "--cached", base, cwd=cwd)
    parts = raw.split("\0")
    out = {parts[i + 1]: parts[i].split()[3] for i in range(0, len(parts) - 1, 2)}
    if adds:
        names = git("diff", "--name-only", "-z", "--no-renames", base, "--", *adds, cwd=cwd).split("\0") + git("ls-files", "-z", "--others", "--exclude-standard", "--full-name", "--", *adds, cwd=cwd).split("\0")
        top = Path(git("rev-parse", "--show-toplevel", cwd=cwd).strip())
        for f in filter(None, names):
            out[f] = git("hash-object", "--", str(top / f), cwd=cwd).strip() if (top / f).is_file() else "0" * 40
    return out


def key_of(files: dict[str, str]) -> str:
    return hashlib.sha256("\0".join(f"{f}\0{b}" for f, b in sorted(files.items())).encode()).hexdigest()[:16]


def ledger(cwd: str) -> Path:
    return Path(cwd, git("rev-parse", "--git-common-dir", cwd=cwd).strip(), "entrusting", "passed.jsonl")


def has_passed(cwd: str, key: str) -> bool:
    try:
        return any(json.loads(x)["key"] == key for x in ledger(cwd).read_text(encoding="utf-8").splitlines())
    except FileNotFoundError:
        return False


def words(part: str) -> list[str]:
    try:
        w = shlex.split(part)
    except ValueError:
        w = part.split()
    while w and re.fullmatch(r"[A-Za-z_]\w*=.*", w[0]):
        w = w[1:]
    return w


def operands(args: list[str], valued: tuple[str, ...]) -> list[str]:
    """選択肢と、その値を除いた残り。"""
    out, skip = [], False
    for x in args:
        if skip:
            skip = False
        elif x in valued:
            skip = True
        elif not x.startswith("-"):
            out.append(x)
    return out


def landings(command: str, cwd: str):
    """取り込む操作ごとに (場所, 前の版, 後の版, これから add する場所)。後の版は、commit の前なら None、ここから見られなければ ""。

    線の gate が "push" なら、送る時だけ。そうでなければ、既定のブランチに入る時だけ。同じ変更を 2 度は聞かない。
    """
    adds: list[str] = []
    here = None  # 同じ命令の中で切り替えたブランチ
    for part in re.split(r"&&|\|\||[;\n|]", command):
        w = words(part)
        if w[:1] == ["cd"] and len(w) > 1:
            cwd = os.path.join(cwd, os.path.expanduser(w[1]))
            continue
        merging = w[:3] == ["gh", "pr", "merge"]
        if w[:1] != ["git"] and not merging:
            continue
        w = w[3:] if merging else w[1:]
        while not merging and w and w[0].startswith("-"):
            if w[0] == "-C" and len(w) > 1:
                cwd = os.path.join(cwd, os.path.expanduser(w[1]))
            w = w[2:] if w[0] in ("-C", "-c") else w[1:]
        if not w and not merging:
            continue
        verb, rest = ("pr", w) if merging else (w[0], w[1:])
        if verb == "add":
            adds += [x for x in rest if not x.startswith("-")] or [":/"]
        elif verb in ("switch", "checkout") and "--" not in rest and (names := operands(rest, ())):
            if {"-c", "-C", "-b", "-B"} & set(rest) or ok(cwd, f"refs/heads/{names[0]}"):
                here = names[0]
        if verb not in ("commit", "merge", "push", "pr") or "--dry-run" in rest:
            continue
        branch, main_ = here or git("branch", "--show-current", cwd=cwd).strip(), default_branch(cwd)
        on_push = (line_at("HEAD", cwd) or {}).get("gate") == "push"
        remote = f"origin/{main_}"
        if verb == "push":
            to = [x.split(":")[-1].removeprefix("refs/heads/") for x in operands(rest, ("-o", "--push-option"))[1:]]
            if on_push or main_ in to and branch != main_:
                base = next((b for b in ("@{upstream}", remote) if ok(cwd, b)), "") if on_push else remote
                yield cwd, base, "HEAD" if ok(cwd, base or "-") else "", ()
        elif on_push:
            continue
        elif verb == "pr":
            yield cwd, remote, "" if operands(rest, ("-t", "--subject", "-b", "--body", "-F", "--body-file", "--match-head-commit")) or not ok(cwd, remote) else "HEAD", ()
        elif branch and branch == main_:
            if verb == "commit":
                paths = operands(rest, ("-m", "--message", "-F", "--file", "-C", "-c", "--author", "--date", "-t"))
                every = any(re.fullmatch(r"-[a-zA-Z]*a[a-zA-Z]*|--all", x) for x in rest)
                yield cwd, "HEAD", None, tuple([":/"] if every else adds + paths)
            elif not {"--abort", "--continue", "--quit"} & set(rest):
                refs = operands(rest, ("-m", "-F", "--file", "-s", "--strategy", "-X"))
                yield cwd, "HEAD", refs[0] if refs else "", ()


def ok(cwd: str, rev: str) -> bool:
    try:
        git("rev-parse", "--verify", "-q", f"{rev}^{{commit}}", cwd=cwd)
        return True
    except RuntimeError:
        return False


def judge(cwd: str, base: str, head: str | None, adds: tuple[str, ...]) -> tuple[str, str] | None:
    """(決定, 理由)。口を出さないときは None。"""
    if head == "":
        line = line_at("HEAD", cwd)
        return line and ("ask", "線に当てる変更の中身を、ここからは見られません。何が変わるかを確かめてから進めてください。")
    files = blobs(cwd, base, head, adds)
    line = line_at(base, cwd)
    if not files or not line and HOME not in files:
        return None
    if not line:
        return "ask", "変更を預ける線を、初めて置きます。この線でよいですか。"
    to, why = route(line, list(files))
    events = [e for e in touched(line, list(files)) if e["tier"] in "AB"]
    what = "\n".join(f"- {w}" for w in why)
    if events and not has_passed(cwd, key := key_of(files)):
        both = "\n".join(f"- {e['what']}" for e in events)
        return "deny", (f"この変更では、次のことが起きうるのに、書いた者でない読み手がまだ見ていません。\n{both}\n"
                        "この変更を書いていない agent に、差分と上の一覧を渡し、この変更のせいで、ここで実際に来る入力や使い方で起きるかを読ませてください。"
                        "前から起きること、来ない入力、もっと良い書き方は、直さずに note に書きます。起きると言われたら 1 回だけ直し、もう 1 回だけ読ませます。それでも起きるなら、取り込まずに、残った物を利用者に伝えて止まります。\n"
                        f"通ったら、次を動かしてから、もう一度取り込みます。\npython3 {shlex.quote(str(Path(__file__).resolve()))} passed {key} --by <読んだ agent> --note <何を見て、なぜ起きないと言えるか>\n"
                        "読ませずに passed を動かしたり、変更を分けたり、別の道で取り込んだりしないでください。読ませられなければ、止まって利用者に伝えます。")
    if to == "ask":
        return "ask", f"取り込む前に、あなたに聞く変更です。\n{what}\n何ができるようになり、何ができなくなり、どう戻すかを聞いてから決めてください。"
    return None


def hook_land() -> int:
    event = json.load(sys.stdin)
    command, cwd = (event.get("tool_input") or {}).get("command") or "", event.get("cwd") or os.getcwd()
    found = []
    try:
        for where in landings(command, cwd):
            if said := judge(*where):
                found.append(said)
    except ValueError as e:  # 線があるのに読めない。黙って通さない
        found.append(("ask", str(e)))
    except (RuntimeError, OSError):  # git のリポジトリでないなど。口を出さない
        pass
    if found:
        decision = "deny" if any(d == "deny" for d, _ in found) else "ask"
        reason = "\n\n".join(r for d, r in found if d == decision)
        print(json.dumps({"hookSpecificOutput": {"hookEventName": "PreToolUse", "permissionDecision": decision, "permissionDecisionReason": reason}}, ensure_ascii=False))
    return 0


def hook_start() -> int:
    try:
        event = json.load(sys.stdin)
        if line := line_at("HEAD", event.get("cwd")):
            print(brief(line))
    except (ValueError, RuntimeError, OSError) as e:
        print(f"{HOME} を読めません。変更を取り込む前に、利用者に伝えてください: {e}")
    return 0


def passed(key: str, by: str, note: str) -> None:
    path = ledger(".")
    path.parent.mkdir(parents=True, exist_ok=True)
    with path.open("a", encoding="utf-8") as f:
        f.write(json.dumps({"key": key, "by": by, "note": note, "at": datetime.now(timezone.utc).isoformat(timespec="seconds")}, ensure_ascii=False) + "\n")
    print(f"残しました: {path}")


def main() -> int:
    p = argparse.ArgumentParser(description=__doc__, formatter_class=argparse.RawDescriptionHelpFormatter)
    sub = p.add_subparsers(dest="command", required=True)
    for name, args in (("check", ["range"]), ("brief", []), ("board", ["range", "out"]), ("record", ["range"])):
        s = sub.add_parser(name)
        for a in args:
            s.add_argument(a)
        s.add_argument("--line", type=Path)
    s = sub.add_parser("passed")
    s.add_argument("key")
    s.add_argument("--by", required=True)
    s.add_argument("--note", required=True)
    sub.add_parser("hook-start")
    sub.add_parser("hook-land")
    a = p.parse_args()
    if a.command == "hook-start":
        return hook_start()
    if a.command == "hook-land":
        return hook_land()
    try:
        if a.command == "passed":
            passed(a.key, a.by, a.note)
            return 0
        path = a.line or Path(HOME)
        line = parse(path.read_text(encoding="utf-8")) if a.line or path.exists() else None
        if a.command == "check":
            return check(line, a.range)
        if not line:
            raise ValueError(f"線がありません: {HOME}")
        if a.command == "brief":
            print(brief(line))
        elif a.command == "record":
            record(line, a.range)
        else:
            board(line, a.range, Path(a.out))
        return 0
    except (OSError, ValueError, RuntimeError) as e:
        print(e, file=sys.stderr)
        return 2


if __name__ == "__main__":
    sys.exit(main())
