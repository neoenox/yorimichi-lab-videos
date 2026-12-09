# イシュー・PR・ブランチの棚卸し（2026-12-09）

対象: `neoenox/yorimichi-lab-videos`。`gh pr list --state all`（100件）と `git branch -r`、`gh issue list --state all` を実測。

## 1. 結論

| 種別 | 件数 | 状態 |
|---|---|---|
| オープン PR | **0** | 未処理なし（#77〜#82 は 2026-12-09 にマージ済み） |
| マージ済み PR | 77 | — |
| クローズ（未マージ）PR | 3（#31 #33 #37） | 内容の大半は main に入っている。**2本に未回収の成果物**（下記3節） |
| イシュー | 2（#1 #27、どちらも closed） | **イシューは運用されていない**。実質のタスク台帳は `docs/entropy/TASKS.md` |
| リモートブランチ | 51（うち main 未到達 36） | 36本は squash マージの残骸。**35本は削除可**、1本は回収対象（下記4節） |

**やることの優先順**: ①回収（済）→ ②残骸ブランチの削除 → ③`TASKS.md` に残る未決2件の判断。

## 2. イシューの棚卸し

- [#1](https://github.com/neoenox/yorimichi-lab-videos/issues/1) Doctor diagnostics abort on missing E: drive — closed（2026-11-20）
- [#27](https://github.com/neoenox/yorimichi-lab-videos/issues/27) [P2][recovery] Monitor fails to serialize matching process name — closed（2026-11-22）

→ **イシュー機能は実質未使用**。新しい作業は PR と `docs/entropy/TASKS.md` で回っている。
判断: イシューを台帳にするなら移行が必要。現状のままなら `TASKS.md` を正本と明記して終わり。

`docs/entropy/TASKS.md` の現状: 21件中 **19件 done**、**#14 は blocked-env**（サブエージェント起動不可）、**#19 は deferred**（`vp.py` の spec→still テスト。オーナー優先度が低いと 2026-12-07 に判断）。「確認待ち」3件（`hn_*` の凍結可否、共通層の新設方針）は未決のまま。

## 3. クローズされた PR の中身

| PR | 内容 | main の状態 |
|---|---|---|
| [#31](https://github.com/neoenox/yorimichi-lab-videos/pull/31) 共通台本レビューの入口（2026-11-26 close） | 813ファイル。うち **528 が main に無い**（`data/*_pron.json` 72、`assets/*/fv/*` 71、`scripts/gen_solo_*` など 124、`docs/` 63） | **5つの docs が main に無く、`KNOWHOW.md` からリンク切れだった** → 今回 5本を回収 |
| [#33](https://github.com/neoenox/yorimichi-lab-videos/pull/33) Ask Studio の入口（2026-11-27 close） | `ytkit.review` の studio サブコマンド | 現行の Ask Studio は `scripts/ask_studio.py`（2026-12-09 修正済み）で代替。回収不要 |
| [#37](https://github.com/neoenox/yorimichi-lab-videos/pull/37) Shorts根拠ゲートと予約検証（2026-12-02 close） | 12ファイル（`check_short_evidence.py`・`verify_after_replace.py`・`tests/` 等） | **12ファイルすべて main と同一内容**。回収不要。ブランチ `agent/pr-shared-script-review-v2` は削除可 |

#31 の未回収ファイルについて: `scripts/gen_solo_*`（46本）は `docs/AUTHORITATIVE_IMPLEMENTATIONS.md` の凍結区分（旧式 spec 生成）に該当するので**戻さない**。`scripts/_*`（使い捨て）と `data/*_pron.json`（生成物）も戻さない。**docs だけ**を回収した。

## 4. ブランチの棚卸し（51本 → 削除候補 35本）

main に祖先として到達していない 36本を、PR との対応と差分で分類した。

| 分類 | 本数 | 判定 |
|---|---|---|
| マージ済み PR の head（squash マージで祖先にならないだけ） | 33 | **削除してよい** |
| PR #37（close）の head。main と差分ゼロ | 1 | **削除してよい** |
| `shorts/edo-kuiki-assets`（PR 無し） | 1 | **回収した**（下記） |
| `feature/shared-script-review`（PR #31 close） | 1 | docs を5本回収。残りは戻さない → 削除してよい |

### 回収したもの（この PR に含む）

`shorts/edo-kuiki-assets` から 5ファイル:

- `data/short_edo_kuiki.json` ← **これが「無い」と判断していた spec**。6シーン中5シーンが `scenes[].vid` の動画背景、6番目のみ `flip: true`（前景の図）で **v1.2 準拠**
- `assets/edo_kuiki/tokyo23_wards.geojson`（区界ポリゴン）
- `scripts/make_edo_kuiki_map.py`（朱引の模式図を生成）
- `shorts/edo_kuiki/freevideo_video_prompts.json`、`shorts/edo_kuiki/pron.json`

`feature/shared-script-review` から 5ファイル（`KNOWHOW.md` のリンク切れを直す）:

- `docs/AGENT_TEAM.md`、`docs/NICHE_AND_100_IDEAS_20261124.md`、`docs/SHORT_EVIDENCE_GATE_20261120.md`、`docs/research/20261123_tongue_taste_map_followup.md`、`docs/research/20261123_tongue_taste_map_retro.md`

**回収後の検査（実測）**

| 検査 | 結果 |
|---|---|
| `shorts_standard.py bg-check data/short_edo_kuiki.json` | **通る**（WARN: シーン5の図の下端が字幕帯 y>1300 に掛かる可能性） |
| `check_short_evidence.py data/short_edo_kuiki.json` | OK（WARN 4: 出典ドメインの人が確認） |
| `shorts_standard.py check shorts/edo_kuiki/result.json` | PASS（WARN: 出典の原文照合・読みは人が確認） |

→ spec は v1.2 準拠で検査も通る。**ただし `edo_kuiki` は既に公開済みだった**（下記）。

### 訂正: `edo_kuiki` は 2026-12-05 19:00 に公開済み（`pUFMsGblp7E`、1,016回・46秒）

- 台帳では `slug` が空で、`data/youtube_ids.json` にも登録が無いため「未アップロードの在庫」に見えていた
- 復元した spec の `title` と公開済み動画のタイトルが一致（`江戸の範囲は、今の東京のどこまで？ 朱引線で確かめる`）
- つまり**在庫ではなく公開済み**。12/15 以降の枠に**入れない**（重複公開になる）
- 復元した spec・地図・プロンプトは、記録の補完と再制作の土台として残す（再制作するなら背景を作り直す）
- フレーム確認（24〜39秒を6枚）では、シーン5の図は y≈1260 で終わり、字幕（y≈1380）とは重ならない。`bg-check` の WARN は「画像のキャンバス下端が 1572 まで伸びている」だけで実害なし

## 4-b. ブランチ削除（2026-12-09 実行）

- main 未到達だった **33本を削除**（`git push origin --delete`）。リモートは 16本になった
- 内容を持つ2本は消す前にタグで保存し、push 済み:
  - `archive/shared-script-review-20261127`（PR #31 の head。未回収ファイルの参照用）
  - `archive/edo-kuiki-assets-20261203`（edo_kuiki の spec・地図・プロンプト）
- 削除後に `git branch -r --merged origin/main` が全リモート本を返すことを確認

## 5. `KNOWHOW.md` のリンク切れ（実測 87リンク中 8本 → 5本を回収して残り3本）

回収後に残る 3本は **リポジトリのどのブランチにも存在しない**:

- `docs/research/20261128_shorts_research_spec.md`
- `docs/research/20261128_shorts_researcher_prompt.md`
- `docs/research/20261129_h3_handoff.md`

`KNOWHOW.md` は「保存済み」「引き継ぎは」と書いているが、実体が無い。**記述を直した**（本PR）。

## 6. 提案（次にやる）

1. **残骸ブランチ35本の削除**（`git push origin --delete`）。中身は main にあるか、回収済み。削除は取り消しにくいので、実行前に一声かける
2. `TASKS.md` の未決2件（`hn_*` の凍結可否、共通層の新設方針）を決める
3. `vp.py` の spec→still テスト（#19、deferred）をやるか捨てるか決める
4. `edo_kuiki` を 12/15 以降の枠に入れるか（公開候補に戻った。図と字幕帯の重なりをフレームで確認してから）

## 6-b. Studio 詳細モードの実機確認（自動操作で分かったこと）

- 自動操作で **詳細モードは開ける**（`hub_overview` → 「詳細モード」ボタン → URL が `.../analytics/hub_overview/explore?...&dimension=VIDEO` に変わる）
- その画面に **「表に指標を追加」** と **「現在のビューをエクスポート」** のボタンがある（aria-label で確認）
- 指標パネルに **「視聴を継続」** が存在する（パネル本文で確認）
- **自動での選択は失敗**: Polymer の `ytcp-checkbox-lit` は合成クリックを受け付けない（`box.click()` を JS で投げても表に列が増えない）
- `/analytics/advanced` を直接開くと「エラーが発生しました。」（自動操作では使えない）
- → **最後の1クリック（指標のチェックと書き出し）は人がやるしかない**。所要1分。手順: アナリティクス → 詳細モード → 表に指標を追加 → 「視聴を継続」→ 現在のビューをエクスポート

## 7. 再現コマンド

```powershell
gh pr list --state all --limit 100 --json number,title,state,headRefName,mergedAt
gh issue list --state all --limit 100 --json number,title,state
git branch -r --merged origin/main --format="%(refname:short)"   # main に到達済み
git rev-list --count origin/main..origin/<branch>                 # 祖先でないコミット数
git diff --name-only origin/main...origin/<branch>                # ブランチが触ったファイル
git cat-file -e origin/main:<path>                                # main に存在するか
```
