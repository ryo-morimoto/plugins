"""P1-P2: a project description must bound the work before it starts.

Intent: a project that does not say what problem it solves, how much time it is
worth, what it will not do, what could eat that time, and what done is, cannot
be bet on. Hypotheses without a pass line set in advance cannot be disproved.
"""
import re

HEADINGS = ["問題", "予算", "やらないこと", "落とし穴", "完了"]

def section(text, start):
    m = re.search(r"^## %s[^\n]*$(.*?)(?=^## |\Z)" % start, text, re.M | re.S)
    return m.group(1).strip() if m else ""

def table_heads(text):
    lines = text.splitlines()
    for head, rule in zip(lines, lines[1:]):
        if head.lstrip().startswith("|") and re.fullmatch(r"[\s|:-]*-[\s|:-]*", rule): yield head

def project(name, text, out):
    for h in HEADINGS:
        if not section(text, h): out.append((name, "P1", 0, "missing or empty heading: " + h))
    # A hypothesis table counts wherever it sits, with or without its own heading.
    heads = [h for h in table_heads(text) if any(c.strip().startswith("仮説") for c in h.split("|"))]
    hyp = section(text, "仮説")
    if hyp and not heads:
        heads = [next((l for l in hyp.splitlines() if l.lstrip().startswith("|")), "")]
    for head in heads:
        for col in ["合格ライン", "外れたら"]:
            if col not in head: out.append((name, "P2", 0, "hypothesis table lacks column: " + col))
