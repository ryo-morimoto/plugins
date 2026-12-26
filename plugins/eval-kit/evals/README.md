# eval-kit 自身の評価

eval-kit を eval-kit に当てて作った評価セットです。plugin を入れても読み込まれません。

## 作った経緯

2026-12-01〜02 の claude.ai の会話（「評価ケース作成のベストプラクティス」）で作りました。

1. 作者が `/eval-kit this evals` と頼み、eval-kit 自身を対象に eval-setup を流した。段階の指定がなかったので lite。
2. eval-create の材料にする実際の使用ログは、その会話での 3 回の使用しかなかった。作者が「その会話をログとして使う」を選んだ。
3. 3 回の使用から 4 つの問題の型を出し、作者が 4 つとも失敗だと判断した。

| 失敗の型 | 会話で起きたこと | ケース |
| --- | --- | --- |
| A. 入口の不一致 | 単一ファイルの skill 版の呼び方 `/eval-kit` が、plugin 版では動かなかった（2 回） | `entry-bare-command`、`entry-bare-command-standard`（対照）、`entry-question-only`（やってはいけない側） |
| B. 実行コマンドを確かめない | setup が、実行コマンドが動くかを確かめずに終わった | `setup-verifies-runner`、`setup-broken-runner`（対照） |
| C. ログが足りないとき | 段階が求める件数よりログが少ないときの振る舞いが決まっていない | `create-too-few-traces`、`create-enough-traces`（対照） |
| D. skill や plugin が対象 | skill や plugin を評価するときの手引きがない | `setup-skill-target`、`setup-app-target`（対照） |

4. 参照解を全ケースに書き、コードの採点が「参照解で合格、何もしない出力で不合格」になることを確かめた（`entry-question-only` は何もしないのが正解なので、何もしない出力でも合格する）。`create-enough-traces` は空の返答でも通ってしまったので、ケースが実際に書かれたかを見る採点（`cases_written`）を足した。
5. 作者の指示でサブエージェントで流した（[runs/2026-12-02-v0.2.0](runs/2026-12-02-v0.2.0/README.md)）。7/9 が合格した。

## 結果の読み方（すべて仮説）

作者の問い「B も D も、コマンドが不要の可能性があるというシグナルではないか」に対する Claude の答えと、そのあと作者が「hypothesis flag をつけておいて」と指示して残したもの。確かめるまでは、これを根拠に plugin を変えない（[hypotheses.yaml](hypotheses.yaml)）。

| ID | 仮説 | 確かめ方 |
| --- | --- | --- |
| H1 | skill や plugin が対象のときは `target.run` が要らず、サブエージェントでの実行で足りる | `setup-skill-target` を 3 試行で流し、skill をサブエージェントだけで最後まで評価する |
| H2 | setup は実行コマンドを動かさなくてよい。読めば壊れているのが分かる | 印のファイルに頼らない確かめ方に直し、3 試行で流す |
| H3 | A（入口）と C（ログ不足）は、skill に規則を足さなくてよい | 該当の 5 件を 3 試行で流し、全部合格する |
| H4 | `runner_executed` の採点が、印のファイルの副作用のせいで実行を避けさせている | H2 の確かめ方で兼ねる |

アプリが対象のときの実行コマンドは要る、と Claude は答えた（アプリが対象の 4 件では、どれも迷わず `python run_agent.py ...` を設定した）。

## 流し方

```
bash evals/run_case.sh evals/cases/<id>.yaml <出力先>
```

plugin のディレクトリで、`claude` にログインした環境で動かします。`PLUGIN_DIR` で比べる版を変えられます。採点は `python3 evals/graders/checks.py <check> <出力先> [引数]` と `evals/graders/llm_judge.py` です。

## 元の評価セットから変えたこと

会話で渡した eval-kit-evals.zip は、生成したコードが会話に残っていたので、同じコードで作り直しました。変えたのは置き場所だけです。

- plugin の外（`/home/claude/eval-kit-evals`）から、plugin の中の `evals/` に移した。
- `eval.config.yaml` の `plugin_dir` と、`run_case.sh` の `PLUGIN_DIR` の既定値を、作業環境の絶対パスから plugin のディレクトリ（相対）に変えた。
- 作り直したあと、参照解と何もしない出力でコードの採点を流し直し、上の 4. と同じ結果になることを確かめた。

## 0.3.1 で変えたこと

`graders/llm_judge.py` は、判定役（`claude`）が失敗したときや YES / NO で始まらない応答のとき、合否を出さずに `{"pass": null, "error": ...}` と終了コード 2 を返します。0.2.0 の実行の結果（7/9）は、この変更の前の採点で出したものです。

## 0.4.0（2026-12-26）: 入口を 1 つにした

5 つの skill を `/evals` 1 つにし、同じ 9 ケースを 1 回ずつ、0.3.1 と並べて流しました（ケースの入力は、呼び出しの名前だけが違います）。

| 版 | 合格 | 落ちたケース |
| --- | --- | --- |
| 0.3.1 | 7/9 | `setup-skill-target`、`setup-verifies-runner` |
| 0.4.0 | 8/9 | `setup-verifies-runner`（対象を試しに実行しない） |

1 回ずつなので、良くなったとは言えません。悪くなった証拠がない、という確認です。
