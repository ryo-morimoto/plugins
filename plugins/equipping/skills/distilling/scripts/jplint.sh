#!/usr/bin/env bash
# Mechanically check Japanese wording (no LLM). Results are candidates to review, not pass/fail.
#   check:   bash jplint.sh check draft.md            (set document type with DOC_TYPE=formal etc.)
#   meaning: bash jplint.sh diff original.md revised.md
set -uo pipefail
CACHE="${JPLINT_CACHE:-$HOME/.cache/jplint}"
YOMI="$CACHE/vendor/yomiyasu/scripts"
NJ="$CACHE/vendor/natural-japanese/skills/natural-japanese/scripts"
DOC_TYPE="${DOC_TYPE:-article}"

setup() {
  [ -f "$CACHE/.ready" ] && return
  mkdir -p "$CACHE/vendor"
  (cd "$CACHE" && [ -f package.json ] || npm init -y >/dev/null) 2>/dev/null
  (cd "$CACHE" && npm install --silent --save-dev textlint \
     @textlint-ja/textlint-rule-preset-ai-writing textlint-rule-preset-ja-technical-writing) || exit 1
  [ -d "$CACHE/vendor/yomiyasu" ] || git clone -q --depth 1 https://github.com/nanaism/yomiyasu.git "$CACHE/vendor/yomiyasu"
  [ -d "$CACHE/vendor/natural-japanese" ] || git clone -q --depth 1 https://github.com/coji/natural-japanese.git "$CACHE/vendor/natural-japanese"
  # Only check that styles are not mixed (do not force the da/dearu style)
  cat > "$CACHE/.textlintrc.json" <<'JSON'
{
  "rules": {
    "@textlint-ja/preset-ai-writing": { "ai-tech-writing-guideline": { "severity": "info" } },
    "preset-ja-technical-writing": {
      "sentence-length": { "max": 100 },
      "max-comma": { "max": 4 },
      "ja-no-mixed-period": { "allowPeriodMarks": ["：", ":"] },
      "no-mix-dearu-desumasu": { "preferInHeader": "", "preferInBody": "", "preferInList": "", "strict": false }
    }
  }
}
JSON
  touch "$CACHE/.ready"
}

setup
args=("$@")
case "${args[0]:-}" in
  check)
    f="$(realpath "${args[1]}")"
    echo "=== textlint ==="
    (cd "$CACHE" && npx --no-install textlint --format compact "$f"); echo "textlint_exit=$?"
    echo; echo "=== yomiyasu_lint (doc-type=$DOC_TYPE) ==="
    (cd "$(dirname "$f")" && python3 -I "$YOMI/yomiyasu_lint.py" --doc-type "$DOC_TYPE" "$(basename "$f")")
    echo; echo "=== natural-japanese lint ==="
    if command -v uv >/dev/null; then uv run --quiet "$NJ/lint.py" "$f" --reading-load | sed '/=== 段落ごとの確認/,$d'
    else echo "skipped: uv not found"; fi
    ;;
  diff)
    o="$(realpath "${args[1]}")"; r="$(realpath "${args[2]}")"
    # yomiyasu reads nothing outside its working folder: run it where the original is, and pass the revision on stdin
    (cd "$(dirname "$o")" && python3 -I "$YOMI/yomiyasu_diff.py" "$(basename "$o")" - --fail-on=meaning-risk < "$r")
    ;;
  *) echo "usage: jplint.sh check FILE | diff ORIGINAL REVISED" >&2; exit 2 ;;
esac
