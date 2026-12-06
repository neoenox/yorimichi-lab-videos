# 2026-12-07（月）作業タイムスケジュール

作成時刻: 2026-12-07 08:00 JST（Tokyo Standard Time）

## 前提（作成時点の実状態）

- オープン PR: 0件（#61〜#65 はすべて squash マージ済み）
- ワーキングツリー: クリーン（`assets/longest_river/` は生成中で未追跡）
- 実行中: `scripts/freevideo_batch.py assets/longest_river/fv/prompts.json assets/longest_river/fv`（5クリップ、背景ジョブ）
- 未レンダリング: `longest_river`（brief / result / short_spec は ready・validate PASS）
- レンダリング済み: `fuji_height` 46.4秒 / `everest_height` 40.1秒 / `winter_sun_distance` 42.2秒（いずれもローカル `out/` のみ、`.gitignore` 対象）

※ 時刻は JST。freevideo の完了時刻は実測ではなく、直近の5クリップ生成が約42分だったことからの見積り。

| 時刻 | 作業 | 成果物・確認点 |
|---|---|---|
| 08:00–08:50 | longest_river 背景動画生成（バックグラウンド継続） | 5本の mp4。`ALL OK` を確認 |
| 08:05–08:45 | 並行: レンダリング用 data spec の下準備 | `pron.json`（`{}`）、`short_spec.json` の scene 数・claim 対応を確認 |
| 08:50–08:55 | 生成クリップ検証 | `Get-ChildItem assets/longest_river/fv -Filter *.mp4` で5本、`ffprobe` で再生長を確認 |
| 08:55–09:00 | data spec 作成と静的検査 | `assets/longest_river/fv/prompts.json` と `data/short_longest_river.json` を追加。`bg-check` / `check_short_evidence.py` が PASS |
| 09:00–09:05 | レンダリング | `uv run python scripts/make_short2.py longest_river`（所要 約2〜3分） |
| 09:05–09:10 | 出力検証 | `out/short_longest_river.mp4` の再生長が30〜45秒、`.srt` / `.kana.txt` / `.description.md` が生成されていること |
| 09:10–09:25 | コミット → push → PR 作成 → CI | ブランチ `shorts/longest-river-render`。CI 6件すべて pass を確認 |
| 09:25–09:30 | PR squash マージ・main 反映確認 | オープン PR 0件、ワーキングツリー クリーン |
| 09:30–10:00 | レンダリング4本の実再生レビュー | 映像の動き、全編音声、字幕同期を目視・試聴。確認できた範囲／未確認範囲を分離して記録 |
| 10:00–10:20 | ノウハウの文書化・コミット | `docs/SHORTS_PRODUCTION_NOTES.md` に実測値・コマンド・失敗症状と対処を追記し、`docs/KNOWHOW.md` の索引を更新 |
| 10:20–10:40 | 次回題材の下調べ（任意） | 一次資料を開いて verified_facts を先に固める。資料が足りなければ制作を止める |

## 注意事項

- freevideo が `FAILED` になった場合は、再生成を優先しレンダリングは後ろにずらす（無理に静止画背景へ逃がさない）。
- `result.json` の `duration_sec` と実際の VOICEVOX 読み上げ時間は一致しないことがある（`everest_height` は38秒指定・実47.4秒→短縮済み）。レンダリング後は必ず ffprobe で実時間を確認する。
- 実再生レビューが終わるまで「投稿可能」とは宣言しない。
