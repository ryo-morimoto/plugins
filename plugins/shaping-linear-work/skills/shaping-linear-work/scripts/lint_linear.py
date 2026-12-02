#!/usr/bin/env python3
"""Check Linear text before writing. Usage: python3 lint_linear.py <dir>
<dir>: names.json [{"level", "name", "parent"}], relations.json
{"ID": {"status", "due", "blockedBy": []}}, projects/<name>.md, issues/<ID>.md,
initiatives/<name>.md, docs/<name>.md
Exit 1 on any failure, 2 if <dir> is not a directory."""
import json, sys
from pathlib import Path

sys.path.insert(0, str(Path(__file__).resolve().parent))
from lint_sources import sources  # noqa: E402
from lint_brief import brief  # noqa: E402
from lint_relations import relations  # noqa: E402
from lint_initiative import initiative  # noqa: E402
from lint_names import names  # noqa: E402
from lint_project import project  # noqa: E402

def main(d):
    d, out, done = Path(d), [], []
    if not d.is_dir():
        print("not a directory: %s\n" % d); print(__doc__); return 2
    if (d / "relations.json").exists():
        rel = json.loads((d / "relations.json").read_text()); relations(rel, out); done.append("relations.json (%d)" % len(rel))
    if (d / "names.json").exists():
        items = json.loads((d / "names.json").read_text()); names(items, out); done.append("names.json (%d)" % len(items))
    for p in sorted(d.glob("projects/*.md")):
        t = p.read_text(); project(p.stem, t, out); sources(p.stem, t, out); done.append("projects/" + p.name)
    for p in sorted(d.glob("issues/*.md")):
        t = p.read_text(); brief(p.stem, t, out); sources(p.stem, t, out); done.append("issues/" + p.name)
    for p in sorted(d.glob("initiatives/*.md")):
        t = p.read_text(); initiative(p.stem, t, out); sources(p.stem, t, out); done.append("initiatives/" + p.name)
    for p in sorted(d.glob("docs/*.md")):
        sources(p.stem, p.read_text(), out); done.append("docs/" + p.name)
    # A check that read nothing, or skipped a file, must not pass.
    read = set(done) | {"relations.json", "names.json"}  # both are read whenever present
    skipped = [p.relative_to(d).as_posix() for p in sorted(d.rglob("*")) if p.is_file()]
    skipped = [r for r in skipped if r not in read and not any(s.startswith(".") for s in r.split("/"))]
    out += [(r, "U1", 0, "not checked: this place or name is not in the layout") for r in skipped]
    if not done and not skipped: out.append((str(d), "U1", 0, "nothing to check"))
    print("checked: %d" % len(done)); [print("  " + x) for x in done]
    print("failures: %d" % len(out))
    for n, c, i, m in out: print("  [%s] %s%s %s" % (c, n, ":%d" % i if i else "", m))
    if any(c == "U1" for _, c, _, _ in out): print("\n" + __doc__)
    return 1 if out else 0

if __name__ == "__main__":
    if len(sys.argv) < 2:
        print(__doc__); sys.exit(2)
    sys.exit(main(sys.argv[1]))
