# タスクプール（アーキテクチャ・エントロピー統治）

スコア = ホットスポット度 × 実装数 × 歪み ÷ リスク（大きい順）。
正本の実装表は `docs/AUTHORITATIVE_IMPLEMENTATIONS.md`。進捗は `PROGRESS.md`、決定は `ADR/`。

| # | タスク | 状態 | バッチ |
| --- | --- | --- | --- |
| 1 | 権威ある実装表の作成 + AGENTS.md からのリンク | done (2026-12-03) | B0 |
| 2 | `entropy_check.py` 新設: 凍結領域（`_`始まり・`*_before_*`・`nj_/gm_/hn_*`）への新規追加を CI で ERROR。違反コードで実際に止まることを検証 | done (2026-12-03) | B1 |
| 3 | `data/short_*.json` の根拠ゲートを CI に接続（PR で変更されたファイルに `check_short_evidence.py` を実行） | done (2026-12-03) | B1 |
| 4 | `spec_kit.py` の扱い決定 → `make_spec_anesonnet{,3}.py` を移行（生成 spec が JSON 一致であることを検証）。`anedeepseek*` は別方言で凍結。spec_kit は現役化 | done (2026-12-03) | B6 |
| 5 | `hn_*` 残り25本の凍結確認 → import 実測で `hn_text.py` 以外の外部 importer ゼロを確認。凍結確定 | done (2026-12-03) | B2 |
| 6 | `upload_newlot.py` の importlib 迂回を `sys.path` 方式に修正 | done (2026-12-03) | B2 |
| 7 | `fetch_portraits_*` 9本 → 共通部品 `scripts/portrait_fetch.py` を新設（旧9本は実行済み一回限りとして凍結・移行しない）。entropy_check に WARN 追加 | done (2026-12-03) | B3 |
| 8 | `*_maps.py` → 既に `gmaps.Maps` が事実上の標準（4本が利用）。自前モザイク6本＋oke_maps は凍結。entropy_check に WARN 追加。旧6本の gmaps 移行は出力差分リスクがあり見送り（記録） | done (2026-12-03) | B3 |
| 9 | 旧式 spec 生成（`gen_solo_shorts*.py` 独自 `J()` 等）を entropy_check で WARN 化（新規ファイルが solo_spec/shorts-standard を使わない場合） | done (2026-12-03) | B4 |
| 10 | `scripts/test_*.py` 3本 → pytest 対象外であることを確認。新規 `scripts/test_*.py` は WARN 化、既存3本は凍結リストへ | done (2026-12-03) | B4 |
| 11 | 一回限りオーケストレーション群（finish_*/rebuild_*/replace_*）を凍結リストに明記済み。今後同種が必要なら「日付つき使い捨て」として `_` 接頭辞か docs に手順化するルールを明文化 | done（表に記載） | B0 |
| 12 | `make_short.py`/`make_short2.py` の層構造は正当（基底/汎用）。記録のみ・変更なし | done（記録） | B0 |
| 13 | 実装が2つで歪みなしのもの（pack_short vs make_upload_pack 等、用途が別）は記録のみ | done（記録） | B0 |
| 14 | エージェント実測: サブエージェント起動が環境的に不可（no API providers）のため未実施。代替確認: AGENTS.md が always-on ルールとして注入され権威表へのリンクを冒頭に配置済み。次回セッションで再試行要 | blocked-env | — |
| 15 | 前後比較表・発見バグ一覧の最終まとめ（PROGRESS.md に集約） | done (2026-12-03) | 最終 |
| 16 | `yt_api` の importlib 迂回を残り4本も sys.path 方式に統一 + entropy_check に WARN 追加 | done (2026-12-03) | B7 |
| 17 | `check_ledger.py` 新設（台帳の offline + `--api` 全件突合）。初回実行で BUG-7 を検出 | done (2026-12-03) | B7 |
| 18 | BUG-7 の台帳データ修正: islands/moon は replace 記録と一致する新IDに、lightning はオーナー判断で fv2 版に修正。`check_ledger --api` 全件問題なし | done (2026-12-03) | — |
| 19 | `vp.py` のテスト穴: `tests/` に spec→still の軽量テストを追加（vp.py は60日で13回変更のホットスポットだが pytest 対象のテストなし） | deferred | 2026-12-07: オーナー優先度が低いため保留。vp.py は長尺描画のホットスポットで、spec->still の軽量テストを tests/ に追加する。 |
| 20 | 一回限りオーケストレーション群（finish_*/rebuild_*/replace_*・_chain_* 等約20本）の棚卸し | done (2026-12-03): 全件が 2026-10-21〜11-04 の日付つき一回限りで、対象作業は台帳・マーカー（short_cta_done.json 等）と整合。再実行しない。凍結済み | — |
| 21 | detour-lab `build_dark_sky.py` の確認 | done (2026-12-03): 別リポジトリで shorts_pipeline 移行済み・entropy phase3 成果物コミット済み。対象外 | — |

| 22 | 残骸ブランチの棚卸し: main 未到達 33本を削除し、内容を持つ2本は `archive/*` タグで保存 | done (2026-12-09) | — |
## 確認待ち（人が決めるもの）

- ~~`spec_kit.py` の削除可否~~ → 解決（B6 で anesonnet系に配線済み。anedeepseek系は凍結）
- ~~BUG-7~~ → 解消（2026-12-03）。残課題: 差し替え時に台帳書き込みが失われた原因の究明（replace_short 経路で cmd_upload の台帳更新が別書き込みに上書きされた可能性）と、旧版 `DvZPhYeA8hQ`（lightning・現在 public）の扱い
- ~~`hn_*` を凍結してよいか~~ → **凍結を維持（2026-12-09）**。外部 importer は `hn_text.py` のみで、新しい本能寺の変の Short は `solo` 標準（`data/short_*.json` + `make_short2.py`）で作る。`hn_*` は履歴として残す
- ~~`fetch_portraits_*` / `*_maps.py` の共通層新設~~ → **解決（2026-12-09）**。共通部品は既に存在する（`scripts/portrait_fetch.py` の `fetch_portraits()`、`scripts/gmaps.py` の `Maps`）。新規はこの2つを使い、旧9本・旧6本は雛形にしない（`entropy_check` の WARN が検知する）
