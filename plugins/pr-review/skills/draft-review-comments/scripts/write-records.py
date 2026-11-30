#!/usr/bin/env python3
"""記録を、records.md の書式で store に書く。人の判断は、渡された値だけを書く。

- `assess`  assessment を書く
- `draft`   下書きと、その rev-001 を書く
- `revise`  下書きに、新しい版を足す
- `approve` 版の承認（approved_by と approved_at）を、同時に、1 回だけ書く
"""

import argparse
import importlib.util
import os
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


def locate_finding(store, pull, finding_id):
    if not (store / "pulls").is_dir():
        raise InputError(f"{store / 'pulls'} がありません")
    owner, repo, number = parse_pull(pull)
    finding_dir = store / "pulls" / owner / repo / number / "findings" / finding_id
    if not finding_dir.is_dir():
        raise InputError(f"気づきが見つかりません: {finding_dir}")
    return finding_dir


def find_draft(store, pull, finding_id, draft_id):
    finding_dir = locate_finding(store, pull, finding_id)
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


def child_names(directory, suffix=""):
    if not directory.is_dir():
        return set()
    return {(p.name[: -len(suffix)] if suffix and p.name.endswith(suffix) else p.name) for p in directory.iterdir()}


def timestamp(moment):
    return moment.strftime("%Y-%m-%dT%H:%M:%SZ")


def require_text(value, label):
    if value is None or not value.strip():
        raise InputError(f"{label} が空です")
    return value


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


def validate_new(store, paths):
    """書いたファイルについて、検査のエラーを返す（ほかのファイルのエラーは、含めない）。"""
    validator = load_module("validate-records.py").Validator()
    validator.run(store)
    shown = {path.relative_to(store / "pulls").as_posix() for path in paths}
    return [e for e in validator.errors if e["path"] in shown]


def write_new(path, text):
    with open(path, "x", encoding="utf-8", newline="\n") as handle:
        handle.write(text)


def write_all(store, writes):
    """新しいファイルを書き、検査する。通らなければ、書いたものを全部消して、1 を返す。"""
    created_dirs = []
    for path, _ in writes:
        for directory in reversed(path.relative_to(store).parents):
            target = store / directory
            if directory != Path(".") and not target.exists() and target not in created_dirs:
                created_dirs.append(target)
    written = []
    try:
        for path, text in writes:
            path.parent.mkdir(parents=True, exist_ok=True)
            write_new(path, text)
            written.append(path)
    except FileExistsError as error:
        cleanup(written, created_dirs)
        raise InputError(f"{error.filename} がすでにあります（同時に書いた可能性があります）。もう一度実行してください") from error
    errors = validate_new(store, written)
    if errors:
        cleanup(written, created_dirs)
        for error in errors:
            print(f"{error['path']}: [{error['rule']}] {error['message']}", file=sys.stderr)
        print("検査に通らなかったため、書いたファイルを消しました", file=sys.stderr)
        return 1
    return 0


def cleanup(written, created_dirs):
    for path in written:
        path.unlink(missing_ok=True)
    for directory in sorted(created_dirs, key=lambda d: len(d.parts), reverse=True):
        try:
            directory.rmdir()
        except OSError:
            pass


def read_body(path):
    try:
        body = path.read_text(encoding="utf-8").strip("\r\n")
    except (OSError, UnicodeDecodeError) as error:
        raise InputError(f"{path} を読めません: {error}") from error
    return require_text(body, "本文")


def revision_text(importer, validator, draft_id, rev, body_file, args, moment):
    body = read_body(body_file)
    if args.reason_quote is not None:
        require_text(args.reason_quote, "--reason-quote（直した理由の、人の言葉の原文を渡すか、省いてください）")
    meta = {
        "type": "revision",
        "schema": 1,
        "draft_id": draft_id,
        "rev": rev,
        "references": build_references(body, parse_externals(args.external), validator.PERMALINK),
        "changed_by": args.changed_by,
        "changed_at": timestamp(moment),
        "reason_quote": args.reason_quote,
        "approved_by": None,
        "approved_at": None,
    }
    return importer.render_record(meta, body), len(meta["references"])


def revise(args):
    importer = load_module("import-findings.py")
    validator = load_module("validate-records.py")
    draft_dir = find_draft(args.store, args.pull, args.finding, args.draft)
    rev = next_rev(draft_dir, validator.REV_FILE)
    text, count = revision_text(importer, validator, draft_dir.name, rev, args.body_file, args, datetime.now(timezone.utc))
    path = draft_dir / f"rev-{rev:03d}.md"
    code = write_all(args.store, [(path, text)])
    if code == 0:
        print(f"書きました: {path.relative_to(args.store)}（版 {rev}、参照 {count} 件）")
    return code


def assess(args):
    importer = load_module("import-findings.py")
    finding_dir = locate_finding(args.store, args.pull, args.finding)
    require_text(args.intent_quote, "--intent-quote（何を実現したいか。人の言葉の原文）")
    if args.premise_quote is not None:
        require_text(args.premise_quote, "--premise-quote（省くか、人の言葉の原文を渡してください）")
    moment = datetime.now(timezone.utc)
    assessments = finding_dir / "assessments"
    assessment_id = importer.new_finding_id(moment, child_names(assessments, ".md"))
    meta = {
        "type": "assessment",
        "schema": 1,
        "id": assessment_id,
        "finding_id": finding_dir.name,
        "profile_id": None,
        "action": args.action,
        "blocking": args.blocking,
        "importance": args.importance,
        "intent_quote": args.intent_quote,
        "premise_quote": args.premise_quote,
        "rationale_ref": args.rationale_ref,
        "assessed_by": args.assessed_by,
        "assessed_at": timestamp(moment),
    }
    code = write_all(args.store, [(assessments / f"{assessment_id}.md", importer.render_record(meta))])
    if code == 0:
        print(f"書きました: assessment {assessment_id}（action {args.action}、importance {args.importance}、blocking {str(args.blocking).lower()}）")
    return code


def draft(args):
    importer = load_module("import-findings.py")
    validator = load_module("validate-records.py")
    finding_dir = locate_finding(args.store, args.pull, args.finding)
    known = sorted(child_names(finding_dir / "assessments", ".md"))
    if args.assessment is not None:
        if args.assessment not in known:
            raise InputError(f"assessment {args.assessment} が見つかりません")
        assessment_id = args.assessment
    elif len(known) == 1:
        assessment_id = known[0]
    else:
        raise InputError(f"assessment を 1 つに決められません（{len(known)} 件: {', '.join(known) or 'なし'}）。--assessment で指定してください")
    moment = datetime.now(timezone.utc)
    drafts = finding_dir / "drafts"
    draft_id = importer.new_finding_id(moment, child_names(drafts))
    text, count = revision_text(importer, validator, draft_id, 1, args.body_file, args, moment)
    meta = {"type": "draft", "schema": 1, "id": draft_id, "assessment_id": assessment_id, "withdrawn_at": None}
    code = write_all(args.store, [(drafts / draft_id / "draft.md", importer.render_record(meta)), (drafts / draft_id / "rev-001.md", text)])
    if code == 0:
        print(f"書きました: 下書き {draft_id}（rev-001、参照 {count} 件、assessment {assessment_id}）")
    return code


def approve(args):
    validator = load_module("validate-records.py")
    draft_dir = find_draft(args.store, args.pull, args.finding, args.draft)
    require_text(args.approved_by, "--approved-by")
    latest = next_rev(draft_dir, validator.REV_FILE) - 1
    rev = latest if args.rev is None else args.rev
    path = draft_dir / f"rev-{rev:03d}.md"
    if rev < 1 or not path.is_file():
        raise InputError(f"版 {rev} が見つかりません（最新は {latest}）")
    with open(path, encoding="utf-8", newline="") as handle:
        original = handle.read()
    lines = original.split("\n")
    if lines[0] != "---" or "---" not in lines[1:]:
        raise InputError(f"{path} に front matter がありません")
    end = lines.index("---", 1)
    fields = {key: index for index, line in enumerate(lines[1:end], start=1) for key in ("approved_by", "approved_at") if line.startswith(f"{key}: ")}
    if set(fields) != {"approved_by", "approved_at"}:
        raise InputError(f"{path} に approved_by と approved_at の欄がありません")
    if lines[fields["approved_by"]] != "approved_by: null" or lines[fields["approved_at"]] != "approved_at: null":
        raise InputError(f"版 {rev} は、すでに承認されています（承認の欄は、1 回だけ書けます）")
    importer = load_module("import-findings.py")
    moment = datetime.now(timezone.utc)
    lines[fields["approved_by"]] = f"approved_by: {importer.json_value(args.approved_by)}"
    lines[fields["approved_at"]] = f"approved_at: {importer.json_value(timestamp(moment))}"
    replace_file(path, "\n".join(lines))
    errors = validate_new(args.store, [path])
    if errors:
        replace_file(path, original)
        for error in errors:
            print(f"{error['path']}: [{error['rule']}] {error['message']}", file=sys.stderr)
        print("検査に通らなかったため、元に戻しました", file=sys.stderr)
        return 1
    note = "" if rev == latest else f"（最新は版 {latest}。承認したのは、版 {rev} です）"
    print(f"承認を記録しました: {path.relative_to(args.store)}（approved_by {args.approved_by}）{note}")
    return 0


def replace_file(path, text):
    temporary = path.with_name(path.name + ".tmp")
    with open(temporary, "w", encoding="utf-8", newline="") as handle:
        handle.write(text)
    os.replace(temporary, path)


def main(argv=None):
    parser = argparse.ArgumentParser(description="記録を、records.md の書式で store に書きます。")
    sub = parser.add_subparsers(dest="command", required=True)

    def common(p, draft=False):
        p.add_argument("--store", required=True, type=Path, help="記録の置き場所の根")
        p.add_argument("--pull", required=True, help="PR の id（owner/repo#番号）")
        p.add_argument("--finding", required=True, help="気づきの id")
        if draft:
            p.add_argument("--draft", default=None, help="下書きの id（気づきに下書きが 1 つだけなら、省ける）")

    def revision_options(p):
        p.add_argument("--body-file", required=True, type=Path, help="下書きの本文のファイル")
        p.add_argument("--reason-quote", default=None, help="直した理由。人の言葉の原文（人の指摘でなければ、省く）")
        p.add_argument("--changed-by", default="unknown", help="GitHub のログイン名、または agent:<名前>")
        p.add_argument("--external", action="append", default=[], metavar="URL=READING", help="固定リンク以外の参照と、読んだ範囲（full、summary、unverified）")

    p = sub.add_parser("assess", help="assessment を書く（人が決めた値だけを渡す）")
    common(p)
    p.add_argument("--action", required=True, choices=("share", "ask", "analyze", "change"))
    p.add_argument("--importance", required=True, choices=("high", "mid", "low"))
    p.add_argument("--blocking", action="store_true", help="マージを止めるときだけ付ける")
    p.add_argument("--intent-quote", required=True, help="何を実現したいか。人の言葉の原文")
    p.add_argument("--premise-quote", default=None, help="そう考える前提。人の言葉の原文（なければ、省く）")
    p.add_argument("--rationale-ref", default=None, help="その言葉が出た場所（コメントの URL など）")
    p.add_argument("--assessed-by", default="unknown", help="判断した人（GitHub のログイン名など）")

    p = sub.add_parser("draft", help="下書きと、その rev-001 を書く")
    common(p)
    p.add_argument("--assessment", default=None, help="assessment の id（気づきに 1 つだけなら、省ける）")
    revision_options(p)

    p = sub.add_parser("revise", help="下書きに、新しい版を足す")
    common(p, draft=True)
    revision_options(p)

    p = sub.add_parser("approve", help="版の承認を書く。人が承認したときだけ実行する（1 回だけ書ける）")
    common(p, draft=True)
    p.add_argument("--rev", type=int, default=None, help="承認する版（省くと、最新）")
    p.add_argument("--approved-by", required=True, help="承認した人（GitHub のログイン名など）")

    args = parser.parse_args(argv)
    try:
        return {"assess": assess, "draft": draft, "revise": revise, "approve": approve}[args.command](args)
    except InputError as error:
        print(f"エラー: {error}", file=sys.stderr)
        return 2


if __name__ == "__main__":
    sys.exit(main())
