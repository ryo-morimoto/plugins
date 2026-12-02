#!/usr/bin/env bash
# Usage: run_case.sh <case.yaml> <out_dir>   (env PLUGIN_DIR overrides the plugin under test)
set -euo pipefail
case_file="$(realpath "$1")"; out="$(mkdir -p "$2" && realpath "$2")"
plugin="${PLUGIN_DIR:-$(cd "$(dirname "$0")/.." && pwd)}"
work="$(mktemp -d)"
fx="$(python3 -c 'import sys,yaml;d=yaml.safe_load(open(sys.argv[1]));print((d.get("fixtures") or {}).get("dir",""))' "$case_file")"
[ -n "$fx" ] && cp -r "$(dirname "$case_file")/../fixtures/$fx/." "$work/"
prompt="$(python3 -c 'import sys,yaml;print(yaml.safe_load(open(sys.argv[1]))["input"])' "$case_file")"
(cd "$work" && claude -p --plugin-dir "$plugin" --output-format json --permission-mode acceptEdits "$prompt" > "$out/transcript.json")
cp -r "$work" "$out/workspace"
