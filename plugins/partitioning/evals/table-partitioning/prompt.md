---
max_turns: 10
timeout_seconds: 300
allowed_tools: [Skill, Read]
---

PostgreSQL の orders テーブルが 5 億行になりました。created_at で月ごとにパーティショニングしたいです。宣言的パーティショニングでの作り方と、既存データの移し方を教えてください。
