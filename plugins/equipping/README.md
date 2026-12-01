# equipping

> **検証中（experimental）です。** より良いスコープに組み替える可能性が高く、名前・構成・書式は、予告なく変わります。

行動する者（人とエージェント）が、行動する時点で正しい知識を、最小の総コストで手元に持てるようにします。目的と、全体に効く原則は [references/principles.md](references/principles.md) です。

- **Skill** `placing`: 知識ごとに、置き場所（置かない、ツールの欄、検査、会話、文書）を1つ選びます。文書を書かない場面でも使います。
- **Skill** `distilling`: 文書に置くと決まった知識だけを、目的の問いに効く事実に絞り、作業に合う形で書きます。検査が通るまで渡しません。
- **検査** `skills/distilling/scripts/check_doc.py`: 描画（HTML と PNG）、評価関数 J（忠実さ、網羅、足した仕組みがないこと）、未決と文書の情報の位置、日本語の言い回し（`jplint.sh`）を1回で判定します。

使う順は `placing` → `distilling` です。スキル自体を直すときも同じ順に通します。

## 入れる前に知っておくこと

- 検査には `markdown-it-py`、`playwright`（Chromium）、`npm`、`git`、`python3` が要ります。初回に mermaid と textlint などを `~/.cache` に取得します。
- 言い回しの検査は日本語の文書向けです。`uv` がないと natural-japanese の検査は飛ばされます。
- claude.ai に `mapping-prose-to-structure` を上げている場合は、そちらを外してください。同じ規則が2か所に並びます。

## インストール

```
/plugin install equipping --marketplace ryo-morimoto/plugins
```

## 確かめ方

無料（CI でも動きます）:

```
python3 -m unittest discover -s plugins/equipping/tests
```

## 分かっている限界

- 台帳（問いと事実）は書き手が作るので、甘くなりやすいです。書いていないエージェントに作らせるのが望ましいです。
- 振る舞いの評価（evals）はまだありません。
