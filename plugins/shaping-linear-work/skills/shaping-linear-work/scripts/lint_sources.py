"""S1-S3: every external URL needs a location and a read range.

A workspace adds its own values in .shaping-linear-work.json (searched from the
current directory upward, then the home directory) or in the file named by
SHAPING_LINEAR_CONFIG. Both lists add to the defaults:
{"internal_hosts": ["wiki.example.com"], "standards": ["ISO 9001"]}
"""
import json
import os
import re
from pathlib import Path
from urllib.parse import urlsplit

READ = ["原典", "抜粋", "二次資料", "未読"]
DEFAULTS = {
    "standards": ["TOGAF", "ISO 30401", "DORA"],  # naming one requires a source
    "internal_hosts": ["linear.app", "slack.com"],  # the team's own tools: no location or read range needed
}
URL = re.compile(r"https?://[^\s<>)\]]+")
cells = lambda l: [c.strip() for c in l.strip().strip("|").split("|")]

def settings():
    path = os.environ.get("SHAPING_LINEAR_CONFIG")
    if not path:
        here = Path.cwd()
        found = (d / ".shaping-linear-work.json" for d in [here, *here.parents, Path.home()])
        path = next((p for p in found if p.is_file()), None)
    extra = json.loads(Path(path).read_text(encoding="utf-8")) if path else {}
    return {k: v + [x for x in extra.get(k, []) if x not in v] for k, v in DEFAULTS.items()}

def internal(url, hosts):
    host = urlsplit(url).hostname or ""
    return any(host == h or host.endswith("." + h) for h in hosts)

def sources(name, text, out, whole=True):
    head, seen, conf = None, False, settings()
    for i, line in enumerate(text.splitlines(), 1):
        row = line.lstrip().startswith("|")
        if row:
            c = cells(line)
            if head is None: head = c; continue
            if all(re.fullmatch(r":?-+:?", x) for x in c if x): continue
        else: head = None
        urls = [u for u in URL.findall(line) if not internal(u, conf["internal_hosts"])]
        if not urls: continue
        seen = True
        if row and head and "場所" in head and "読んだ範囲" in head:
            c = cells(line) + [""] * len(head)
            loc, read = c[head.index("場所")], c[head.index("読んだ範囲")]
        else:
            m1 = re.search(r"場所[：:]\s*([^。|]+)", line); m2 = re.search(r"読んだ範囲[：:]\s*([^。|\s]+)", line)
            loc, read = (m1.group(1).strip() if m1 else ""), (m2.group(1).strip() if m2 else "")
        if not loc: out.append((name, "S1", i, "no 場所 on a line with an external URL: " + urls[0][:60]))
        if not read: out.append((name, "S1", i, "no 読んだ範囲 on a line with an external URL: " + urls[0][:60]))
        elif not any(read.startswith(v) for v in READ): out.append((name, "S2", i, "読んだ範囲 is not one of %s: %s" % ("/".join(READ), read[:30])))
    named = [s for s in conf["standards"] if s in text]
    if whole and named and not seen: out.append((name, "S3", 0, "names a standard (%s) but has no external URL" % ", ".join(named)))
