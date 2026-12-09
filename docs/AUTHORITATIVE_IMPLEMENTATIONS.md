# 権威ある実装表（何をするときにどれを使うか）

エントロピー統治の正本。**新しい実装を書く前に、まずこの表で既存の標準を探すこと。**
標準があるのに別実装を書くのは規約違反で、`scripts/entropy_check.py`（CI: `entropy-check.yml`）が機械的に止める。

更新日: 2026-12-03（初版。根拠は `docs/entropy/SURVEY_2026-12-03.md`）

## 動画・Shorts の制作

| やりたいこと | 標準（これを使う） | 旧・使わないもの |
| --- | --- | --- |
| 長尺 explainer を作る | `scripts/vp.py <slug> story|kana|audio|bgm|build|desc|thumb|pack`。入力は `data/<slug>_spec.json` と `docs/themes/<theme>/09_script_v2.md`。手順は `docs/VIDEO_PIPELINE_VP.md`・`docs/VIDEO_PRODUCTION_RUNBOOK.md` | `nj_*`・`gm_*`・`hn_*` の per-video パイプライン（vp.py が置き換え済み・凍結）。`hn_text.py` だけは vp.py が使う現役ライブラリ |
| spec（画面定義）を書く | `scripts/make_spec_<slug>.py`。文番号→時刻の remap・画面調整・背景差込は `scripts/spec_common.py` の `finalize()` に集約。戦闘地図（battle_map）を使う spec は `scripts/spec_kit.py` の `Maps`/`bgi`/`tel`/`rows`/`rtel`/`note`/`place`/`unit`/`river` を import して使う（`make_spec_anesonnet*.py` が実例） | spec を各所で手組みしない。`anedeepseek*` 系の別方言ヘルパは旧式（凍結） |
| 戦闘地図・地図素材 | 新規は `scripts/gmaps.py` の `Maps`（`gmaps.Maps('<slug>', {view: {...}})` → `build()`/`norm()`）。spec 側の座標は各 maps の `norm()` か `spec_kit` の `Maps`。既存の自前実装 `komaki/mikatagahara/nagashino/sekigahara/shizugatake/yamazaki_maps.py` は旧式（凍結）。`oke_maps.py` は独自拡張のまま | 画素を手で打たない。`*_before_pop.py` 等のスナップショット複製 |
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
| 台帳（`data/youtube_ids.json`）の整合性 | `scripts/check_ledger.py`（既定はオフライン検査。`--api` で YouTube 全件突合・読み取りのみ。`privacy` 欄はアップロード時点の記録で公開後は更新しない設計） | `check_published.py` は公開予約の個別確認用 |
| 計測台帳（尺・再生・48時間の継続率） | `scripts/yt_api.py stats --csv data/short_ledger.csv`（API で自動取得し、手入力列は保持）、`due48`（48時間値の記入待ち）、`audit`（非公開動画の分類）。手順と列の意味は [`SHORT_METRICS_LEDGER.md`](SHORT_METRICS_LEDGER.md) | `collect_stats.py` は `out/codex/browser_uploads.txt` 依存で 2026-10 以降更新が止まっている |
| 「視聴を継続」の取り込み（Studio エクスポート） | `scripts/studio_export.py <zip> --apply`（`表データ.csv` を video_id で突合し `studio_retention` を書く） | Analytics API には無い指標。`retention_48h`（48時間値）とは別列 |
| 平均視聴率（Analytics API） | `scripts/yt_analytics.py`（`auth` / `whoami` / `retention <video_id>` / `backfill --apply`。**`avg_view_48h` だけを埋める**。スコープは `yt-analytics.readonly`） | **「視聴を継続（Stayed to watch）」は API に存在しない**ので `retention_48h` は Studio の画面で人が入れる |

## 素材生成

| やりたいこと | 標準 | 旧・使わないもの |
| --- | --- | --- |
| 背景動画（Shorts） | FreeVideo: `scripts/freevideo_api.py`（投入・取得）+ `scripts/freevideo_batch.py`（一括）+ `scripts/watch_freevideo.py`（*.jobs.json を監視し完了 mp4 を `--out` へ自動配置。既存は `old/` へ退避） | bsk 経由・ChatGPT 動画は非推奨 |
| 背景静止画・図 | `scripts/gen_image_cdp.py`（ChatGPT を CDP+Playwright で操作） | bsk の `chatgpt_image.py` は不安定・非推奨 |
| Studio の公開設定・字幕 | `scripts/studio_cdp.py`（CDP+Playwright、チャンネルID検証つき） | bsk はクリックが弾かれる |
| 肖像（Wikimedia Commons） | `scripts/portrait_fetch.py` の `fetch_portraits(items, out_json)`（UA 明記・429 リトライ・メタデータを `data/portraits*.json` に記録・1000px縮小） | `fetch_portraits_<topic>.py` 9本は旧式の実例として凍結（新規は portrait_fetch を使う） |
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
- `scripts/fetch_portraits*.py`（9本。`portrait_fetch.py` が正本）
- 自前モザイクの `*_maps.py` 6本（`komaki/mikatagahara/nagashino/sekigahara/shizugatake/yamazaki`。`gmaps.Maps` が正本）と `enlarge_maps.py`（spec 一括変換の一回限り）

## 未決（オーナー判断待ち。`docs/entropy/TASKS.md` 参照）

- ~~`scripts/spec_kit.py`~~ → **解決（2026-12-03）**: `make_spec_anesonnet.py`/`make_spec_anesonnet3.py` を spec_kit に移行し、生成 spec が従来と同一であることを JSON 比較で確認。`anedeepseek*` 系は別方言のため凍結。
- `data/short_*.json` の根拠ゲート（`check_short_evidence.py`）は PR #46 で CI・pre-commit に接続済み。
