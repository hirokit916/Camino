# サイトの自動生成スクリプト（_build）

科目別ガイド（`/subjects/`）のページを更新するスクリプトをまとめたフォルダです。
このフォルダはサイトには公開されません（`.vercelignore` で除外）。

## いちばん大事なルール

- **公開中のHTMLが正本**です。スクリプトは、各ページの「自分が担当する部分」だけを書き換えます。
- 科目ページを更新したあとは、必ずこの1行を実行します。

```
python3 _build/run.py
```

- 何度実行しても、変更がなければ何も変わりません（冪等）。
- 変更が出るかどうかだけ確かめたいときは、`python3 _build/run.py --check` を使います。0 page(s) would change と出れば、公開中のページとスクリプトが一致しています。

## 実行の順番（run.py が自動で守ります）

| 順番 | スクリプト | 担当する部分 |
|---|---|---|
| 1 | `apsci/ap_content.py` | AP理系の「学ぶ内容」（単元と出題比率の表） |
| 2 | `apsci/subj_content.py` | IB・MYP・IGCSE・A Level・Lower Secondaryの「学ぶ内容」 |
| 3 | `univreq/subj_majors.py` | 「大学の学部で求められる度合い」のグラフ |
| 4 | `apjp/build_apjp.py` | AP 日本語と日本文化のページ全体 |
| 5 | `econ/build_econ.py` | AP ミクロ経済・マクロ経済のページ全体 |
| 6 | `psych/build_psych.py` | AP 心理学のページ全体 |
| 7 | `math/build_math.py` | AP 微積分AB・BC、プレカルキュラスのページ全体 |

4〜7のページは専用のビルダーが持っているため、1の処理は自動でスキップされます。

## 内容を変えたいとき

| 変えたいもの | 編集するファイル |
|---|---|
| AP日本語の文章（他のAIで直した和訳など） | `apjp/edits.json`（`apjp/export_text.py` で書き出し → 編集 → 取り込み） |
| AP日本語の採点基準（英語原文と和訳） | `apjp/rubric_en.py` |
| 経済の単元・例題の採点基準・コツ | `econ/econ_data.py` |
| 心理学の単元・採点基準・コツ | `psych/psych_data.py` |
| 微積分・プレカルキュラスの単元・指示語・コツ | `math/math_data.py` |
| AP理系の単元と出題比率 | `apsci/ap_content.py` の `UNITS` |
| 大学の学部の必須科目データ | `univreq/` のデータ（`uk_data*.py` など） |

編集したら `python3 _build/run.py` を実行し、`git diff` で確認してからアップロードします。

## サービスページ（2026年12月に追加した3ページ）

`/services/english/`（英語指導・英会話）、`/services/international-school-admissions/`（インター受験対策）、`/services/admissions-consultation/`（インター受験相談）は `services/new_pages.py` が作ります。文章や料金はこのファイルを編集して `python3 _build/services/new_pages.py` を実行します（この3ページだけを作り直し、sitemap.xml にも追加します）。

## 使ってはいけないもの

- `subj/build_subjects.py` と `subj/build_services.py` は、ページを一から作り直す古い生成スクリプトです。
  実行すると、その後HTMLに直接加えた修正（料金表、プランカード、文章の修正など）が消えます。
  誤って実行しないよう、`--force` を付けないと動かないようにしています。新しい科目ページを作るときだけ使い、そのあと必ず `run.py` を実行します。

## 公式資料の版

| 科目 | 資料 |
|---|---|
| AP 日本語と日本文化 | Course and Exam Description（Effective Fall 2026） |
| AP ミクロ経済・マクロ経済 | Course and Exam Description（Effective Fall 2026） |
| AP 心理学 | Course and Exam Description（Effective Fall 2025） |
| AP 微積分AB・BC | Course and Exam Description（2027年5月の試験形式を反映した版） |
| AP プレカルキュラス | Course and Exam Description（2027年5月の試験形式を反映した版） |
| AP理系の単元と出題比率 | AP Central / AP Students の各科目ページ（2026-27年度） |

PDFそのものは著作権の都合でこのフォルダに入れていません。

## Camino English（/english/）

社会人向けオンライン英会話のサイトです。子ども向けのページとは分けて運営し、互いにリンクしません。
ページはすべて `english/build.py` から生成します（このフォルダと同じく公開されません）。

| 変えたいもの | 編集するファイル |
|---|---|
| 文章・料金・よくある質問・規約 | `english/build.py` |
| 見た目 | `../english/assets/style.css`（公開フォルダ側） |
| フォームの動き（日付の選択・送信先） | `../english/assets/site.js`（祝日の一覧もここ） |
| アイコン | `english/icons.py` を編集し、`python3 _build/english/icons.py` を実行 |

編集したら、リポジトリの直下で次の1行を実行します。`sitemap.xml` の /english/ の行も一緒に更新されます。

```
python3 _build/english/build.py
```

- 文末の「。」は自動で外れます（文と文のあいだの「。」は残ります）。見出しの `|` は改行してよい位置です。
- 写真は `english/assets/img/` にあります。いまの写真はデザイン案の画像から切り出した仮のものです。同じファイル名で上書きすれば差し替わります（build.py の実行は不要）。
  - `hero.jpg` トップの写真（縦横ほぼ1:1、左と下は自動でぼかして背景になじませます）
  - `still.jpg` レッスン内容ページの花瓶と本　`note.jpg` 練習の一例のノート　`desk.jpg` 各ページ下の無料カウンセリング欄の机
  - `leaf-a.jpg` 各ページ見出し右上の葉　`leaf-b.jpg` トップの講師紹介右下の葉
- 波の模様は `english/assets/img/silk.svg` です。
- 祝日の一覧（`site.js` の `HOLI`）は2027年末までです。2028年分は2027年中に追加します。

`/services/international-school/`（インター生・帰国子女の家庭教師）は廃止しました。旧URLは vercel.json でトップの料金（/#plan-tutor）へ転送し、各ページのリンクも /#plan-tutor に向けています。`build_services.py` を `--force` で動かすとこのページが復活するので注意してください。

`/services/`（サービス一覧）も廃止しました。トップの料金（/#fees）へ転送し、サブナビの「すべて」と各ページのリンクも /#fees に向けています。パンくずは「Camino › ページ名」の2段です。
