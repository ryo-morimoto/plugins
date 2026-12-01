# equipping

> **検証中（experimental）です。** より良いスコープに組み替える可能性が高く、名前・構成・書式は、予告なく変わります。

人やエージェントが行動のときに読む文書を、渡す前に決定的な検査で止めます。

- **Skill** `distilling`: 目的と問い、台帳を書かせ、検査が合格するまで直させます。本文は手順だけです。
- **検査** `skills/distilling/scripts/check_doc.py`: 描画（HTML と PNG）、評価関数 J（忠実さ、網羅、原文にない仕組みを足していないこと）、未決と文書の情報の位置、日本語の言い回し（`jplint.sh`）を1回で判定します。

## スキル本文に原則を書いていない理由

0.1.0 には、置き場所を決めるスキル `placing` と、原則と具体の規則がありました。2026-12-02 の eval（`evals/`、各1回）では、写しを作らない・仕組みを足さないの2ケースで、プラグインの有無による差がありませんでした。効果を示せないので外しました。長い会話の中でだけ失敗が起きるという仮説を `evals/hypotheses.yaml` に残しています。そこで差が出たら、その規則だけを戻します。

## 入れる前に知っておくこと

- 検査には `markdown-it-py`、`playwright`（Chromium）、`npm`、`git`、`python3` が要ります。初回に mermaid と textlint などを `~/.cache` に取得します。
- 言い回しの検査は日本語の文書向けです。`uv` がないと natural-japanese の検査は飛ばされます。
- claude.ai に `mapping-prose-to-structure` を上げている場合は、そちらを外してください。

## インストール

```
/plugin install equipping --marketplace ryo-morimoto/plugins
```

## 確かめ方

無料（CI でも動きます）:

```
python3 -m unittest discover -s plugins/equipping/tests
```

振る舞い（モデルの利用量がかかります。plugin のディレクトリで実行）:

```
claude plugin eval . --runs 1 --model sonnet --no-publish --trust-plugin --max-cost-usd 1
```

## 分かっている限界

- 台帳（問いと事実）は書き手が作るので、甘くなりやすいです。書いていないエージェントに作らせるのが望ましいです。
- eval は各1回、サブエージェントでの実行です。`claude plugin eval` ではまだ回していません。
