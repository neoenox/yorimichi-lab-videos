# エージェント共通指示

動画制作の共通規範は `E:\yt-shorts-kit\docs\VIDEO_PRODUCTION_STANDARD.md` を正本とする。このプロジェクトの固有ルール（この文書・`docs/VIDEO_CREATION_PRECHECK.md`・`shorts-standard/`）を優先する。

## 標準実装は `docs/AUTHORITATIVE_IMPLEMENTATIONS.md` を先に引く

新しいスクリプト・パイプライン・spec 生成を書く前に、[`docs/AUTHORITATIVE_IMPLEMENTATIONS.md`](docs/AUTHORITATIVE_IMPLEMENTATIONS.md)（何をするときにどれを使うかの権威表）を確認してください。標準があるのに別実装を書くのは規約違反で、`scripts/entropy_check.py`（CI: `entropy-check.yml`）が凍結領域への新規追加を止めます。凍結の一覧・統治の進捗・未決事項は `docs/entropy/`（PROGRESS.md・TASKS.md・ADR/）にあります。

## 動画制作の事前確認は必須

動画を新規作成・作り直し・編集・合成・レンダリングする場合、または動画用のシーン、素材、台本同期、字幕、音声を制作する場合は、**作業を始める前に** `docs/VIDEO_CREATION_PRECHECK.md` を全文読んでください。全文を読めない場合は動画制作に着手せず、その理由を報告してください。動画専用の作業を別エージェントへ委任するときは、そのエージェント自身にも同じ文書を作業開始前に読ませてください。親エージェントが読んだだけでは代わりになりません。

最初の進捗報告で、事前確認を済ませたことと、今回適用する制作上の要点を一言で示してください。確認票と依頼内容に違いがあるときは、ユーザーの指示を優先し、変更する点を説明してください。

動画の生成・デコードに成功しただけで、視聴品質や投稿可能を宣言しないでください。映像の動き、全編の音声、字幕同期など、実際に確認した範囲と未確認の範囲を分けて報告してください。

## Shorts は制作標準（shorts-standard/）に従う

YouTube Shorts を新規作成・改訂するときは、作業前に `shorts-standard/README.md` と `shorts-standard/PROMPT.md` を全文読んでください。`shorts-standard/output.schema.json` が納品形式、`shorts-standard/validate.py` が形式検査です。**この標準のルールを勝手に緩めないでください。** 緩和が必要だと判断したら、変更せずに理由を報告してユーザーの判断を仰ぎます。

> 2026-11-04 のオーナー判断で **v1.1** に改訂済み: `claims.source_type` に `ai_assistant` を許す（AI アシスタントの回答を根拠にしてよい）。詳細は `shorts-standard/CHANGELOG.md`。`primary` は従来どおり一次資料の URL が必要。
> 2026-12-02 のオーナー判断で **v1.2** に改訂済み: **背景は動画のみ**（静止画の背景は禁止）。静止画を使ってよいのは説明のためのフリップ（前景の資料・図・模式図）だけ。レンダラ用 spec は `python scripts/shorts_standard.py bg-check data/short_<slug>.json` で検査する（`end: true` と `flip: true` は対象外）。詳細は `shorts-standard/CHANGELOG.md`。

手順:

1. `python scripts/shorts_standard.py new <slug> --topic "題材"` で `shorts/<slug>/brief.yaml` を作る。
2. brief の `source_urls` は実際に開いて確認した URL だけを書き、`verified_facts` には確認できた事実だけを書く。推測で埋めない。
3. `python scripts/shorts_standard.py brief-check shorts/<slug>/brief.yaml` を通す。
4. `PROMPT.md` の指示に従い、`shorts/<slug>/result.json` を作る（JSON のみ。疑問→結論の方向性→理由・根拠→結論回収、30〜45秒、5〜7シーン）。
5. `python scripts/shorts_standard.py check shorts/<slug>/result.json` が ERROR 無しになるまで直す（WARN は内容を確認して判断）。
6. 出典の原文照合が済むまで `status` は `needs_review`。未確認の事項は `needs_research` に書く。`needs_research` が空でない JSON は `ready` にできない。
7. `ready` の JSON だけを `python scripts/shorts_standard.py to-spec ...` でレンダラ用 spec に変換する。`needs_review` は変換されない（試作が必要なら、その旨と未確認範囲を報告する）。
8. 根拠資料が足りない題材は制作を止め、何の資料が必要かを報告する。確認していない数字・発言・因果関係を台本に書かない。
9. 既存の動画・台本・素材・レンダラ（`scripts/make_short2.py` など）を勝手に削除・上書きしない。試作は別名で作る。

CI（`.github/workflows/shorts-standard.yml`）が `shorts/**/result.json` を検査し、`tests/test_shorts_standard.py` が標準ルールの緩和を検知します。

動画作成フロー（9工程、2026-12-16制定）:

**すべてのAIレビューは厳しめにやる**（2026-12-17 オーナー指示）。AIが「公開可」と出してもそのまま受け取らず、低重大度の指摘も原文・実フレームで照合し、根拠を超えた表現を actively 探す。指摘の採用・不採用は理由付きで記録する。詳細は `docs/SHORTS_PRODUCTION_NOTES.md` の「AIレビューは厳しめに」節。

**AIレビュー（両AIの同意）が通ったら、基本的に公開してよい**（2026-12-17 オーナー指示）。例外は、事実・出典の原文照合が未完了のとき、AIが未確認の範囲を指摘してそれが未解消のとき、または公開設定（予約枠・開示）に未確認が残るとき。連続視聴・全編実聴などの人の確認は推奨として別途記録し、未実施を「実施済み」とは書かない。

1. **テーマ制定**: 上記手順1〜3のとおり brief を作り、出典URLを実際に開いて確認し、brief-check を通す。
2. **台本作成**: 上記手順4〜6のとおり `result.json` を作り、check を通して原文照合まで済ませる。
3. **台本レビュー**: `ready` の JSON を to-spec で変換した後の `data/short_<slug>.json` に対して `python scripts/script_review.py <slug>`（Python312で実行。`.venv` には playwright が無い）を実行し、ChatGPT と Gemini の両レビューを受ける。**両AIの判定が揃うまで繰り返す**（片方が要修正なら直して再依頼。双方が公開可、または残りの指摘が本プロジェクトの固定基準と矛盾する場合（例: 結論カードの追加）だけ、理由を記録して終了）。重大度「高」は原則修正し、中・低の不採用理由は `data/studio_notes.md` に残す（詳細は事前確認票の同名節）。
4. **生成プロンプト作成**: `docs/research/FLOW_PROMPTS.md` に対応する節を追記する。人物・手・文字・ロゴ・現代物を出さず、1カット1つのカメラ運動にし、実在の人物・場所を再現しない（イメージであることを明記）。
5. **プロンプトレビュー**: 作成したプロンプト集を ChatGPT と Gemini に確認依頼する。禁止要素の混入、実在の再現、文字の生成リスク、シーンとの対応を見る。**レビューは生成前の必須工程**で、**両AIの同意が取れるまで繰り返す**（片方が要修正なら直して再依頼）。指摘は「重大度」ごとに原文（プロンプト）と照合して採否を決める。実施方法と採否の理由は制作ノート（`data/studio_notes.md`）に、最終プロンプトは `docs/research/FLOW_PROMPTS.md` の該当節に記録する（専用スクリプトは未整備。台本は `scripts/script_review.py`、プロンプトは AI のレビュー画面へ直接送る）。
6. **Google Flowで生成**: Chrome拡張の OpenCode browser（`tools.browse.*`、ログイン済みの実Chrome）で flow.google.com を操作する。生成前にクレジット残高と単価（360pは1秒1クレジットと実測）を確認し、9:16・場面尺どおりに生成する。承認カードは最新のものだけを承認する。設定と消費クレジットを制作ノートに記録する。
7. **動画結合・編集**: spec に `vid`・`src_small`・`claim_ids` を組み込み（shorts側specを正として data 側へコピーする）、bg-check と根拠検査を通してから、VOICEVOX（`tools/voicevox/windows-cpu/run.exe`）を起動し `python scripts/make_short2.py <slug>` で描画する。ffprobe・全編デコード・代表フレーム・kana出力で確認する。
8. **作成動画をGeminiにレビュー**: 描画後に Gemini へ動画を添付してレビューする（`scripts/gemini_review_cdp.py`、または OpenCode browser へのアップロード）。指摘の採用・不採用と理由を制作ノートに残す。**図・テロップの見切れや重なり（上部ヘッダー帯 y<330、字幕帯 y>1300 への掛かり、見出しと表の重なり）も必ず観点に入れる**。
9. **公開判定**: チェック全PASS・出典の原文照合済み・レビュー対応済み・音声の確認や未確認範囲を明示したうえで公開可否を判定する。未確認範囲が残る場合は判定を保留して報告する。アップロードと予約は `scripts/yt_api.py`（非公開→schedule）で行い、AI生成開示（`containsSyntheticMedia`）と概要欄の明記を行う。

## ノウハウは必ず git に残す

制作・検証で分かったことは、**その場で文書に書いてコミット**してください。チャットや記憶に残さない。

- **入口**: [`docs/KNOWHOW.md`](docs/KNOWHOW.md)（何がどこに書いてあるかの索引。まずこれを更新する）
- 追記先: `docs/SHORTS_PRODUCTION_NOTES.md`（Shorts の実測ノウハウ）、`docs/SHORTS_STANDARD_INTEGRATION.md`（標準との統合・差分）、`docs/VIDEO_PRODUCTION_RUNBOOK.md`（長尺の手順）
- 書く内容: 実際に試して分かった制約、失敗した症状と原因と対処、使ったコマンド、出典URLと利用条件、確認した範囲と未確認の範囲
- 書かない内容: 推測、未検証の数値、再現できない手順
- コマンドや切り出し比率などは、後から同じ結果を再現できる粒度で書く（例: IIIF の URL 形式、画像の切り出し比率、ffprobe の確認項目）
- 知見が増えたら、次に作業するエージェントが最初に読む文書（この AGENTS.md・上記2文書）から辿れるようにする
