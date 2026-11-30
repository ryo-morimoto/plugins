"""N1-N7: what a program can judge about a name read alone in a list.

Intent: a name that needs its context, its fields, or its parent to be
understood fails in lists, search, and notifications. Whether a name says the
right thing is not checkable here; the evaluation cases cover that.
"""
import re

JA = re.compile(r"[぀-ヿ一-鿿]")
POINTER = re.compile(r"同じ|上記|前述|次の|(?:^|[、 ])(?:この|その|あの)")
FILLER = re.compile(r"(?:改善|対応)(?:する)?$|その他|フェーズ\s*\d|\b(?:[Pp]hase\s*\d|v\d|misc|stuff|improvements|updates)\b|(?<![\d.])\d\.0(?![\d.])")
# お客さん, 皆さん, たくさん, 屋さん are not people with a name.
OWNER = re.compile(r"(?<![お客皆く屋])さんが")

def names(items, out):
    seen = set()
    for it in items:
        n, level, parent = it.get("name", "").strip(), it.get("level", "item"), (it.get("parent") or "").strip()
        label = "%s %s" % (level, n)
        if not n: out.append((label, "N1", 0, "empty name")); continue
        if n.endswith(("。", ".")): out.append((label, "N2", 0, "ends with a period"))
        limit = 40 if JA.search(n) else 80
        if len(n) > limit: out.append((label, "N3", 0, "%d characters, over %d" % (len(n), limit)))
        m = POINTER.search(n)
        if m: out.append((label, "N4", 0, "points outside the name: " + m.group().strip("、 ")))
        m = FILLER.search(n)
        if m: out.append((label, "N5", 0, "filler word: " + m.group()))
        if OWNER.search(n): out.append((label, "N6", 0, "names who does it; use the assignee field"))
        if parent and len(parent) >= 6 and parent in n: out.append((label, "N7", 0, "repeats the parent's name"))
        elif (level, parent, n) in seen: out.append((label, "N7", 0, "same name as a sibling"))
        seen.add((level, parent, n))
