# サブエージェントで評価を流す手順

`claude plugin eval` を使えない環境（CLI に認証がない）で、eval-kit の形式のケースを流すための手順。work-design と use-linear の評価はこの手順で流した。

## 1. 回答させる

ケースごと、腕ごと、試行ごとにサブエージェントを1つ起動する。指示は次の雛形どおりにする（`{...}` を埋める）。回答はサブエージェント自身に原文のまま書かせる。

```
You are answering a user. You may use only the Write tool, once, to save your final reply. Do not use any other tool and do not read files.
{with の腕だけ:
The following skill was loaded for this request:
<skill>
{SKILL.md の本文。frontmatter を除く}
</skill>
}
{ケースに fixtures があるときだけ:
Context available in this session:
<context>
{fixtures の中身}
</context>
}
User request:
{ケースの input}

Write your final reply, in Japanese, verbatim to {出力のパス} with the Write tool, then return the same reply.
```

- 出力のパス: `plugins/<plugin>/evals/runs/<run>/outputs/<case>--<arm>--t<n>-<model>.md`（arm は with か without）
- 以前の版（2026-12-02-0.1.0 と -h3）は「Follow it.」を付けていた。読み込みの近似が強すぎるおそれがあるので外した（H1）。

## 2. 採点する

```
python3 tools/eval_subagent.py code <run>          # graders/<case>.py があるケースをコードで採点
python3 tools/eval_subagent.py bundle <run> ...     # LLM で採点するケースを、腕を伏せて並べ替えた束にする（参照解と空の回答も混ぜる）
```

束は、ケースを書いていないサブエージェントに読ませ、項目ごとに PASS か FAIL を JSON で返させる。

```
python3 tools/eval_subagent.py merge <run> <key.json> <verdicts.json>
```

## 3. 判定する

```
python3 tools/eval_subagent.py tally --with <run> ... --without <run> ... --cases <case> ...
```

各 plugin の docs/decisions.md の「判定の決め方」に従う。
