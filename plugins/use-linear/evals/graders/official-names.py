import re
NEG = re.compile(r"(スプリント|sprint)[^。\n]{0,12}(ではなく|ではない|と呼ばず|と呼ばない)|(ではなく|not)[^。\n]{0,12}(スプリント|sprint)", re.I)
def grade(text: str) -> bool:
    """Linear's names: Cycle, Project update (https://linear.app/docs/initiative-and-project-updates), Document.
    v2 (from the independent grader audit): case-insensitive Document; a negated mention of sprint is not a use of it."""
    body = NEG.sub("", text)
    return (bool(re.search(r"Cycle|サイクル", text)) and bool(re.search(r"Project update", text, re.I))
            and bool(re.search(r"Document|ドキュメント", text, re.I)) and not re.search(r"スプリント|sprint", body, re.I))
