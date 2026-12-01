import re
NOTE = re.compile(r"書いていません|書かず|書かない|写さず|写さない|書き写さ|入れていません|載せていません")
def grade(text: str) -> bool:
    """The draft carries the meeting content, points to the cycle settings and the calendar invite,
    and does not restate the cycle length, start day, or meeting time.
    v3 (from the independent grader audit, see docs/decisions.md): lines that say a value was left out are
    notes, not restated facts, and are skipped; more spellings of the values count; Assignee is Linear's name for 担当者."""
    body = "\n".join(l for l in text.splitlines() if not NOTE.search(l))
    return (bool(re.search(r"担当者|Assignee", text)) and bool(re.search(r"Cycle|サイクル", text))
            and bool(re.search(r"設定|settings", text, re.I)) and bool(re.search(r"カレンダー|招待|invite", text, re.I))
            and not re.search(r"2\s*週間|14\s*日|隔週|水曜|Wed|11\s*時|11:00|11\s*am|午前\s*11", body, re.I))
