#!/usr/bin/env python3
"""記録を、records.md の書式で store に書く。人の判断は、渡された値だけを書く。

今あるのは `revise`（下書きに、新しい版を足す）だけ。
"""

import argparse
import importlib.util
import re
import sys
from datetime import datetime, timezone
from pathlib import Path

HERE = Path(__file__).resolve().parent
PULL_REF = re.compile(r"([^/#@\s]+)/([^/#@\s]+)#([1-9][0-9]*)")
URL = re.compile(r"https?://[A-Za-z0-9\-._~:/?#@!$&'*+,;=%]+")
TRAILING = ".,;:!?'"
READINGS = ("full", "summary", "unverified")


class InputError(Exception):
    pass


def load_module(file_name):
    spec = importlib.util.spec_from_file_location(file_name.replace("-", "_").removesuffix(".py"), HERE / file_name)
    module = importlib.util.module_from_spec(spec)
    spec.loader.exec_module(module)
    return module


def parse_pull(text):
    match = PULL_REF.fullmatch(text)
    if match is None:
        raise InputError("--pull は owner/repo#番号 の形で渡してください")
    return match.group(1), match.group(2), match.group(3)


def find_draft(store, pull, finding_id, draft_id):
    owner, repo, number = parse_pull(pull)
    finding_dir = store / "pulls" / owner / repo / number / "findings" / finding_id
    if not finding_dir.is_dir():
        raise InputError(f"気づきが見つかりません: {finding_dir}")
    drafts_dir = finding_dir / "drafts"
    drafts = sorted(d for d in drafts_dir.iterdir() if (d / "draft.md").is_file()) if drafts_dir.is_dir() else []
    if draft_id is not None:
        chosen = [d for d in drafts if d.name == draft_id]
        if not chosen:
            raise InputError(f"下書き {draft_id} が見つかりません")
        return chosen[0]
    if len(drafts) != 1:
        names = ", ".join(d.name for d in drafts) or "なし"
        raise InputError(f"下書きを 1 つに決められません（{len(drafts)} 件: {names}）。--draft で指定してください")
    return drafts[0]


def next_rev(draft_dir, rev_file):
    numbers = []
    for path in draft_dir.iterdir():
        match = rev_file.fullmatch(path.name)
        if match:
            numbers.append(int(match.group(1)))
    return max(numbers, default=0) + 1


def build_references(body, externals, permalink):
    references = []
    undeclared = []
    seen = set()
    for raw in URL.findall(body):
        url = raw.rstrip(TRAILING)
        if url in seen:
            continue
        seen.add(url)
        if permalink.fullmatch(url):
            references.append({"kind": "repo", "url": url})
        elif url in externals:
            references.append({"kind": "external", "url": url, "reading": externals[url]})
        else:
            undeclared.append(url)
    if undeclared:
        lines = "\n".join(f"  {url}" for url in undeclared)
        raise InputError(
            "固定リンク（blob/<40 桁の SHA>/…）ではない URL があります。"
            "外部の参照なら --external URL=full|summary|unverified で、読んだ範囲を渡してください:\n" + lines
        )
    return references


def parse_externals(items):
    externals = {}
    for item in items:
        url, separator, reading = item.rpartition("=")
        if not separator or not URL.fullmatch(url) or reading not in READINGS:
            raise InputError(f"--external は URL=full|summary|unverified の形で渡してください: {item}")
        externals[url] = reading
    return externals


def validate_new(store, path):
    """書いた 1 件について、検査のエラーを返す（ほかのファイルのエラーは、含めない）。"""
    validator = load_module("validate-records.py").Validator()
    validator.run(store)
    shown = path.relative_to(store / "pulls").as_posix()
    return [e for e in validator.errors if e["path"] == shown]


def write_new(path, text):
    with open(path, "x", encoding="utf-8", newline="\n") as handle:
        handle.write(text)


def revise(args):
    store = args.store
    if not (store / "pulls").is_dir():
        raise InputError(f"{store / 'pulls'} がありません")
    try:
        body = args.body_file.read_text(encoding="utf-8").strip("\r\n")
    except (OSError, UnicodeDecodeError) as error:
        raise InputError(f"{args.body_file} を読めません: {error}") from error
    if not body.strip():
        raise InputError("本文が空です")
    if args.reason_quote is not None and not args.reason_quote.strip():
        raise InputError("--reason-quote が空です。直した理由の、人の言葉の原文を渡すか、省いてください")

    importer = load_module("import-findings.py")
    validator = load_module("validate-records.py")
    draft_dir = find_draft(store, args.pull, args.finding, args.draft)
    rev = next_rev(draft_dir, validator.REV_FILE)
    moment = datetime.now(timezone.utc)
    meta = {
        "type": "revision",
        "schema": 1,
        "draft_id": draft_dir.name,
        "rev": rev,
        "references": build_references(body, parse_externals(args.external), validator.PERMALINK),
        "changed_by": args.changed_by,
        "changed_at": moment.strftime("%Y-%m-%dT%H:%M:%SZ"),
        "reason_quote": args.reason_quote,
        "approved_by": None,
        "approved_at": None,
    }
    path = draft_dir / f"rev-{rev:03d}.md"
    try:
        write_new(path, importer.render_record(meta, body))
    except FileExistsError as error:
        raise InputError(f"{path} がすでにあります（同時に書いた可能性があります）。もう一度実行してください") from error
    errors = validate_new(store, path)
    if errors:
        path.unlink()
        for error in errors:
            print(f"{error['path']}: [{error['rule']}] {error['message']}", file=sys.stderr)
        print("検査に通らなかったため、書いたファイルを消しました", file=sys.stderr)
        return 1
    print(f"書きました: {path.relative_to(store)}（版 {rev}、参照 {len(meta['references'])} 件）")
    return 0


def main(argv=None):
    parser = argparse.ArgumentParser(description="記録を、records.md の書式で store に書きます。")
    sub = parser.add_subparsers(dest="command", required=True)
    p = sub.add_parser("revise", help="下書きに、新しい版を足す")
    p.add_argument("--store", required=True, type=Path, help="記録の置き場所の根")
    p.add_argument("--pull", required=True, help="PR の id（owner/repo#番号）")
    p.add_argument("--finding", required=True, help="気づきの id")
    p.add_argument("--draft", default=None, help="下書きの id（気づきに下書きが 1 つだけなら、省ける）")
    p.add_argument("--body-file", required=True, type=Path, help="下書きの本文のファイル")
    p.add_argument("--reason-quote", default=None, help="直した理由。人の言葉の原文（人の指摘でなければ、省く）")
    p.add_argument("--changed-by", default="unknown", help="GitHub のログイン名、または agent:<名前>")
    p.add_argument("--external", action="append", default=[], metavar="URL=READING", help="固定リンク以外の参照と、読んだ範囲（full、summary、unverified）")
    args = parser.parse_args(argv)
    try:
        return {"revise": revise}[args.command](args)
    except InputError as error:
        print(f"エラー: {error}", file=sys.stderr)
        return 2


if __name__ == "__main__":
    sys.exit(main())
