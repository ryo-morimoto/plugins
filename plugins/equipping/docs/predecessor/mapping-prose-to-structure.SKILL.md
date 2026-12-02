---
name: "mapping-prose-to-structure"
description: "人が読む文書（仕様、規程、手順書、Doc、README）を書く・直すとき、目的に必要な事実だけを漏れなく高密度に、情報の形に合う部品で書き、描画・評価関数 J・言い回し検査を決定的に通してから渡す。"
---

# 目的に必要な事実だけを、構造で読ませる

**意図**: 読み手が文章から表や図を頭で組み直す外在的認知負荷と、目的に関係のない情報をより分ける負荷を、書き手が先に引き受ける。

**目的**: 評価関数 J を最大化する。必要な事実は漏らさず、それ以外はゼロにし、注意の1単位（1画面、1視線、見出し1つ）あたりの密度を最大にし、中身は変えない（情報等価）。

**手段**: 情報の形と読み手の作業に合う部品をカタログから選ぶ。検査は付録の `check_doc.py` が決定的に行い、描画、構造、J、言い回しの機械検査を1回で必ず通して、合否もスクリプトが決める。作成も改善も同じ判断で行い、改善では今の塊ごとの「部品 × 情報の形 × 問題」の分解から判断する。

## 評価関数 J

**定義**

- **目的 P**: 読み手 × 作業 × 下す判断。
- **Qₚ**: P から作る、答えが1つに決まる問いの集合。
- **原子的事実**: 1つの情報だけを持つ短い文。
- **R**: Qₚ に答えるのに要る原子的事実の集合。
- **A**: 文書の中にある原子的事実の集合。

| 項 | 定義 | 目標 |
|---|---|---|
| 忠実度 F | A のうち、原文で裏付けられる事実の割合 | ＝1（ゲート） |
| 網羅度 C | Qₚ のうち、文書だけで答えられる問いの割合 | ＝1（ゲート） |
| 目的適合度 P_rel | A のうち、Qₚ のいずれかの問いに要る事実の割合。外しても答えが変わらない事実は目的外 | →1 |
| 重複 U | 同じ事実が2回目以降に現れる割合。図の文章版は除く | 0 |
| 局所負荷 L | 1つの文・セル・リスト項目・図のラベルに入っている事実の最大数と、その中央値との比 | 最大数は約4以下。突出した塊を作らない |
| 密度 ρ | 必要な事実の数 ÷ 画面数。表示文字1000字あたりの値も計算する | 改善前より上げる |
| 位置 V | R のうち、最初の1画面に表示される事実の割合 | 最大 |

**評価の順序（辞書式）**: F＝1 と C＝1 を満たさなければ不可。満たしたら、P_rel、U、L、ρ と V の順に優劣を決める。短さも長さも、それ自体は評価しない。印象ではなく、事実の数で数える。

## 制約

- **目的外の事実はゼロ**: 正しくても Qₚ に効かない事実は、人にも LLM にも邪魔になる。「念のため」の背景は削るか、別の文書へのリンクにする。ただし、Qₚ が狭いと必要な事実まで削ってしまう。Qₚ は読み手の作業をすべて覆うように作る。
- **密度は構造、融合、抽象化で上げる**: 長さを増やさずに事実を詰める。密度には最適点があるので、読みやすさが落ちる手前で止める。
- **文を詰めない**: 人が読む文書では、助詞や語を間引かない。名詞化の積み重ねや電報文体も使わない。トークンを削る圧縮は、LLM だけが読む入力に限る。
- **情報量を均一にする**（UID）: 1つの文やセルに事実を集中させず、文書全体にならす。
- **重要な事実は冒頭に置く**: 中ほどに埋めた情報は、人にも LLM にも拾われにくい。
- **用語は意味の錨**: 1つの概念に1つの語を当て、確立した名前で呼ぶ。同義語を混ぜない。ただし、用語や名詞を並べて文を詰め込まない。
- **前置きを置かない**: 前置き、役割の宣言、修飾だけの語は、事実を運ばない。
- **規則の主語は役割**: 規則や流れの「誰が」は役割名（リード、実施者など）で書く。人と役割の対応は1か所の表にだけ書く。人名と役割名を同じ概念に混ぜない。
- **1つの事実は文書をまたいでも1か所**: 他の文書やツールが正（SoT）の事実は、要約でも写さずリンクにする。この文書が正とする事実だけを本文に書く。
- **閉じた文書にする**: 未決・TBD・空欄の値（「-」）・下書き・（仮）を残したまま渡さない。利用者にその場で決めてもらうか、終われば消える作業なら issue に移して本文から消す。承認待ちのように残す必要があるものは、台帳の `open_items` に閉じる条件（誰が・いつ・何をすれば閉じるか）を書く。
- **メタデータは冒頭の1行**: 状態・承認・見直し日などの文書の情報は冒頭の1行にまとめ、本文の規則（対象範囲など）は本文に置く。末尾の「未決」節や本文中の「状態：」を作らない。
- **認知的適合**: 部品は読み手の作業（値を引く／比べる／手順をこなす／理解する／判断する）で選ぶ。値を引くなら表、関係や傾向を見るなら図かグラフ。
- **論証は段落**: 因果・理由・トレードオフは文章のまま書く（箇条書きにすると「なぜ」「だから」「ただし」が消える）。2〜3項目の並列や3手順以下の流れは構造化しない。
- **熟達化反転効果**: 熟達者向けの文書では、図と同じ内容を文章で重ねない。文の命題密度を上げてよいのも熟達者向けだけ。
- **作業記憶は約4塊**: 互いに関係し合う要素（比べる列、同時に満たす条件）は、1つの表や文で約4つまで。関係し合わない要素（表の行）は多くてよい。
- **分離注意を避ける**: ラベルは図の中に、説明は図の隣に置く。「上の表を参照」のような往復をさせない。
- **1つの塊に1種類**（Information Mapping）: 手順・過程・構造・概念・原則・事実・分類を混ぜない。
- **段階的開示**: 隠してよいのは二次的な情報だけ。主作業に要る情報は既定で見える場所に置く。
- **装飾を削ることは目的ではない**: 削る基準は「事実を運ばないか、他と重複しているか」。
- **図の構造エラー**: 欠落、逆向きの矢印、原文にない関係を、原文と両方向で照合して0にする。
- **図のアクセシビリティ**: 図には文章版を付け、`accTitle:` と `accDescr:` を書く（`%%` を付けるとコメントとして無視される）。色だけで意味を区別しない。
- **完了の条件**: `check_doc.py` の `verdict` が `pass` で、描画した画像を見るまで完了としない。合否をモデルの判断で上書きしない。確かめられなかったことは「未確認」と書く。

## 部品カタログ

| 部品 | 使いどころ |
|---|---|
| if-then 表 | 条件 → 結果。条件が2軸なら行×列の表 |
| 比較表 | 対象 × 観点。新しい事実は段落ではなく列として足す |
| small multiples | 同じ形の表や図を並べる。比較が視線の移動だけで済む |
| 番号付きリスト | 4手順以上、または順序が重要な手順 |
| 状態遷移図（`stateDiagram-v2`）＋遷移の表 | 状態と遷移 |
| flowchart | 状態のない分岐処理 |
| シーケンス図 | 主体間のやりとりの順序 |
| グラフ | 量の傾向や差。量は共通の軸上の位置か長さで表し、面積や色だけで表さない |
| Callout | 見落とすと事故になる注意だけ。1文書に数個まで（最小の効果的な差） |
| 折りたたみ | 二次的な情報 |
| 見出し | 結論か問いを、先頭の2語に置く |
| 配置 | 近接、整列、囲みで関係を示し、線や文を省く（囲みが最も強く、整列は弱い） |
| 共通の一文 | すべての行で同じ値になる列を、表の上の1文にまとめる |
| micro/macro | 冒頭に全体（結論や要約の表）、同じ面に細部 |
| 多役 | 見出しを区切りと結論に、行ラベルを条件に兼ねさせる |
| 段落 | 論証と導入 |

## 検証の手段

- **決定的な検査**: 付録の `check_doc.py` と `jplint.sh` を同じフォルダ（`/tmp`）に書き出し、`python3 /tmp/check_doc.py 文書.md --ledger ledger.json --out-dir 出力先` を実行する。1回の実行で、描画（HTML と PNG）、構造の検査、J、言い回しの機械検査を必ず通し、合否をスクリプトが決める。依存は `markdown-it-py`、`playwright`、npm、git、python3。Mermaid は初回だけ npm から取得する。uv があれば natural-japanese の検査も走る。
  - **合否**: JSON の `verdict` が `pass` で終了コード 0 なら合格。`fail` で終了コード 2 なら、`fail_reasons` をすべて直して再実行する。
  - **合格の条件**: 台帳がある。J のゲート（F＝1、C＝1）を満たす。J の `flags` が空。`table_problems`、`mermaid_errors`、`overflowing_elements` が空で、描画できた。`closure_problems`（閉じていない項目）と `metadata_problems`（冒頭の1行の外にある文書の情報）が空。jplint の3つの検査がすべて実行され、指摘が免除の件数以内。
  - **閉じているかは J と別に見る**: 「未決」と書いてあれば「決まっているか」という問いに答えが出てしまい、J は通る。閉じているかは `closure_problems` で判定する。
  - **合格の記録**: JSON の `sha256` は検査した内容のもの。文書を直したら、そのつど再実行する。
  - **PNG**: 合格しても、描画した PNG を目で見るまで完了としない。
  - **台帳**（必須）: `ledger.json` に P、Qₚ（原文から答えが1つに決まる問いを5〜10個）、A を書く。形は付録の冒頭にある。書いた本人が採点すると甘くなるので、できれば変換を見ていない別のエージェントに作らせる。
  - **事実ごとに付けるもの**: `quote`（描画後の文字列の中でその事実を一意に指す部分）、`supported`（原文で裏付けられるか）、`dup_of`（重複なら先に出た事実の id）。問いごとに、答えに要る事実の id を `needs` に書き、文書にない事実は `missing:説明` と書く。
  - **スクリプトが測るもの**: 各 `quote` が描画したページにあるか、どの文・セル・図のラベルにあるか、最初の1画面に入るか。そこから `verdict`、`gates`、`F`、`C`、`P_rel`、`U`、`L`、`rho`、`V`、`flags` を出す。
  - **改善のとき**: 元の文書にも同じ Qₚ で台帳を作り、ρ と V を直した版と比べる。
- **言い回しの指摘の扱い**（日本語の文書）: `check_doc.py` が付録の `jplint.sh` を必ず実行する。LLM は使わない。`DOC_TYPE=formal`（規程・仕様、既定）、`pr`、`incident`、`minutes`、`mail` などで文書の種類を指定する。
  - 直すのは、事実を運ばない語（「鍵となる」「静かに効く」など）と、読み手を迷わせる箇所。直さずに残す指摘は、台帳の `lint_waivers` に道具ごとの件数と理由を書く。理由のない免除はしない。
  - 直すときは、指摘された行の指摘された点だけを変える。指摘のない文の言葉遣いや言い切りの強さは変えない。
  - カタログで選んだ部品（表、太字の行ラベル、チェックリスト）を、箇条書きの割合や太字の多さの指摘だけを理由に崩さない。
  - 直したら `bash /tmp/jplint.sh diff 元.md 後.md` で、数値、否定、推量、消えた文の変化を確かめる。「意味が変わる恐れ」は変更メモに書く。

## 記法

- **GFM**: Callout は `> [!NOTE|TIP|IMPORTANT|WARNING|CAUTION]`。図は ```` ```mermaid ````。表は GFM の表。
- **Linear**: Callout は GFM と同じ5種類（色とアイコンは失われる）。折りたたみは `+++ 題` で始めて `+++` で閉じる。数式、段組み、脚注は使えない。下書きを頼まれたら private で作り、チームへの公開は利用者が決める。書き直すときは、利用者が手で直した箇所（語、列幅の `<!-- linear:table-colwidths -->` など）を読み直して残す。
- **Notion**: Callout と toggle は Notion 独自のブロック。

## 返すもの

- **返答**: 変更メモを書く。
  - P と Qₚ
  - 塊 → 部品（理由）、段落のまま残した塊と理由
  - 削った目的外の事実
  - `check_doc.py` の `verdict`、J、jplint の件数。改善のときは直す前と後の両方
  - 言い回し検査で直した点と、`lint_waivers` で免除した指摘（理由）
  - `open_items` に残した項目と、閉じる条件
  - 未確認のこと
- **文書本体**: ファイルに書く。

## 付録: check_doc.py

````python
#!/usr/bin/env python3
"""文書の検査を決定的に行う。描画（HTML と全ページ PNG）、構造の検査、評価関数 J、言い回しの機械検査（jplint.sh）を
1回の実行で必ず通し、合否 verdict をスクリプトが決めて JSON で返す。合格なら終了コード 0、不合格なら 2。

使い方: python3 check_doc.py <doc.md> --ledger ledger.json [--out-dir DIR] [--width 900]
jplint.sh はこのスクリプトと同じフォルダに置く。文書の種類は環境変数 DOC_TYPE（既定 formal）。
対応: GFM 表・タスクリスト・コード、mermaid、> [!NOTE] 系 Callout、Linear の +++ 折りたたみ、<details>。

台帳（ledger.json）の形:
{
  "purpose": "読み手 × 作業 × 判断",
  "questions": [{"id": "q1", "q": "問い", "answer": "答え", "needs": ["f1", "f2"]}],
  "facts": [{"id": "f1", "quote": "文書に表示される文字列の一部", "supported": true, "dup_of": null}],
  "lint_waivers": {"textlint": {"count": 1, "reason": "免除する理由"}},
  "open_items": [{"text": "状態：下書き", "close_when": "閉じる条件（誰が・いつ・何をすれば閉じるか）"}]
}
- facts: 文書 D の原子的事実。quote は描画後の表示文字列（Markdown 記号なし）のうち、その事実を一意に特定できる部分。
  表のセルをまたぐ文字列は使えない。同じ文字列が2か所にあるなら、別の語も含めて一意にする。
- supported: 原文で裏付けられるか。dup_of: 既出の事実と同じなら、その id。
- needs: その問いに答えるのに要る事実の id。文書にない事実は facts に入れず、"missing:説明" と書く。

- lint_waivers: 直さずに残す言い回しの指摘。道具（textlint、yomiyasu、natural_japanese）ごとに件数と理由を書く。
  書いた件数を超える指摘があれば不合格。省略すると0件扱い。
- open_items: 閉じる条件つきで残す項目。text はその項目がある行の一部。close_when が空なら免除しない。

J は辞書式: F=1 と C=1 がゲート → P_rel → U → L → ρ・V。
verdict が pass になる条件: 台帳がある、J のゲートを満たす、J の flags が空、表・Mermaid・はみ出しの問題がない、
描画できた、閉じていない項目と散らばった文書の情報がない、jplint の3つの検査がすべて実行され、指摘が免除の件数以内。
"""
import argparse
import hashlib
import html
import json
import os
import re
import shutil
import statistics
import subprocess
from pathlib import Path

from markdown_it import MarkdownIt

CACHE = Path(os.environ.get("RENDER_PREVIEW_CACHE", Path.home() / ".cache" / "render-preview"))
ALERT_TYPES = {"NOTE": "#0969da", "TIP": "#1a7f37", "IMPORTANT": "#8250df", "WARNING": "#9a6700", "CAUTION": "#cf222e"}
L_LIMIT = 4


def mermaid_js():
    target = CACHE / "node_modules" / "mermaid" / "dist" / "mermaid.min.js"
    if target.exists():
        return str(target)
    if shutil.which("npm") is None:
        return None
    CACHE.mkdir(parents=True, exist_ok=True)
    subprocess.run(["npm", "install", "--silent", "--prefix", str(CACHE), "mermaid@11"],
                   capture_output=True, timeout=300)
    return str(target) if target.exists() else None


def preprocess(md):
    out, stack = [], 0
    for line in md.splitlines():
        m = re.match(r"^\+\+\+\s*(.*)$", line)
        if m and m.group(1).strip():
            out.append(f"<details><summary>{html.escape(m.group(1).strip())}</summary>\n")
            stack += 1
        elif m and stack:
            out.append("\n</details>")
            stack -= 1
        else:
            out.append(line)
    return "\n".join(out)


def check_tables(md):
    problems, block = [], []
    for i, line in enumerate(md.splitlines() + [""], 1):
        if line.strip().startswith("|"):
            block.append((i, line))
            continue
        if len(block) >= 2:
            def cols(s):
                return len(re.split(r"(?<!\\)\|", s.strip().strip("|")))
            head = cols(block[0][1])
            for ln, row in block[1:]:
                if cols(row) != head:
                    problems.append(f"line {ln}: 表の列数 {cols(row)} が見出しの {head} と違う")
        block = []
    return problems


def to_html(md, title, mermaid_path):
    mdit = MarkdownIt("commonmark", {"html": True}).enable(["table", "strikethrough"])
    default_fence = mdit.renderer.rules.get("fence")

    def fence(tokens, idx, options, env):
        tok = tokens[idx]
        if tok.info.strip() == "mermaid":
            return f'<pre class="mermaid">{html.escape(tok.content)}</pre>\n'
        return default_fence(tokens, idx, options, env)

    mdit.renderer.rules["fence"] = fence
    body = mdit.render(preprocess(md))
    body = body.replace("<li>[ ] ", '<li class="task">☐ ').replace("<li>[x] ", '<li class="task">☑ ')

    def alert(m):
        kind = m.group(1).upper()
        color = ALERT_TYPES.get(kind, "#57606a")
        return (f'<blockquote class="alert" style="border-left-color:{color}">'
                f'<p class="alert-title" style="color:{color}">{kind.title()}</p><p>')
    body = re.sub(r"<blockquote>\s*<p>\[!(NOTE|TIP|IMPORTANT|WARNING|CAUTION)\]\s*", alert, body, flags=re.I)

    script = ""
    if mermaid_path:
        script = (f'<script src="file://{mermaid_path}"></script>'
                  '<script>window.__mermaidErrors=[];mermaid.initialize({startOnLoad:false,securityLevel:"loose"});'
                  'mermaid.parseError=(e)=>window.__mermaidErrors.push(String(e));'
                  'window.__done=mermaid.run({querySelector:".mermaid",suppressErrors:true})'
                  '.catch(e=>window.__mermaidErrors.push(String(e)));</script>')
    css = """
    body{font-family:-apple-system,"Hiragino Sans","Noto Sans CJK JP",sans-serif;max-width:860px;margin:24px auto;
         padding:0 20px;line-height:1.7;color:#1f2328;font-size:15px}
    h1,h2{border-bottom:1px solid #d0d7de;padding-bottom:.3em} table{border-collapse:collapse;margin:12px 0}
    th,td{border:1px solid #d0d7de;padding:6px 12px;vertical-align:top} th{background:#f6f8fa}
    blockquote{margin:12px 0;padding:4px 16px;border-left:4px solid #d0d7de;color:#57606a}
    blockquote.alert{color:#1f2328} .alert-title{font-weight:600;margin:4px 0}
    pre{background:#f6f8fa;padding:12px;overflow:auto} code{background:#f6f8fa;padding:1px 4px}
    details{border:1px solid #d0d7de;padding:6px 12px;margin:12px 0} li.task{list-style:none}
    """
    return (f"<!DOCTYPE html><html><head><meta charset='utf-8'><title>{html.escape(title)}</title>"
            f"<style>{css}</style></head><body>{body}{script}</body></html>")


# 事実の quote を描画後のページで探し、最も内側の要素（文・セル・リスト項目・図のラベル）と y 座標を返す
LOCATE_JS = """
(quotes) => {
  const norm = s => (s || '').replace(/\\s+/g, ' ').trim();
  const all = [...document.body.querySelectorAll('*')].filter(e => !['SCRIPT','STYLE'].includes(e.tagName));
  const unitSel = 'p,li,td,th,h1,h2,h3,h4,h5,h6,summary,pre,code,figcaption,text,foreignObject,span.nodeLabel,span.edgeLabel';
  return quotes.map(q => {
    const nq = norm(q);
    if (!nq) return null;
    const hits = all.filter(e => norm(e.textContent).includes(nq));
    const inner = hits.filter(e => ![...e.children].some(c => norm(c.textContent).includes(nq)));
    const el = inner[0] || hits[hits.length - 1];
    if (!el) return null;
    const unit = el.closest(unitSel) || el;
    if (!unit.dataset.unit) unit.dataset.unit = 'u' + Math.random().toString(36).slice(2, 8);
    const r = el.getBoundingClientRect();
    const body = norm(document.body.innerText);
    const occ = body.split(nq).length - 1;
    return {top: r.top + window.scrollY, unit: unit.dataset.unit, tag: unit.tagName.toLowerCase(), occurrences: occ};
  });
}
"""


def render(html_path, png_path, width, quotes):
    from playwright.sync_api import sync_playwright
    rep = {"mermaid_errors": [], "overflowing_elements": [], "mermaid_rendered": 0}
    with sync_playwright() as p:
        launch = {"headless": True}
        if shutil.which("google-chrome"):
            launch["channel"] = "chrome"
        browser = p.chromium.launch(**launch)
        page = browser.new_page(viewport={"width": width, "height": 800})
        page.goto(f"file://{html_path}")
        page.wait_for_timeout(300)
        if page.evaluate("typeof window.__done !== 'undefined'"):
            page.evaluate("window.__done")
            page.wait_for_timeout(300)
            errs = [e for e in page.evaluate("window.__mermaidErrors") if e and e != "[object Object]"]
            rep["mermaid_errors"] = list(dict.fromkeys(errs))
            rep["mermaid_rendered"] = page.evaluate("document.querySelectorAll('.mermaid svg').length")
            rep["mermaid_failed_diagrams"] = page.evaluate(
                "[...document.querySelectorAll('.mermaid')].map((e,i)=>[i+1,!e.querySelector('svg')||/Syntax error/i.test(e.textContent)])"
                ".filter(x=>x[1]).map(x=>x[0])")
        page.evaluate("document.querySelectorAll('details').forEach(d=>d.open=true)")
        rep["overflowing_elements"] = page.evaluate(
            "[...document.querySelectorAll('table,pre,svg,img')].filter(e=>e.getBoundingClientRect().right>document.body.getBoundingClientRect().right+24)"
            ".map(e=>e.tagName.toLowerCase()+': '+(e.textContent||'').trim().slice(0,40))")
        rep["page_height_px"] = page.evaluate("document.documentElement.scrollHeight")
        rep["visible_chars"] = page.evaluate("document.body.innerText.replace(/\\s+/g,'').length")
        rep["_located"] = page.evaluate(LOCATE_JS, quotes) if quotes else []
        page.screenshot(path=str(png_path), full_page=True)
        browser.close()
    return rep


def score_j(ledger, rep, viewport_h=800):
    facts = ledger.get("facts", [])
    questions = ledger.get("questions", [])
    loc = rep.pop("_located", [])
    present = {}
    not_found = []
    for f, l in zip(facts, loc):
        if l is None:
            not_found.append(f["id"])
        else:
            present[f["id"]] = {**f, **l}
    n = len(present)
    needed = {x for q in questions for x in q.get("needs", [])}
    R_present = [i for i in present if i in needed]

    F = sum(1 for f in present.values() if f.get("supported")) / n if n else 0.0
    answered = [q["id"] for q in questions if all(x in present for x in q.get("needs", []))]
    C = len(answered) / len(questions) if questions else 0.0
    unused = [i for i in present if i not in needed]
    P_rel = (n - len(unused)) / n if n else 0.0
    dups = [i for i, f in present.items() if f.get("dup_of")]
    U = len(dups) / n if n else 0.0

    per_unit = {}
    for i, f in present.items():
        per_unit.setdefault(f["unit"], []).append(i)
    counts = [len(v) for v in per_unit.values()] or [0]
    L_max = max(counts)
    L_median = statistics.median(counts)
    over = [v for v in per_unit.values() if len(v) > L_LIMIT]

    screens = max(rep.get("page_height_px", viewport_h) / viewport_h, 1.0)
    kchars = max(rep.get("visible_chars", 1) / 1000, 0.001)
    rho_screen = len(R_present) / screens
    rho_kchar = len(R_present) / kchars
    R_first = [i for i in R_present if present[i]["top"] < viewport_h]
    V = len(R_first) / len(needed) if needed else 0.0

    gates = {"F=1": F == 1.0, "C=1": C == 1.0}
    flags = []
    if not_found:
        flags.append(f"quote が文書に見つからない事実: {not_found}")
    ambiguous = [i for i, f in present.items() if f.get("occurrences", 1) > 1]
    if ambiguous:
        flags.append(f"quote が文書内で一意でない事実（位置が不確か。行ラベルなどを含めて一意にする）: {ambiguous}")
    if unused:
        flags.append(f"どの問いにも使われない事実（目的外の候補）: {unused}")
    if dups:
        flags.append(f"重複した事実: {dups}")
    if over:
        flags.append(f"1つの文・セルに事実が {L_LIMIT} を超えて集中: {over}")
    missing = sorted({x for q in questions for x in q.get("needs", []) if x not in present})
    if missing:
        flags.append(f"文書にない必要な事実: {missing}")
    return {
        "verdict": "pass" if all(gates.values()) else "fail",
        "gates": gates,
        "F": round(F, 3), "C": round(C, 3), "P_rel": round(P_rel, 3), "U": round(U, 3),
        "L": {"max": L_max, "median": L_median, "spike_ratio": round(L_max / L_median, 2) if L_median else None},
        "rho": {"needed_facts_per_screen": round(rho_screen, 2), "needed_facts_per_1k_chars": round(rho_kchar, 2)},
        "V": round(V, 3),
        "counts": {"facts_in_doc": n, "needed_facts": len(needed), "questions": len(questions),
                   "screens": round(screens, 2), "visible_chars": rep.get("visible_chars")},
        "flags": flags,
    }


def run_jplint(doc, waivers):
    script = Path(__file__).resolve().parent / "jplint.sh"
    res = {"ran": False, "counts": {}, "problems": []}
    if not script.exists():
        res["problems"].append(f"jplint.sh がない: {script}")
        return res
    env = dict(os.environ)
    env.setdefault("DOC_TYPE", "formal")
    proc = subprocess.run(["bash", str(script), "check", str(doc)], capture_output=True, text=True,
                          timeout=900, env=env)
    out = proc.stdout + "\n" + proc.stderr
    res["output_tail"] = out[-4000:]
    for name, marker in {"textlint": "=== textlint ===", "yomiyasu": "=== yomiyasu_lint",
                         "natural_japanese": "=== natural-japanese lint ==="}.items():
        if marker not in out:
            res["problems"].append(f"jplint の {name} が実行されていない")
    m = re.search(r"(\d+) problems?", out)
    res["counts"]["textlint"] = int(m.group(1)) if m else 0
    m = re.search(r"見直し候補: (\d+)件", out)
    if m:
        res["counts"]["yomiyasu"] = int(m.group(1))
    else:
        res["problems"].append("yomiyasu の結果を読めない")
    if "uv がないため省略" in out:
        res["counts"]["natural_japanese"] = "uv がないため省略"
    else:
        m = re.search(r"検出件数: (\d+)", out)
        if m:
            res["counts"]["natural_japanese"] = int(m.group(1))
        else:
            res["problems"].append("natural-japanese の結果を読めない")
    for tool, n in res["counts"].items():
        if isinstance(n, int):
            allowed = int((waivers.get(tool) or {}).get("count", 0))
            if n > allowed:
                res["problems"].append(f"jplint {tool}: 指摘 {n} 件（免除 {allowed} 件）")
    res["ran"] = not any("実行されていない" in p for p in res["problems"])
    return res


OPEN_PAT = re.compile(r"未決|未定|TBD|TODO|要確認|下書き|（仮）|\(仮\)|[：:]\s*-(?=\s|／|（|\(|$)")
META_PAT = re.compile(r"^(状態|決めた人|承認者?|確定日?|見直し|作成者|更新日|対象)\s*[：:]")


def check_closure(md, ledger):
    """閉じていない項目（未決・TBD・下書き・空欄の値など）を探す。台帳の open_items に閉じる条件があれば許す。"""
    declared = [o.get("text", "") for o in (ledger or {}).get("open_items", []) if o.get("text") and o.get("close_when")]
    problems, in_code = [], False
    for i, line in enumerate(md.splitlines(), 1):
        if line.strip().startswith("```"):
            in_code = not in_code
            continue
        if in_code or line.lstrip().startswith("<!--"):
            continue
        text = re.sub(r"\[[^\]]*\]\([^)]*\)", "", line)  # リンク先の題名は見ない
        for m in OPEN_PAT.finditer(text):
            if not any(d in line for d in declared):
                problems.append(f"line {i}: 閉じていない項目「{m.group(0).strip()}」。決めるか issue に移すか、台帳の open_items に閉じる条件を書く")
    return problems


def check_metadata(md):
    """文書の情報（状態・承認・見直し日など）が冒頭の1行以外に散らばっていないかを見る。"""
    lines = md.splitlines()
    first = next((i for i, l in enumerate(lines) if l.strip()), 0)
    problems = []
    for i, line in enumerate(lines):
        segs = [s.strip(" |*") for s in re.split(r"[／|]", line)]
        if i != first and any(META_PAT.match(s) for s in segs):
            problems.append(f"line {i + 1}: 文書の情報が冒頭の1行の外にある。冒頭の1行にまとめる")
    return problems


def main():
    ap = argparse.ArgumentParser()
    ap.add_argument("input")
    ap.add_argument("--ledger", default=None)
    ap.add_argument("--out-dir", default=None)
    ap.add_argument("--width", type=int, default=900)
    a = ap.parse_args()
    src = Path(a.input).resolve()
    out = Path(a.out_dir or src.parent / "preview").resolve()
    out.mkdir(parents=True, exist_ok=True)
    md = src.read_text(encoding="utf-8")
    ledger = json.loads(Path(a.ledger).read_text(encoding="utf-8")) if a.ledger else None
    quotes = [f.get("quote", "") for f in ledger.get("facts", [])] if ledger else []
    has_mermaid = "`" * 3 + "mermaid" in md
    mjs = mermaid_js() if has_mermaid else None
    html_path, png_path = out / f"{src.stem}.html", out / f"{src.stem}.png"
    html_path.write_text(to_html(md, src.stem, mjs), encoding="utf-8")
    report = {"html": str(html_path), "png": str(png_path), "table_problems": check_tables(md),
              "sha256": hashlib.sha256(src.read_bytes()).hexdigest()}
    if has_mermaid and not mjs:
        report["warning"] = "mermaid.min.js を取得できず、図は描画されていない"
    try:
        report.update(render(html_path, png_path, a.width, quotes))
        if ledger:
            report["J"] = score_j(ledger, report)
    except Exception as e:
        report["screenshot_error"] = f"{type(e).__name__}: {e}"
    report.pop("_located", None)
    report["jplint"] = run_jplint(src, (ledger or {}).get("lint_waivers", {}))
    report["closure_problems"] = check_closure(md, ledger)
    report["metadata_problems"] = check_metadata(md)

    reasons = []
    if not ledger:
        reasons.append("台帳がない（--ledger は必須）")
    j = report.get("J") or {}
    if ledger and j.get("verdict") != "pass":
        reasons.append(f"J のゲートを満たさない: {j.get('gates')}")
    reasons += [f"J flag: {f}" for f in j.get("flags", [])]
    for key in ("table_problems", "mermaid_errors", "overflowing_elements"):
        reasons += [f"{key}: {p}" for p in report.get(key) or []]
    for key in ("screenshot_error", "warning"):
        if report.get(key):
            reasons.append(f"{key}: {report[key]}")
    reasons += report["jplint"]["problems"]
    reasons += report["closure_problems"] + report["metadata_problems"]
    report["verdict"] = "pass" if not reasons else "fail"
    report["fail_reasons"] = reasons
    print(json.dumps(report, ensure_ascii=False, indent=2))
    raise SystemExit(0 if not reasons else 2)


if __name__ == "__main__":
    main()
````

## 付録: jplint.sh

初回だけ `~/.cache/jplint` に textlint（preset-ai-writing、preset-ja-technical-writing）と、yomiyasu、natural-japanese の検査スクリプトを取得する。どれもルールベースで、LLM を呼ばない。

````bash
#!/usr/bin/env bash
# 日本語の言い回しを機械的に検査する（LLMなし）。結果は見直し候補で、合否ではない。
#   検査:     bash jplint.sh check draft.md            （DOC_TYPE=formal などで文書の種類を指定）
#   意味確認: bash jplint.sh diff original.md revised.md
set -uo pipefail
CACHE="${JPLINT_CACHE:-$HOME/.cache/jplint}"
YOMI="$CACHE/vendor/yomiyasu/scripts"
NJ="$CACHE/vendor/natural-japanese/skills/natural-japanese/scripts"
DOC_TYPE="${DOC_TYPE:-article}"

setup() {
  [ -f "$CACHE/.ready" ] && return
  mkdir -p "$CACHE/vendor"
  (cd "$CACHE" && [ -f package.json ] || npm init -y >/dev/null) 2>/dev/null
  (cd "$CACHE" && npm install --silent --save-dev textlint \
     @textlint-ja/textlint-rule-preset-ai-writing textlint-rule-preset-ja-technical-writing) || exit 1
  [ -d "$CACHE/vendor/yomiyasu" ] || git clone -q --depth 1 https://github.com/nanaism/yomiyasu.git "$CACHE/vendor/yomiyasu"
  [ -d "$CACHE/vendor/natural-japanese" ] || git clone -q --depth 1 https://github.com/coji/natural-japanese.git "$CACHE/vendor/natural-japanese"
  # 文体は「混ざっていないか」だけを見る（である調を強制しない）
  cat > "$CACHE/.textlintrc.json" <<'JSON'
{
  "rules": {
    "@textlint-ja/preset-ai-writing": { "ai-tech-writing-guideline": { "severity": "info" } },
    "preset-ja-technical-writing": {
      "sentence-length": { "max": 100 },
      "max-comma": { "max": 4 },
      "ja-no-mixed-period": { "allowPeriodMarks": ["：", ":"] },
      "no-mix-dearu-desumasu": { "preferInHeader": "", "preferInBody": "", "preferInList": "", "strict": false }
    }
  }
}
JSON
  touch "$CACHE/.ready"
}

setup
args=("$@")
case "${args[0]:-}" in
  check)
    f="$(realpath "${args[1]}")"
    echo "=== textlint ==="
    (cd "$CACHE" && npx --no-install textlint --format compact "$f")
    echo; echo "=== yomiyasu_lint (doc-type=$DOC_TYPE) ==="
    (cd "$(dirname "$f")" && python3 -I "$YOMI/yomiyasu_lint.py" --doc-type "$DOC_TYPE" "$(basename "$f")")
    echo; echo "=== natural-japanese lint ==="
    if command -v uv >/dev/null; then uv run --quiet "$NJ/lint.py" "$f" --reading-load | sed '/=== 段落ごとの確認/,$d'
    else echo "uv がないため省略"; fi
    ;;
  diff)
    o="$(realpath "${args[1]}")"; r="$(realpath "${args[2]}")"
    # yomiyasu は作業フォルダの外を読まないので、元原稿の場所で実行し、推敷後は標準入力で渡す
    (cd "$(dirname "$o")" && python3 -I "$YOMI/yomiyasu_diff.py" "$(basename "$o")" - --fail-on=meaning-risk < "$r")
    ;;
  *) echo "usage: jplint.sh check FILE | diff ORIGINAL REVISED" >&2; exit 2 ;;
esac
````