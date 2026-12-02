"""R1-R3: dead blockers, cycles, and blockers due after the issue they block."""
DEAD = {"canceled", "cancelled", "duplicate"}

def relations(rel, out):
    # Status text is copied from Linear, so case varies and it may be left out.
    status = {k: str(r.get("status") or "").strip().lower() for k, r in rel.items()}
    for k, r in rel.items():
        if not status[k]: out.append((k, "R1", 0, "no status in relations.json"))
        if status[k] in DEAD | {"completed"}: continue
        for b in r.get("blockedBy", []):
            br = rel.get(b)
            if br is None: out.append((k, "R1", 0, "blocker %s has no status in relations.json" % b)); continue
            if status[b] in DEAD: out.append((k, "R1", 0, "blocked by %s (%s)" % (b, status[b])))
            if r.get("due") and br.get("due") and br["due"] > r["due"]: out.append((k, "R3", 0, "blocker %s is due %s, after %s" % (b, br["due"], r["due"])))
    color = {}
    def visit(n, path):
        color[n] = 1
        for b in rel.get(n, {}).get("blockedBy", []):
            if b not in rel: continue
            if color.get(b) == 1: out.append((n, "R2", 0, "cycle: " + " <- ".join(path[path.index(b):] + [b])))
            elif color.get(b) is None: visit(b, path + [b])
        color[n] = 2
    for n in rel:
        if color.get(n) is None: visit(n, [n])
