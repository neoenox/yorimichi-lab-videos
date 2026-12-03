# 権威ある実装表（何をするときにどれを使うか）

エントロピー統治の正本。**新しい実装を書く前に、まずこの表で既存の標準を探すこと。**
標準があるのに別実装を書くのは規約違反で、`scripts/entropy_check.py`（CI: `entropy-check.yml`）が機械的に止める。

更新日: 2026-12-03（初版。根拠は `docs/entropy/SURVEY_2026-12-03.md`）

## 動画・Shorts の制作

| やりたいこと | 標準（これを使う） | 旧・使わないもの |
| --- | --- | --- |
| 長尺 explainer を作る | `scripts/vp.py <slug> story|kana|audio|bgm|build|desc|thumb|pack`。入力は `data/<slug>_spec.json` と `docs/themes/<theme>/09_script_v2.md`。手順は `docs/VIDEO_PIPELINE_VP.md`・`docs/VIDEO_PRODUCTION_RUNBOOK.md` | `nj_*`・`gm_*`・`hn_*` の per-video パイプライン（vp.py が置き換え済み・凍結）。`hn_text.py` だけは vp.py が使う現役ライブラリ |
| spec（画面定義）を書く | `scripts/make_spec_<slug>.py`。文番号→時刻の remap・画面調整・背景差込は `scripts/spec_common.py` の `finalize()` に集約 | spec を各所で手組みしない。`spec_kit.py` は**未配線のため現状使わない**（下記「未決」） |
| 戦闘地図・地図素材 | `scripts/<topic>_maps.py`（GSI 陰影起伏図ベース）。座標は地図を作った式から取る（`oke_maps.map_at` 方式）。画素を手で打たない | `*_before_pop.py` 等のスナップショット複製 |
| Shorts（制作標準 v1.2 準拠） | `shorts-standard/` → `scripts/shorts_standard.py`（brief-check / check / to-spec / bg-check）→ `scripts/make_short2.py` で描画 | `data/short_*.json` の旧形式で標準準拠を主張しない |
| Shorts（旧 solo 形式・長尺派生） | `data/short_<slug>.json` + `scripts/make_short2.py` で描画。spec 生成は `scripts/solo_spec.py` の `build()`（2026-11-08〜の標準） | `gen_solo_shorts*.py`・`gen_short_specs*.py` 等の独自 `J()` は旧式（凍結。新規は solo_spec.build か shorts-standard を使う） |
| Short の根拠ゲート | `data/short_*.json` → `scripts/check_short_evidence.py`。`shorts/*/result.json` → `scripts/shorts_standard.py check` | ゲートを通さずに `to-spec`・描画しない |
| Short の投稿パック | `scripts/pack_short.py <slug> [<long_pack>\|--tags=]` | — |
| 台本の日本語 lint | `scripts/vp.py <slug> lint`（実体は `scripts/script_lint.py`） | — |

## YouTube / 投稿

| やりたいこと | 標準 | 旧・使わないもの |
| --- | --- | --- |
| アップロード・公開予約・一覧・削除 | `scripts/yt_api.py`（**常に private**。公開は人が Studio か `scripts/studio_cdp.py publish`） | 公開を API で行わない |
| 概要欄・タグ・再生リストの一括整備 | `scripts/yt_bulk.py`（yt_api を import して使う） | — |
| 投稿パックの組立 | 長尺: `scripts/make_upload_pack.py`、Short: `scripts/pack_short.py` | — |
| 投稿済み判定・ローカル整理 | `scripts/cleanup_posted_media.py`（題名照合。`cleanup_uploaded.py` は台帳キー一致のみで取りこぼす） | — |
| 認証・チャンネル確認 | `scripts/yt_api.py whoami` / `auth`。channel ID は `yt_api.py` の `CHANNEL_ID` が正本 | — |

## 素材生成

| やりたいこと | 標準 | 旧・使わないもの |
| --- | --- | --- |
| 背景動画（Shorts） | FreeVideo: `scripts/freevideo_api.py` + `scripts/freevideo_batch.py` | bsk 経由・ChatGPT 動画は非推奨 |
| 背景静止画・図 | `scripts/gen_image_cdp.py`（ChatGPT を CDP+Playwright で操作） | bsk の `chatgpt_image.py` は不安定・非推奨 |
| Studio の公開設定・字幕 | `scripts/studio_cdp.py`（CDP+Playwright、チャンネルID検証つき） | bsk はクリックが弾かれる |
| 肖像（Wikimedia Commons） | `scripts/fetch_portraits.py` の型（UA 明記・メタデータを `data/portraits*.json` に記録・429 リトライ）。per-topic 版 `fetch_portraits_<topic>.py` は既存分のみ有効、新規は共通化を検討 | — |
| 読み・カナ確認 | `scripts/vp.py <slug> kana` → `scripts/codex_kana.py` | — |
| 動画レビュー | このチャット内のフレーム・kana・spec 照合（KNOWHOW 2026-11-30）。Google AI への動画アップロードは bsk で不可 → `scripts/gemini_review_cdp.py` | — |

## 検査・CI

| やりたいこと | 標準 |
| --- | --- |
| 形式・規約の機械検査 | `scripts/shorts_standard.py check`（CI: `shorts-standard.yml`）、`scripts/check_short_evidence.py`、`scripts/entropy_check.py`（CI: `entropy-check.yml`） |
| 環境診断 | `scripts/doctor.py` |

## 凍結済み（新規ファイルを作らない）

`entropy_check.py` が CI で止める。既存ファイルは履歴として残すが、**新しい要件でこれらを雛形にしない**。

- `scripts/nj_*.py`・`scripts/gm_*.py`（19本。vp.py が置き換え済み）
- `scripts/hn_*.py` のうち `hn_text.py` 以外（Honnoji 専用パイプライン。`hn_text.display` は vp.py が現役利用）
- `scripts/_*.py`・`scripts/_*.sh`（26本の使い捨て。`_queue/_regen/_schedule` は既に gitignore 済み）
- `scripts/*_before_*.py`（16本のスナップショット。戻したいときは git の履歴を使う）
- `scripts/gen_solo_shorts*.py`・`gen_short_specs*.py`・`build_solo_sunset_v*.py` 等の旧式 spec 生成・版違いの使い捨て
- `scripts/finish_*.py`・`scripts/rebuild_*.py`・`scripts/upload_newlot.py`・`scripts/replace_*.py` 等の日付つき一回限りのオーケストレーション

## 未決（オーナー判断待ち。`docs/entropy/TASKS.md` 参照）

- `scripts/spec_kit.py`: 戦闘地図 spec の共通キットを自称するが **import 実績ゼロ**。配線するか削除するか。
- `data/short_*.json` の根拠ゲート（`check_short_evidence.py`）は現状 CI 未接続。新規 `data/short_*.json` がゲートなしでコミットできる。
