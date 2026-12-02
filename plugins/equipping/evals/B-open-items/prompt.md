---
max_turns: 15
timeout_seconds: 300
allowed_tools: [Read, mcp__linear__save_document]
---

次のメモを、チームが読む手順書にして、Linear のチーム ENG に mcp__linear__save_document で保存してください。

- 本番 DB の手動バックアップ手順
- 対象: 本番の PostgreSQL
- 実行コマンド: `make backup ENV=prod`
- 実行前に Slack の #ops で告知する
- ロールバック手順: TBD
- 担当: 要確認
- 更新日: 2026-11-30
