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

### B2 以降 — TASKS.md 参照

## 発見したバグ・問題

| ID | 内容 | 影響 | 対処 |
| --- | --- | --- | --- |
| BUG-1 | `spec_kit.py` が import ゼロのデッドスタンダード（自称「make_spec_*.py から import する共通部品」） | 将来のエージェントが「標準がある」と誤認して import を試みる／あるいは気づかず別ヘルパを再発明する | 実装表に「未配線・現状使わない」と明記。配線 or 削除はオーナー判断待ち |
| BUG-2 | `data/short_*.json` の根拠ゲート（`check_short_evidence.py`）が CI 未接続。pre-commit は `shorts/**/result.json` のみ | 新規 solo short が claims ゲートなしでコミット・描画され得る | B1 で CI 接続 |
| BUG-3 | `upload_newlot.py` が `yt_api` を `importlib.util.spec_from_file_location` で迂回ロード | 他スクリプトと作法が違い、モジュール解決の再発明を誘発 | B2 で `sys.path` 方式に修正 |

## 前後比較表（随時更新）

| 概念 | Before | After | 止める仕組み | 目に見える変化 |
| --- | --- | --- | --- | --- |
| 長尺パイプライン | vp.py + nj_*/gm_*/hn_* の45本が混在 | vp.py が正本、他は凍結（表に明記） | entropy_check.py（新規 nj_/gm_/hn_* を ERROR） | なし（既存ファイルは残す） |
| Shorts spec 生成 | solo_spec.build / 独自 J() / 旧 gen_* が混在 | solo_spec.build（旧 solo）か shorts-standard（新標準）が正本 | entropy_check.py（WARN）＋表 | なし |
| spec_kit | 誰も使わない「標準」 | 未配線と明記、判断待ち | — | なし |
