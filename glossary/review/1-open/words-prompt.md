この指示書は dante-glossary/words-prompt.md です (パスは ~/docs/hypercomplex/ からの相対パス)。

dante-glossary/words.tsv は、ダンテ『神曲』(イタリア語) の語彙集の草稿です。1 行が 1 語 (4,882 行) で、同じ語について 2 つのモデルが付けた英語の語義が並んでいます。reference を正しいものとして、draft の語義が実質的に誤っている行を見つけてください。誤りとした行だけを別のモデルで作り直します。

列:
- id: 通し番号。
- name, class: 見出し語 (イタリア語) と品詞。
- verses: その語が出る詩行 (最大 4 か所、「 / 」区切り)。ほかの箇所にも出ることがある。[ ] の中は底本の異同についての注で、詩行ではない。
- draft: 判定する語義。複数あるときは (1) (2) … で分けてある。
- reference: 正しいとみなす語義。形式は同じ。
- verdict: 空欄。ok か wrong を書く。
- reason: 空欄。wrong のときだけ、理由を日本語で短く書く。ok なら空のままにする。

wrong とするもの:
- draft に、その語にない意味がある。別の語や同綴りの別語と取り違えている場合を含む。
- 名詞・動詞などの品詞に合わない意味になっている。
- reference にあって draft にない意味のうち、それがないと verses のどれかの詩行を読み誤る、または意味が取れないもの。
- 固有の人や物を指す語で、別の人や物にしている、または事実に反する説明をしている。

ok とするもの:
- 言い換え、類語の多少、語順や詳しさの違い。
- 語義の分け方や並べ方の違い。
- reference にある意味が draft になくても、draft の語義から詩行の意味が無理なく取れるもの (比喩的な用法や、狭い限定など)。
- reference にない意味が draft にあっても、その語の意味として正しいもの。

例:
| name | draft | reference | verdict | 理由 |
| :--- | :--- | :--- | :--- | :--- |
| nostro | our, ours | our | ok | |
| vita | life | (1) life, existence (2) way of life, conduct (3) vital principle, life force | ok | どれも life で読める |
| cominciare | to begin | to begin, start | ok | |
| Euripilo | a trojan hero | Eurypylus, Greek seer at Aulis | wrong | ギリシアの占者で、トロイア人ではない |

迷ったときは、draft の語義だけを見た読者が詩行を読み誤るなら wrong、そうでなければ ok とします。

書き込み方:
- dante-glossary/words.tsv の verdict と reason の列だけを書き換える。ほかの列、1 行目の見出し、行の順序と数は変えない。タブ、改行、引用符による囲みを入れない。
- スクリプトの規則で機械的に決めず、1 行ずつ読んで決める。ファイルへの書き込みにスクリプトを使うのはよい。
- ファイル全体を一度に読まず、数百行ずつ読んで決め、そのつど書き込む。どの行まで済んだかを報告する。
- 最初から最後まで同じ丁寧さと同じ基準で判定する。大半は ok になる見込みだが、読まずに ok としない。
- 終わったら、ok と wrong の件数と、迷った行の id を報告する。
