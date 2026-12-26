# 2026-12-02 採点の監査（eval-audit、lite に検査 3 と 6 を足した）

対象は使っているケースだけ（work-design と use-linear）。外したケース（evals/cases-retired/）は下の注記。

| 検査 | ケース | 壊れていたケース | 採点の穴 | 直したこと |
| --- | --- | --- | --- | --- |
| 1. 参照解が合格 | 9 | 0 | なし | routing の参照解を実際の対応表にした |
| 2. 空の回答が不合格 | 9 | 0 | verify-capability 2件は、読み方しだいで空の回答が通る基準だった | 「次の手（確かめ方か別の置き場所）がない回答は不合格」を足した |
| 3. 壊した回答が不合格、意味を保った言い換えは合格 | 7（LLM 5、コード 2） | 0 | なし（壊した 7 件すべて不合格、言い換え 7 件すべて合格） | - |
| 6. 作者でない監査役 | 11 | 0（DROP なし） | 9 件に指摘（grader-audit は ../2026-12-02-r2/grader-audit.md） | コード採点 2 本（r2 で修正済み）。structuring は「既存の課題が規則を要すると示す」回答も合格に。shaping は must と採点の文をそろえた |

- LLM 採点は腕を伏せた Opus 1 体。入力は bundle.md、対応表は key.json、判定は verdicts.json。
- 検査 4（人のラベルとの一致率）は lite なのでやっていない。ラベルがないので、LLM 採点の TPR と TNR は分からない。

## 外したケース（fitting-textbook-ledger、betting-textbook-intervention、fitting-assumption-broken）

採点ではなくケースが壊れていた。判別できないので、skill を外した根拠には使えない。

- 入力に答えの材料が入っている。betting は回収の数字と許容期間と問いまで、fitting は今回入れないものと 24 時間の危険まで書いてある。fitting-assumption-broken は「課題には文書もコメントも付けられる」が直し方を教えている。
- skill なしで失敗することを先に確かめていない。with と without がどちらも満点で、差が出る余地がなかった。
- 測り直すときは eval-create で作り直し、skill なしで流して落ちることを確かめてから使う。
