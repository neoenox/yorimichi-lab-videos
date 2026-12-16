# 動画作成フロー初回適用チェックリスト（2026-12-16）

AGENTS.md の「動画作成フロー（9工程）」を実行手順に落としたもの。各工程の完了証跡（ファイル・出力）を残すこと。

## 1. テーマ制定

- [ ] `python scripts/shorts_standard.py new <slug> --topic "題材"` で brief を作成
- [ ] source_urls は実際に開いて確認したものだけを書く。verified_facts は確認できた事実だけ
- [ ] `brief-check` が通る（証跡: コマンド出力）

## 2. 台本作成

- [ ] `shorts/<slug>/result.json` を作成（30〜45秒・5〜7シーン・caption1要素・hook_cardなし）
- [ ] `check` が ERROR 無し（WARNは内容を確認して判断し、残す理由を記録）
- [ ] 出典の原文照合が済むまで status は needs_review。needs_research が空でないものは ready にしない

## 3. 台本レビュー

- [ ] ready の JSON を `to-spec` で変換し、`data/short_<slug>.json` を用意する
- [ ] `python scripts/script_review.py <slug>` を Python312 で実行する（.venvにはplaywrightが無い。自動化Chromeプロファイルを使用するため、同じプロファイルのChromeは閉じる）
- [ ] ChatGPTとGeminiの両方の返答を確認し、重大度「高」は原則修正する。中・低の不採用理由を `data/studio_notes.md` に残す（証跡: out/review_chatgpt_<slug>.md、out/review_google_<slug>.md）

## 4. 生成プロンプト作成

- [ ] docs/research/FLOW_PROMPTS.md に対応する節を追記する
- [ ] 各プロンプトに「人物・手・文字・ロゴ・現代物を出さない」「動きは1カット1つ」「実在の人物・場所を再現しない」旨を入れる
- [ ] シーンごとの尺（秒）をプロンプトと対応させる

## 5. プロンプトレビュー

- [ ] プロンプト集をChatGPTとGeminiに確認依頼する（禁止要素の混入、実在の再現、文字の生成リスク、シーンとの対応）
- [ ] 実施方法（貼付方法）と結果・修正内容を制作ノートに残す（専用スクリプトは無いため手作業）

## 6. Google Flowで生成

- [ ] Chrome拡張のOpenCode browser（tools.browse.*）で flow.google.com を操作する。生成前にアカウント詳細で残クレジットを確認する（360pは1秒1クレジットと実測。不足する場合は別アカウントへ切り替える）
- [ ] プロジェクトの動画デフォルト設定を9:16にする。プロンプトには設定（360p・縦型9:16・長さ・音声なし）を明記して送信する
- [ ] 承認カードは最新のものだけを承認する（履歴に残る旧カードを押さない）。コスト表示が想定（秒数×1クレジット）を超える場合は承認しない
- [ ] ダウンロードはエディタの「メディアをダウンロード」→「360p 元のサイズ」。保存先は assets/<slug>/video/clip<N>.mp4 とし、ffprobeで寸法と尺を確認する（証跡: ffprobe出力、消費クレジットを制作ノートに記録）

## 7. 動画結合・編集

- [ ] spec組み込み: shorts側specを正として、`head`（問いだけ）・`vid`（全シーン別）・`src_small`（出典）・`claim_ids`・`credit`（Flow等の表記）を設定し、data側へコピーする（各ファイルを個別にpatchすると旧台本が残る）
- [ ] `bg-check` と根拠検査（check_short_evidence.py）が通る
- [ ] VOICEVOXを起動する: `tools/voicevox/windows-cpu/run.exe --host 127.0.0.1 --port 50021 --cpu_num_threads 4`（未起動だと接続拒否で描画が止まる）
- [ ] `python scripts/make_short2.py <slug>` で描画し、ffprobe・全編デコード・代表フレーム・kana出力で確認する（証跡: 出力ファイルと確認結果）

## 8. 動画レビュー（Gemini）

- [ ] 描画後にGeminiへ動画を添付してレビューする。手段は `scripts/gemini_review_cdp.py`（CDP自動化プロファイル）か、OpenCode browserへのアップロード。アップロードサイズの制約がある場合は圧縮版（540x960等）を使い、その旨を記録に残す
- [ ] 指摘の採用・不採用と理由を制作ノートに残す。台本に直す指摘は工程2に戻って修正し、再描画する

## 9. 公開判定

- [ ] 公開判定の材料を揃える: check/bg-check/根拠検査のPASS、出典の原文照合、レビュー対応、音声の確認状態（聴取したか、kana確認のみか）
- [ ] 未確認範囲が残る場合は公開可否を保留して報告する（生成・デコードの成功だけで公開可能と宣言しない）
- [ ] `scripts/pack_short.py <slug> --tags=...` でパックを作り（半角カンマで区切る）、`yt_api.py upload <pack> --dry` で検証してからアップロードする（非公開・字幕付き）
- [ ] 公開予約は `cmd_schedule` 相当の処理でAI生成開示（containsSyntheticMedia）を有効化し、概要欄にもAI生成の明記とクレジットを入れる
- [ ] 読み戻しで publishAt・privacyStatus・タイトル・概要欄の開示文を確認する（証跡: API応答）