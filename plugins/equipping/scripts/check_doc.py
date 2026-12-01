#!/usr/bin/env python3
"""Check a document deterministically. One run always does rendering (HTML and full-page PNG), structural checks,
the evaluation function J, and the mechanical wording check (jplint.sh); the script sets the verdict and prints JSON.
Exit code 0 on pass, 2 on fail.

Usage: python3 check_doc.py <doc.md> --ledger ledger.json [--out-dir DIR] [--width 900]
jplint.sh must sit in the same folder as this script. Document type comes from env DOC_TYPE (default formal).
Supports: GFM tables, task lists, code, mermaid, > [!NOTE]-style callouts, Linear +++ collapsibles, <details>.

Ledger (ledger.json) format:
{
  "purpose": "reader × task × decision",
  "questions": [{"id": "q1", "q": "question", "answer": "answer", "needs": ["f1", "f2"]}],
  "facts": [{"id": "f1", "quote": "part of the text displayed in the document", "supported": true, "dup_of": null}],
  "mechanisms": [{"id": "m1", "quote": "part of the text displayed in the document", "kind": "record|role|process", "source": "where the source establishes it; null if it does not"}],
  "lint_waivers": {"textlint": {"count": 1, "reason": "why it is waived"}},
  "open_items": [{"text": "状態：下書き", "close_when": "closing condition (who does what, when)"}]
}
- facts: atomic facts of the document. quote is a part of the rendered text (no Markdown syntax) that identifies the fact
  uniquely. It cannot span table cells. If the string appears twice, include more words to make it unique.
- supported: whether the source supports it. dup_of: the id of an earlier identical fact, if any.
- mechanisms: every record, role, or process in the document, including those inside open items, proposals, or TODOs.
  Any entry with source null makes N≠0 and fails.
- needs: ids of the facts needed to answer the question. For a fact missing from the document, write "missing:<description>"
  instead of adding it to facts.

- lint_waivers: wording findings kept unfixed, with a count and reason per tool (textlint, yomiyasu, natural_japanese).
  More findings than the count fails. Omitted means 0.
- open_items: items kept with a closing condition. text is part of the line holding the item. No waiver if close_when is empty.

J is lexicographic: gates F=1, C=1, N=0 → P_rel → U → L → ρ, V.
verdict is pass when: a ledger exists, J's gates hold, J's flags are empty, there are no table, Mermaid, or overflow problems,
rendering succeeded, there are no open items or scattered metadata, and all three jplint checks ran with findings within waivers.
"""
import argparse
import hashlib
import html
import json
import os
import re
import shutil
import statistics
import subprocess
from pathlib import Path


CACHE = Path(os.environ.get("RENDER_PREVIEW_CACHE", Path.home() / ".cache" / "render-preview"))
ALERT_TYPES = {"NOTE": "#0969da", "TIP": "#1a7f37", "IMPORTANT": "#8250df", "WARNING": "#9a6700", "CAUTION": "#cf222e"}
L_LIMIT = 4


def mermaid_js():
    target = CACHE / "node_modules" / "mermaid" / "dist" / "mermaid.min.js"
    if target.exists():
        return str(target)
    if shutil.which("npm") is None:
        return None
    CACHE.mkdir(parents=True, exist_ok=True)
    subprocess.run(["npm", "install", "--silent", "--prefix", str(CACHE), "mermaid@11"],
                   capture_output=True, timeout=300)
    return str(target) if target.exists() else None


def preprocess(md):
    out, stack = [], 0
    for line in md.splitlines():
        m = re.match(r"^\+\+\+\s*(.*)$", line)
        if m and m.group(1).strip():
            out.append(f"<details><summary>{html.escape(m.group(1).strip())}</summary>\n")
            stack += 1
        elif m and stack:
            out.append("\n</details>")
            stack -= 1
        else:
            out.append(line)
    return "\n".join(out)


def check_tables(md):
    problems, block = [], []
    for i, line in enumerate(md.splitlines() + [""], 1):
        if line.strip().startswith("|"):
            block.append((i, line))
            continue
        if len(block) >= 2:
            def cols(s):
                return len(re.split(r"(?<!\\)\|", s.strip().strip("|")))
            head = cols(block[0][1])
            for ln, row in block[1:]:
                if cols(row) != head:
                    problems.append(f"line {ln}: table has {cols(row)} columns but its header has {head}")
        block = []
    return problems


def to_html(md, title, mermaid_path):
    from markdown_it import MarkdownIt
    mdit = MarkdownIt("commonmark", {"html": True}).enable(["table", "strikethrough"])
    default_fence = mdit.renderer.rules.get("fence")

    def fence(tokens, idx, options, env):
        tok = tokens[idx]
        if tok.info.strip() == "mermaid":
            return f'<pre class="mermaid">{html.escape(tok.content)}</pre>\n'
        return default_fence(tokens, idx, options, env)

    mdit.renderer.rules["fence"] = fence
    body = mdit.render(preprocess(md))
    body = body.replace("<li>[ ] ", '<li class="task">☐ ').replace("<li>[x] ", '<li class="task">☑ ')

    def alert(m):
        kind = m.group(1).upper()
        color = ALERT_TYPES.get(kind, "#57606a")
        return (f'<blockquote class="alert" style="border-left-color:{color}">'
                f'<p class="alert-title" style="color:{color}">{kind.title()}</p><p>')
    body = re.sub(r"<blockquote>\s*<p>\[!(NOTE|TIP|IMPORTANT|WARNING|CAUTION)\]\s*", alert, body, flags=re.I)

    script = ""
    if mermaid_path:
        script = (f'<script src="file://{mermaid_path}"></script>'
                  '<script>window.__mermaidErrors=[];mermaid.initialize({startOnLoad:false,securityLevel:"loose"});'
                  'mermaid.parseError=(e)=>window.__mermaidErrors.push(String(e));'
                  'window.__done=mermaid.run({querySelector:".mermaid",suppressErrors:true})'
                  '.catch(e=>window.__mermaidErrors.push(String(e)));</script>')
    css = """
    body{font-family:-apple-system,"Hiragino Sans","Noto Sans CJK JP",sans-serif;max-width:860px;margin:24px auto;
         padding:0 20px;line-height:1.7;color:#1f2328;font-size:15px}
    h1,h2{border-bottom:1px solid #d0d7de;padding-bottom:.3em} table{border-collapse:collapse;margin:12px 0}
    th,td{border:1px solid #d0d7de;padding:6px 12px;vertical-align:top} th{background:#f6f8fa}
    blockquote{margin:12px 0;padding:4px 16px;border-left:4px solid #d0d7de;color:#57606a}
    blockquote.alert{color:#1f2328} .alert-title{font-weight:600;margin:4px 0}
    pre{background:#f6f8fa;padding:12px;overflow:auto} code{background:#f6f8fa;padding:1px 4px}
    details{border:1px solid #d0d7de;padding:6px 12px;margin:12px 0} li.task{list-style:none}
    """
    return (f"<!DOCTYPE html><html><head><meta charset='utf-8'><title>{html.escape(title)}</title>"
            f"<style>{css}</style></head><body>{body}{script}</body></html>")


# Find each fact's quote on the rendered page; return the innermost element (sentence, cell, list item, label) and its y
LOCATE_JS = """
(quotes) => {
  const norm = s => (s || '').replace(/\\s+/g, ' ').trim();
  const all = [...document.body.querySelectorAll('*')].filter(e => !['SCRIPT','STYLE'].includes(e.tagName));
  const unitSel = 'p,li,td,th,h1,h2,h3,h4,h5,h6,summary,pre,code,figcaption,text,foreignObject,span.nodeLabel,span.edgeLabel';
  return quotes.map(q => {
    const nq = norm(q);
    if (!nq) return null;
    const hits = all.filter(e => norm(e.textContent).includes(nq));
    const inner = hits.filter(e => ![...e.children].some(c => norm(c.textContent).includes(nq)));
    const el = inner[0] || hits[hits.length - 1];
    if (!el) return null;
    const unit = el.closest(unitSel) || el;
    if (!unit.dataset.unit) unit.dataset.unit = 'u' + Math.random().toString(36).slice(2, 8);
    // A prose paragraph counts by sentence; cells, list items, and labels count as one unit
    let uid = unit.dataset.unit;
    if (unit.tagName === 'P') {
      const text = norm(unit.textContent);
      const pos = Math.max(text.indexOf(nq), 0);
      uid += ':' + (text.slice(0, pos).match(/[。．！？]|[.!?](?=\\s)/g) || []).length;
    }
    const r = el.getBoundingClientRect();
    const body = norm(document.body.innerText);
    const occ = body.split(nq).length - 1;
    return {top: r.top + window.scrollY, unit: uid, tag: unit.tagName.toLowerCase(), occurrences: occ};
  });
}
"""


def render(html_path, png_path, width, quotes):
    from playwright.sync_api import sync_playwright
    rep = {"mermaid_errors": [], "overflowing_elements": [], "mermaid_rendered": 0}
    with sync_playwright() as p:
        launch = {"headless": True}
        if shutil.which("google-chrome"):
            launch["channel"] = "chrome"
        browser = p.chromium.launch(**launch)
        page = browser.new_page(viewport={"width": width, "height": 800})
        page.goto(f"file://{html_path}")
        page.wait_for_timeout(300)
        if page.evaluate("typeof window.__done !== 'undefined'"):
            page.evaluate("window.__done")
            page.wait_for_timeout(300)
            errs = [e for e in page.evaluate("window.__mermaidErrors") if e and e != "[object Object]"]
            rep["mermaid_errors"] = list(dict.fromkeys(errs))
            rep["mermaid_rendered"] = page.evaluate("document.querySelectorAll('.mermaid svg').length")
            rep["mermaid_failed_diagrams"] = page.evaluate(
                "[...document.querySelectorAll('.mermaid')].map((e,i)=>[i+1,!e.querySelector('svg')||/Syntax error/i.test(e.textContent)])"
                ".filter(x=>x[1]).map(x=>x[0])")
        page.evaluate("document.querySelectorAll('details').forEach(d=>d.open=true)")
        rep["overflowing_elements"] = page.evaluate(
            "[...document.querySelectorAll('table,pre,svg,img')].filter(e=>e.getBoundingClientRect().right>document.body.getBoundingClientRect().right+24)"
            ".map(e=>e.tagName.toLowerCase()+': '+(e.textContent||'').trim().slice(0,40))")
        rep["page_height_px"] = page.evaluate("document.documentElement.scrollHeight")
        rep["visible_chars"] = page.evaluate("document.body.innerText.replace(/\\s+/g,'').length")
        rep["_located"] = page.evaluate(LOCATE_JS, quotes) if quotes else []
        page.screenshot(path=str(png_path), full_page=True)
        browser.close()
    return rep


def score_j(ledger, rep, viewport_h=800):
    facts = ledger.get("facts", [])
    questions = ledger.get("questions", [])
    loc = rep.pop("_located", [])
    present = {}
    not_found = []
    for f, l in zip(facts, loc):
        if l is None:
            not_found.append(f["id"])
        else:
            present[f["id"]] = {**f, **l}
    n = len(present)
    needed = {x for q in questions for x in q.get("needs", [])}
    R_present = [i for i in present if i in needed]

    F = sum(1 for f in present.values() if f.get("supported")) / n if n else 0.0
    answered = [q["id"] for q in questions if all(x in present for x in q.get("needs", []))]
    C = len(answered) / len(questions) if questions else 0.0
    unused = [i for i in present if i not in needed]
    P_rel = (n - len(unused)) / n if n else 0.0
    dups = [i for i, f in present.items() if f.get("dup_of")]
    U = len(dups) / n if n else 0.0

    per_unit = {}
    for i, f in present.items():
        per_unit.setdefault(f["unit"], []).append(i)
    counts = [len(v) for v in per_unit.values()] or [0]
    L_max = max(counts)
    L_median = statistics.median(counts)
    over = [v for v in per_unit.values() if len(v) > L_LIMIT]

    screens = max(rep.get("page_height_px", viewport_h) / viewport_h, 1.0)
    kchars = max(rep.get("visible_chars", 1) / 1000, 0.001)
    rho_screen = len(R_present) / screens
    rho_kchar = len(R_present) / kchars
    R_first = [i for i in R_present if present[i]["top"] < viewport_h]
    V = len(R_first) / len(needed) if needed else 0.0

    mechs = ledger.get("mechanisms", [])
    unsourced = [m["id"] for m in mechs if not m.get("source")]
    gates = {"F=1": F == 1.0, "C=1": C == 1.0, "N=0": not unsourced}
    flags = []
    if not_found:
        flags.append(f"facts whose quote is not in the document: {not_found}")
    ambiguous = [i for i, f in present.items() if f.get("occurrences", 1) > 1]
    if ambiguous:
        flags.append(f"facts whose quote is not unique (position uncertain; add a row label or more words): {ambiguous}")
    if unused:
        flags.append(f"facts no question uses (off-purpose candidates): {unused}")
    if dups:
        flags.append(f"duplicated facts: {dups}")
    if over:
        flags.append(f"more than {L_LIMIT} facts in one sentence or cell: {over}")
    missing = sorted({x for q in questions for x in q.get("needs", []) if x not in present})
    if missing:
        flags.append(f"needed facts missing from the document: {missing}")
    if unsourced:
        flags.append(f"records, roles, or processes not in the source (including open items, proposals, TODOs): {unsourced}")
    return {
        "verdict": "pass" if all(gates.values()) else "fail",
        "gates": gates,
        "F": round(F, 3), "C": round(C, 3), "P_rel": round(P_rel, 3), "U": round(U, 3),
        "L": {"max": L_max, "median": L_median, "spike_ratio": round(L_max / L_median, 2) if L_median else None},
        "rho": {"needed_facts_per_screen": round(rho_screen, 2), "needed_facts_per_1k_chars": round(rho_kchar, 2)},
        "V": round(V, 3),
        "counts": {"facts_in_doc": n, "needed_facts": len(needed), "questions": len(questions),
                   "screens": round(screens, 2), "visible_chars": rep.get("visible_chars")},
        "flags": flags,
    }


def textlint_count(out):
    """Findings in the textlint section, 0 when it ran clean, None when it failed to run."""
    sec = out.split("=== textlint ===", 1)[-1].split("=== yomiyasu", 1)[0]
    m = re.search(r"(\d+) problems?", sec)
    if m:
        return int(m.group(1))
    m = re.search(r"textlint_exit=(\d+)", sec)
    return 0 if m and m.group(1) == "0" else None


def run_jplint(doc, waivers):
    script = Path(__file__).resolve().parent / "jplint.sh"
    res = {"ran": False, "counts": {}, "problems": []}
    if not script.exists():
        res["problems"].append(f"jplint.sh not found: {script}")
        return res
    env = dict(os.environ)
    env.setdefault("DOC_TYPE", "formal")
    proc = subprocess.run(["bash", str(script), "check", str(doc)], capture_output=True, text=True,
                          timeout=900, env=env)
    out = proc.stdout + "\n" + proc.stderr
    res["output_tail"] = out[-4000:]
    for name, marker in {"textlint": "=== textlint ===", "yomiyasu": "=== yomiyasu_lint",
                         "natural_japanese": "=== natural-japanese lint ==="}.items():
        if marker not in out:
            res["problems"].append(f"jplint {name} did not run")
    n = textlint_count(out)
    if n is None:
        res["problems"].append("jplint textlint did not run (no problem count and a non-zero exit)")
    else:
        res["counts"]["textlint"] = n
    m = re.search(r"見直し候補: (\d+)件", out)
    if m:
        res["counts"]["yomiyasu"] = int(m.group(1))
    else:
        res["problems"].append("cannot read yomiyasu result")
    if "skipped: uv not found" in out:
        res["counts"]["natural_japanese"] = "skipped: uv not found"
    else:
        m = re.search(r"検出件数: (\d+)", out)
        if m:
            res["counts"]["natural_japanese"] = int(m.group(1))
        else:
            res["problems"].append("cannot read natural-japanese result")
    for tool, n in res["counts"].items():
        if isinstance(n, int):
            allowed = int((waivers.get(tool) or {}).get("count", 0))
            if n > allowed:
                res["problems"].append(f"jplint {tool}: {n} findings ({allowed} waived)")
    res["ran"] = not any("did not run" in p for p in res["problems"])
    return res


OPEN_PAT = re.compile(r"未決|未定|TBD|TODO|要確認|下書き|（仮）|\(仮\)|[：:]\s*-(?=\s|／|（|\(|$)")
META_PAT = re.compile(r"^(状態|決めた人|承認者?|確定日?|見直し日?|作成者|更新日|対象|status|review(_date)?|owner|approver|updated(_at)?)\s*[：:]", re.I)


def check_closure(md, ledger):
    """Find open items (未決, TBD, drafts, blank values, ...). Allowed when the ledger's open_items gives a closing condition."""
    declared = [o.get("text", "") for o in (ledger or {}).get("open_items", []) if o.get("text") and o.get("close_when")]
    problems, in_code = [], False
    for i, line in enumerate(md.splitlines(), 1):
        if line.strip().startswith("```"):
            in_code = not in_code
            continue
        if in_code or line.lstrip().startswith("<!--"):
            continue
        text = re.sub(r"\[[^\]]*\]\([^)]*\)", "", line)  # ignore link titles
        for m in OPEN_PAT.finditer(text):
            if not any(d in line for d in declared):
                problems.append(f"line {i}: open item '{m.group(0).strip()}'. Decide it, move it to an issue, or give a closing condition in open_items")
    return problems


def check_metadata(md):
    """Check that document metadata (status, approval, review date, ...) is not outside the first line."""
    lines = md.splitlines()
    first = next((i for i, l in enumerate(lines) if l.strip()), 0)
    problems, in_code = [], False
    for i, line in enumerate(lines):
        if line.strip().startswith("```"):
            in_code = not in_code
            continue
        if in_code:
            continue
        segs = [re.sub(r"^\s*(?:[-*+]|\d+[.)])\s+", "", s).strip(" |*") for s in re.split(r"[／|]", line)]
        if i != first and any(META_PAT.match(s) for s in segs):
            problems.append(f"line {i + 1}: document metadata outside the first line; move it to the first line")
    return problems


def main():
    ap = argparse.ArgumentParser()
    ap.add_argument("input")
    ap.add_argument("--ledger", default=None)
    ap.add_argument("--out-dir", default=None)
    ap.add_argument("--width", type=int, default=900)
    a = ap.parse_args()
    src = Path(a.input).resolve()
    out = Path(a.out_dir or src.parent / "preview").resolve()
    out.mkdir(parents=True, exist_ok=True)
    md = src.read_text(encoding="utf-8")
    ledger = json.loads(Path(a.ledger).read_text(encoding="utf-8")) if a.ledger else None
    quotes = [f.get("quote", "") for f in ledger.get("facts", [])] if ledger else []
    has_mermaid = "`" * 3 + "mermaid" in md
    mjs = mermaid_js() if has_mermaid else None
    html_path, png_path = out / f"{src.stem}.html", out / f"{src.stem}.png"
    html_path.write_text(to_html(md, src.stem, mjs), encoding="utf-8")
    report = {"html": str(html_path), "png": str(png_path), "table_problems": check_tables(md),
              "sha256": hashlib.sha256(src.read_bytes()).hexdigest()}
    if has_mermaid and not mjs:
        report["warning"] = "could not fetch mermaid.min.js; diagrams were not rendered"
    try:
        report.update(render(html_path, png_path, a.width, quotes))
        if ledger:
            report["J"] = score_j(ledger, report)
    except Exception as e:
        report["screenshot_error"] = f"{type(e).__name__}: {e}"
    report.pop("_located", None)
    report["jplint"] = run_jplint(src, (ledger or {}).get("lint_waivers", {}))
    report["closure_problems"] = check_closure(md, ledger)
    report["metadata_problems"] = check_metadata(md)

    reasons = []
    if not ledger:
        reasons.append("no ledger (--ledger is required)")
    j = report.get("J") or {}
    if ledger and j.get("verdict") != "pass":
        reasons.append(f"J gates not met: {j.get('gates')}")
    reasons += [f"J flag: {f}" for f in j.get("flags", [])]
    for key in ("table_problems", "mermaid_errors", "overflowing_elements"):
        reasons += [f"{key}: {p}" for p in report.get(key) or []]
    for key in ("screenshot_error", "warning"):
        if report.get(key):
            reasons.append(f"{key}: {report[key]}")
    reasons += report["jplint"]["problems"]
    reasons += report["closure_problems"] + report["metadata_problems"]
    report["verdict"] = "pass" if not reasons else "fail"
    report["fail_reasons"] = reasons
    print(json.dumps(report, ensure_ascii=False, indent=2))
    raise SystemExit(0 if not reasons else 2)


if __name__ == "__main__":
    main()
