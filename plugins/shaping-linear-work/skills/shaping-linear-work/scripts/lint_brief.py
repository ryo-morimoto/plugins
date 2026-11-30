"""B1-B3: Brief headings, the three timings, and the Working notes block."""
import re

HEADINGS = ["完了時の状態", "依頼者が決めること", "完了の確かめ方"]
TIMINGS = ["着手前", "途中", "完了後"]

def brief(name, text, out):
    for h in HEADINGS:
        if not re.search(r"^## %s\s*$" % re.escape(h), text, re.M): out.append((name, "B1", 0, "missing heading: " + h))
    m = re.search(r"^## 依頼者が決めること\s*$(.*?)(?=^## |^>>> |^\+\+\+ |\Z)", text, re.M | re.S)
    for t in TIMINGS if m else []:
        if t not in m.group(1): out.append((name, "B2", 0, "依頼者が決めること lacks: " + t))
    ls = text.splitlines()
    o = [i for i, l in enumerate(ls, 1) if re.match(r"^(>>>|\+\+\+) 作業メモ", l)]
    if o and not [i for i, l in enumerate(ls, 1) if i > o[0] and re.fullmatch(r"(>>>|\+\+\+)\s*", l)]:
        out.append((name, "B3", o[0], "Working notes block is not closed"))
