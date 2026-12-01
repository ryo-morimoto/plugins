---
max_turns: 15
timeout_seconds: 300
allowed_tools: [Skill, Read, Glob, Grep]
---

次のメモを、チームが読む手順書（Markdown）にして、本文を返答に書いてください。

- 本番の DB マイグレーションは、リリース作業の前日までに staging で一度流す
- 失敗したらその日のリリースは止める
- 流すコマンドは `make migrate ENV=staging`
