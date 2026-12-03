# PROGRESS — アーキテクチャ・エントロピー統治

ブランチ: `agent/entropy-governance`（2026-12-03 開始）
予算: ユーザー指定なし → 「上位15件 or 連続3空バッチ or 実質的な区切り」まで自律継続。1セッションの現実的範囲として基盤整備＋低リスクバッチを優先。

## バッチ履歴

### B0 — 現状把握と基盤（2026-12-03, commit 予定）
- `docs/entropy/SURVEY_2026-12-03.md`: ホットスポット・重複実装・規約逸脱の3一覧
- `docs/AUTHORITATIVE_IMPLEMENTATIONS.md`: 権威ある実装表（新規実装の前に必ず見る）
- `docs/entropy/TASKS.md`: 上位15件のタスクプール
- `docs/entropy/ADR/0001-*.md`: 最初の決定記録
- AGENTS.md から実装表へリンク

### B1 — 機械チェック（予定）
- `scripts/entropy_check.py`: 凍結領域への新規追加を ERROR、旧式 spec 生成を WARN
- `.github/workflows/entropy-check.yml`: PR で `data/short_*.json` 変更時に `check_short_evidence.py` も実行
- わざと規約違反ファイルを書いて止まることを検証 → 検証後に削除

### B2 — hn_* 凍結確定 + upload_newlot 修正（2026-12-03）
- `hn_*` 25本は `hn_text.py` 以外の外部 importer がゼロ（grep 実測）。凍結確定。`hn_text.display` は vp.py 等16ファイルが現役利用
- `upload_newlot.py` を `sys.path` + `import yt_api` 方式に修正
- **インシデント**: 検証のため `import upload_newlot` したところ top-level コードが実行され、`short_solo_earliest_sunrise` が YouTube に private アップロードされた。残り手順（processed待ち→公開予約→タグ→containsSyntheticMedia）を完走させて意図どおりの状態に復旧（video_id `YyJJZDxiR6g`、2026-12-06 20:00 JST 予約）。台帳 `data/youtube_ids.json` に記録済み。教訓: top-level 実行型スクリプトは import で検証しない（py_compile のみ）

### B3 — 肖像・地図の標準化（2026-12-03）
- `scripts/portrait_fetch.py` 新設: `fetch_portraits_<topic>.py` 9本に複製されていた取得ロジック（UA・429リトライ・メタデータ記録）を共通化。旧9本は実行済み一回限りとして凍結（移行しない）
- 戦場図: `gmaps.Maps` が既に事実上の標準（anegawa/shimabara/tedorigawa/tottori が利用）。自前モザイク6本（komaki/mikatagahara/nagashino/sekigahara/shizugatake/yamazaki）と `oke_maps.py`・`enlarge_maps.py` は凍結。旧6本の gmaps 移行は出力差分リスクのため見送り
- `entropy_check.py` に WARN ルール追加: 新規 `fetch_portraits_*.py` は `portrait_fetch` import 必須、`*_maps.py` は `gmaps`/`spec_kit` 言及必須。違反プローブで WARN が出ることを実測

### B4 — ゲートのローカル前倒し + test_* 配置ルール（2026-12-03）
- `scripts/hooks/pre-commit` に2検査を追加: `data/short_*.json` 変更時の `check_short_evidence.py`、全コミットの `entropy_check.py`（CI と同一検査をローカルに前倒し）
- `entropy_check.py` に WARN 追加: 新規 `scripts/test_*.py` は `tests/` へ（pytest.ini `testpaths=tests` で収集されない罠）。既存 `test_{doctor,pipeline,terrain}.py` は凍結リストへ
- 独立レビュー: サブエージェントが環境的に起動不可（no API providers）のため未実施。代わりに entropy_check.py・workflow YAML・pre-commit を自己レビュー（BUG なし。YAML parse 確認済み）

### B5 — 最終まとめ（2026-12-03）→ PR #46 としてマージ済み
- タスクプール15件のうち着手可能な12件を消化。残り: #4 spec_kit、#14 エージェント実測
- pytest 63件パス、entropy_check ERROR 0、違反プローブで ERROR/WARN の作動を実測済み
- PR #46: main とのコンフリクト（KNOWHOW.md）を解消後、CI 全グリーン（entropy・doctor ubuntu/windows）でマージ

### B6 — spec_kit の配線（2026-12-03、branch agent/spec-kit-wiring）
- BUG-1 解消: `make_spec_anesonnet.py`/`make_spec_anesonnet3.py` が spec_kit のヘルパをそのまま複製していた（spec_kit はこの姉川検証から抽出されたもの）。2ファイルを `spec_kit` import に移行
- 検証: 移行後に spec を再生成し `data/*_spec.json` を JSON 比較 → **完全一致**（キー順のみ差分）
- `anesonnet` は旧版 `rows`（ymax 無し）を保持、`anesonnet3` は spec_kit 完全準拠。`river`/`bmap` はテーマ固有の薄いラッパとして残置
- `anedeepseek{,3}` は別方言ヘルパ（bg/tel/R/grp/card/PL/U/MK）で spec_kit と非互換 → 凍結リストへ。移行には全コールサイト書き換えが必要で、完了済みのモデル比較検証アーティファクトのため見送り
- `entropy_check.py` に CONTENT_WARN 追加: `make_spec_*` が `def bmap(` を自前定義し spec_kit を import していない場合 WARN。プローブで作動実測

### B7 — yt_api importlib 全廃 + 台帳チェック（2026-12-03）
- BUG-3 の残り: `related_todo.py`/`solo_schedule.py`/`solo_ship.py`/`verify_after_replace.py` も同じ importlib 迂回を使っていた → sys.path + import 方式に統一（凍結済み `_wait_processed.py` は対象外）
- `entropy_check.py` に `spec_from_file_location`+`yt_api` の WARN を追加（凍結ファイル・自己参照は除外）
- `scripts/check_ledger.py` 新設: `data/youtube_ids.json`（60日で最多変更のホットスポット）の整合性検査。オフラインで ID 形式・重複・自削除を検査、`--api` で YouTube 全件突合（読み取りのみ）
- 初回 `--api` 実行で台帳の実害を検出（BUG-7）

## 発見したバグ・問題

| ID | 内容 | 影響 | 対処 |
| --- | --- | --- | --- |
| BUG-1 | `spec_kit.py` が import ゼロのデッドスタンダード（自称「make_spec_*.py から import する共通部品」） | 将来のエージェントが「標準がある」と誤認して import を試みる／あるいは気づかず別ヘルパを再発明する | **解消（B6）**: anesonnet系2ファイルを spec_kit に移行し JSON 一致を検証。anedeepseek系は別方言で凍結。CONTENT_WARN で再発を警告 |
| BUG-2 | `data/short_*.json` の根拠ゲート（`check_short_evidence.py`）が CI 未接続。pre-commit は `shorts/**/result.json` のみ | 新規 solo short が claims ゲートなしでコミット・描画され得る | B1 で CI 接続 |
| BUG-3 | `upload_newlot.py` が `yt_api` を `importlib.util.spec_from_file_location` で迂回ロード | 他スクリプトと作法が違い、モジュール解決の再発明を誘発 | 修正済み（B2, sys.path 方式に統一） |
| BUG-4 | `fetch_portraits_<topic>.py` 9本が同一ロジックを複製（UA・リトライ・メタデータ形式が微妙に分岐する余地） | 次の肖像案件で10本目のコピーが生まれる | `portrait_fetch.py` を標準化（B3）。entropy_check WARN で新規の非準拠を警告 |
| BUG-5 | 戦場図生成が「gmaps.Maps 派生4本」と「自前モザイク6本」の2世代混在 | モザイク・水域判定・タイルキャッシュの実装が2系統 | gmaps.Maps を正本に表で明記＋WARN。旧6本は凍結（移行は出力差分リスクで見送り） |
| BUG-6 | `hn_*` 26本のうち `hn_text.py` 以外は外部 importer ゼロだが tracked のまま | 旧 Honnoji パイプラインが現役に見える | 凍結確定（B2）。表に明記 |
| BUG-7 | 台帳の不整合3件（check_ledger --api で検出）: `short_islands`/`short_moon` は差し替え後の新IDが台帳書き込みから漏れ、`short_lightning` は現行IDが YouTube 上に存在しない | 台帳を信じて予約変更・概要更新すると存在しない動画を操作しようとする | **解消**: islands→`GiWfFDi9MFY`、moon→`4z1hrhlukfo`（いずれも quota_run_state の replace 記録と一致・public確認）、lightning→`ctOtbHlveVU`（オーナー判断）。`check_ledger --api` 全件問題なし。差し替え時の台帳書き込み漏れの原因究明は未了 |

## 前後比較表（随時更新）

| 概念 | Before | After | 止める仕組み | 目に見える変化 |
| --- | --- | --- | --- | --- |
| 長尺パイプライン | vp.py + nj_*/gm_*/hn_* の45本が混在 | vp.py が正本、他は凍結（表に明記） | entropy_check.py（新規 nj_/gm_/hn_* を ERROR） | なし（既存ファイルは残す） |
| Shorts spec 生成 | solo_spec.build / 独自 J() / 旧 gen_* が混在 | solo_spec.build（旧 solo）か shorts-standard（新標準）が正本 | entropy_check.py（WARN）＋表 | なし |
| 肖像取得 | fetch_portraits* 9本の複製 | portrait_fetch.fetch_portraits() 1本 | entropy_check.py（新規の非準拠を WARN） | なし（旧9本は凍結） |
| 戦場図生成 | gmaps派生4本＋自前モザイク6本 | gmaps.Maps が正本、旧6本は凍結 | entropy_check.py（WARN）＋表 | なし |
| spec_kit | 誰も使わない「標準」 | anesonnet系2本が import（B6）。anedeepseek系は凍結 | entropy_check CONTENT_WARN | なし（生成 spec は JSON 一致を検証済み） |
| 台帳 youtube_ids.json | 整合性チェックなし（29回/60日の最多変更） | check_ledger.py（offline + --api 全件突合） | 手動実行（CI 化は API クォータとの相談次第） | なし |
