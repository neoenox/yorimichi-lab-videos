# 実行計画: 次の4本（12/15〜12/18）

決定（順番・尺・枠・判定基準）は [`NEXT4_PLAN_20261209.md`](NEXT4_PLAN_20261209.md)。この文書は**作業手順と時間・ゲート**。
題材 #1〜#4 は `TOPICS_20261215.md` で一次資料の当たりを付け、数字は 2026-12-09 に確認済み（✅）。

## 0. 前提の実測（2026-12-09 11:20 時点）

| 前提 | 状態 |
|---|---|
| ComfyUI（FreeVideo 背景生成） | `127.0.0.1:8188` **起動中**（`bash scripts/fv_clips.sh` が無ければ起動する） |
| VOICEVOX | **停止中** → `tools/voicevox/windows-cpu/run.exe --host 127.0.0.1 --port 50021 --cpu_num_threads 4` を先に起動 |
| 空き容量 | E: 366GB |
| 背景生成の速度 | 1クリップ約9分（`fv_clips.sh` のコメント、メモリ不足で失敗しやすい） |
| Python | 描画・検査は `.venv\Scripts\python.exe`、Playwright 系のみ Python312 |

## 1. 1本あたりの工程（#1 を例に）

| # | 工程 | 成果物 | ゲート |
|---|---|---|---|
| P1 | brief | `shorts/<slug>/brief.yaml` | `shorts_standard.py brief-check` が ERROR 0。`source_urls` は実際に開いた URL のみ、`verified_facts` は原文の文を写す |
| P2 | 台本 | `shorts/<slug>/result.json` | `shorts_standard.py check` が ERROR 0（30〜45秒・5〜7シーン・冒頭3秒に問い＋数字・末尾CTAなし） |
| P3 | 根拠と背景 | `data/short_<slug>.json`（`to-spec` で生成） | `check_short_evidence.py` OK、`bg-check` OK（**全シーンが `scenes[].vid` の動画背景**。図は `flip: true` のみ） |
| P4 | 背景生成 | `assets/<slug>/video/clipN.mp4` ×5 | 5本すべて mp4 が揃う（`ALL OK`） |
| P5 | 描画 | `out/short_<slug>.mp4` + `_subtitles.srt` + `_description.md` | 尺が設計±1秒、1080x1920、音声ストリームあり |
| P6 | 検証 | 代表フレーム6枚＋ffprobe | 文字のはみ出し・重なり無し、字幕帯と図の干渉無し。**全編の実聴は不可（未実施と明記）** |
| P7 | 投稿 | `upload/short_<slug>/` → private アップロード → 予約 | `pack_short.py` → `yt_api.py upload` → `schedule <id> "2026-12-15 20:00"`。予約は `videos.list` で読み直す |
| P8 | 記録 | docs 追記・コミット・PR | `entropy_check` ERROR 0、PR をマージ |

## 2. 4本の割り当て

| slug | 題材 | 尺 | 公開 | 主な数字（要原文照合） |
|---|---|---|---|---|
| `population_2026` | 日本の人口は1億2千万人を切った？ | 45s | 12/15 20:00 | 1億2243万人（2026-11-01 概算）、前年同月比 53万人減 |
| `age65_share_2026` | 65歳以上は日本の何割？ | 42s | 12/16 20:00 | 29.5%（3615万5千人）、75歳以上 17.5% |
| `typhoon_names_140` | 台風の名前はいくつある？ | 38s | 12/17 20:00 | 140個、日本由来 10個 |
| `typhoon_count_25` | 台風は1年に何個できる？ | 35s | 12/18 20:00 | 25.1個（1991〜2020 平年値） |

## 3. 時間の見積り（1本）

| 工程 | 見積り |
|---|---|
| P1 brief（原文照合込み） | 20〜30分 |
| P2 台本 + P3 spec | 30〜40分 |
| P4 背景 5クリップ（9分/本） | **45〜60分**（律速。失敗時は1本ずつ再実行） |
| P5 描画 + P6 検証 | 20〜30分 |
| P7 投稿・予約 + P8 記録 | 20分 |
| **合計** | **約2.5〜3時間/本** |

4本で 10〜12時間。**今日中に4本は無理**なので、#1 を完成させて型を固め、#2〜#4 は同じ手順で回す。

## 4. リスクと対処

| リスク | 対処 |
|---|---|
| FreeVideo がメモリ不足で落ちる | `fv_clips.sh` は VOICEVOX/Chrome を止めてから実行（コメントに明記）。失敗したクリップだけ `freevideo_batch.py` で作り直す |
| 背景が5本揃わない | 尺を削ってシーンを5つに固定（#1 は5シーン設計）。6シーン必要な題材は避ける |
| VOICEVOX の起動忘れ | 描画前に `curl 127.0.0.1:50021/version` を確認 |
| 数字を推測で書く | brief の `verified_facts` に**原文の文**を写せないなら、その題材は作らない（`needs_research` 行き） |
| 冒頭に予測を書く | 「〜になる」「〜を切る日が来る」は出典が無ければ書かない（N4 で却下済み） |
| 48時間値が取れない | 公開から48時間後に Studio のエクスポートを取る。取れなければ「取れなかった」と記録（推測で埋めない） |

## 5. 完了条件

- 4本それぞれ: `check` / `check_short_evidence` / `bg-check` が通り、フレーム目視を済ませ、12:00 ではなく **20:00 に予約済み**
- 各本の `data/studio_notes.md` に「確認した範囲／未確認（実聴など）」を分けて記録
- 48時間後に N5 の基準（継続≥30% かつ 平均視聴率≥55% = 勝ち）で判定し、結果を docs に追記
