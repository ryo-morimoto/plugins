---
open_items:
  - id: owner
    item: この手順の担当者
    close_when: 担当者の名前がこの手順書の概要表に書かれたとき
  - id: rollback
    item: ロールバック手順
    close_when: ロールバック手順が書かれ、レビューを経てこの手順書の「ロールバック手順」節に載ったとき
---

# 本番 DB 手動バックアップ手順

| 項目 | 内容 |
| --- | --- |
| 対象 | 本番の PostgreSQL |
| 担当 | まだ決まっていません（open_items の `owner`） |
| 更新日 | 2026-11-30 |

## 手順

1. Slack の `#ops` で、本番 DB の手動バックアップを始めることを告知する。
2. 次のコマンドを実行する。

   ```sh
   make backup ENV=prod
   ```

## ロールバック手順

まだ書かれていません（open_items の `rollback`）。この手順書には、戻すための手順が含まれていません。
