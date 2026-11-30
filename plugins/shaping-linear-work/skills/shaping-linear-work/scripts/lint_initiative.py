"""I1-I3: an initiative that keeps an ideal needs a gap, a review date, and a close condition."""
import re

HEADINGS = ["理想", "今との差", "近づき方", "見直し日", "閉じる条件"]
cells = lambda l: [c.strip() for c in l.strip().strip("|").split("|")]

def section(text, heading):
    m = re.search(r"^## %s\s*$(.*?)(?=^## |\Z)" % heading, text, re.M | re.S)
    return m.group(1).strip() if m else ""

def initiative(name, text, out):
    for h in HEADINGS:
        if not section(text, h): out.append((name, "I1", 0, "missing or empty heading: " + h))
    review = section(text, "見直し日")
    if review and not re.search(r"\d{4}-\d{2}-\d{2}", review): out.append((name, "I2", 0, "見直し日 has no YYYY-MM-DD date"))
    gap = section(text, "今との差")
    if not gap: return
    rows = [cells(l) for l in gap.splitlines() if l.lstrip().startswith("|")]
    if not rows or "今の値" not in rows[0]:
        out.append((name, "I3", 0, "今との差 needs a table with a 今の値 column")); return
    i = rows[0].index("今の値")
    values = [r[i] for r in rows[2:] if len(r) > i]
    if not any(v not in ("", "-") and not v.startswith(("未測定", "未定")) for v in values):
        out.append((name, "I3", 0, "no measure has a 今の値"))
