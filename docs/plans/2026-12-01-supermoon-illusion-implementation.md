# スーパームーンの錯覚 Shorts Implementation Plan

> **For Claude:** REQUIRED SUB-SKILL: Use superpowers:executing-plans to implement this plan task-by-task.

**Goal:** 今日の科学ニュースから、国立天文台の一次資料だけで裏取りした30〜45秒のShortsを1本、設計どおりに制作・検査する。

**Architecture:** `shorts/moon_illusion/` に brief.yaml と result.json を置き、standard 検査を通した後に描画用specへ変換する。背景はシーンごとに別のAI生成画像、天文台の記述と自作図は前景資料として重ねる。

**Tech Stack:** Python 3.12、`scripts/shorts_standard.py`、`scripts/check_short_evidence.py`、VOICEVOX/FFmpeg 既存パイプライン、AI画像生成（CDP経由）。

---

### Task 1: 専用worktreeとbrief.yaml作成

**Files:**
- Create: `shorts/moon_illusion/brief.yaml`
- Reference: `shorts/edo_map_date/brief.yaml`

**Step 1:** 作業用worktreeを作る。
Run: `git worktree add E:\rekishikaisetu-honnoji-moon-short -b agent/moon-illusion origin/feature/shared-script-review-v2`

**Step 2:** brief のひな形を作る。
Run: `C:/Users/neoen/AppData/Local/Programs/Python/Python312/python.exe scripts/shorts_standard.py new moon_illusion --topic "スーパームーンの夜、地平線の月がデカいのは錯覚だった"`

**Step 3:** `source_urls` に国立天文台FAQ `https://www.nao.ac.jp/faq/a0207.html` のみを書く。`verified_facts` には c1/c2/c3 の3事実のみ。`caveats` に「ニュース記事の12月24日・約9年ぶりは補助情報で断定に使わない」「スーパームーンに定義はない」を書く。

**Step 4:** 検査。
Run: `C:/Users/neoen/AppData/Local/Programs/Python/Python312/python.exe scripts/shorts_standard.py brief-check shorts/moon_illusion/brief.yaml`
Expected: 終了コード 0。

**Step 5:** コミット。
`git add shorts/moon_illusion/brief.yaml && git commit -m "feat: スーパームーン錯覚Shortsのbriefを追加"`

---

### Task 2: result.json を作成し形式検査を通す

**Files:**
- Create: `shorts/moon_illusion/result.json`

**Step 1:** 設計文書の6シーン表に従ってJSONを書く。6シーン・42秒。`claims` は c1/c2/c3 のみ。全シーンに `claim_ids` を設定。字幕は1行14文字以内・2行以内。末尾定型なし。

**Step 2:** 検査。
Run: `C:/Users/neoen/AppData/Local/Programs/Python/Python312/python.exe scripts/shorts_standard.py check shorts/moon_illusion/result.json`
Expected: ERROR 0。

**Step 3:** ERRORがあれば直して再実行。WARNは内容確認で判断。

**Step 4:** コミット。
`git add shorts/moon_illusion/result.json && git commit -m "feat: スーパームーン錯覚Shortsのresult.jsonを追加"`

---

### Task 3: 出典原文を再照合して ready にする

**Step 1:** 国立天文台FAQを再オープンし、錯覚・6400km・天頂が少し大きいの3記述が現在もあることを確認。

**Step 2:** `needs_research` が空なら `"status": "ready"` に変更。

**Step 3:** 再検査（ERROR 0）後コミット。
`git commit -am "chore: スーパームーン錯覚Shortsをreadyに更新"`

---

### Task 4: 描画用specへ変換

**Step 1:** to-spec。
Run: `C:/Users/neoen/AppData/Local/Programs/Python/Python312/python.exe scripts/shorts_standard.py to-spec shorts/moon_illusion/result.json --slug moon_illusion --out data/short_moon_illusion.json`

**Step 2:** 根拠ゲート。
Run: `C:/Users/neoen/AppData/Local/Programs/Python/Python312/python.exe scripts/check_short_evidence.py data/short_moon_illusion.json`
Expected: 終了コード 0。

**Step 3:** コミット。
`git add data/short_moon_illusion.json && git commit -m "feat: スーパームーン錯覚Shortsの描画specを追加"`

---

### Task 5: AI背景と前景資料

**Files:**
- Create: `shorts/moon_illusion/art_map.json`
- Create: 6枚のAI生成背景（ローカル）
- Create: 天文台FAQ抜粋と自作図（地球中心／天頂・地平線の距離差）

**Step 1:** 6シーンすべて異なるAI背景を生成。実写資料は背景に使わない。

**Step 2:** `art_map.json` をシーン数と同じ長さで書く。

**Step 3:** 自作図に「模式図」と明記。出典表示を残す。

**Step 4:** コミット。
`git add shorts/moon_illusion/art_map.json && git commit -m "feat: スーパームーン錯覚Shortsの背景割当を追加"`

---

### Task 6: 描画・技術検査・視聴確認

**Step 1:** 既存 `make_short2.py` 系で描画。既存成果物を上書きしない。

**Step 2:** ffprobeで尺42秒前後、1080x1920、映像・音声を確認。

**Step 3:** 0/6/13/20/27/34/41秒の代表フレームで字幕折り返し・安全域・結論カード不在・背景重複を確認。

**Step 4:** 全編の音声を聴き、読み・音切れ・BGM・字幕同期を確認。

**Step 5:** 品質ゲート。
Run: `C:/Users/neoen/AppData/Local/Programs/Python/Python312/python.exe -m pytest -q tests`
Expected: 53 passed。

**Step 6:** 技術検査・連続視聴・全編聴取・出典照合を分けて報告。アップロードは未実施と明記。

---

## Checkpoints

### Checkpoint 1（Task 1–3）
brief-check / standard check ERROR 0、status ready、一次資料の3記述を再確認。

### Checkpoint 2（Task 4–5）
to-spec 成功、根拠ゲート成功、背景6シーンすべて異なる。

### Checkpoint 3（Task 6）
ffprobe・代表フレーム・全編聴取の結果を分けて記録、pytest 53 passed、アップロード未実施。

## Risks

| Risk | Mitigation |
|---|---|
| 「12月24日・約9年ぶり」を一次資料扱いにする | ニュース記事は文脈のみ、claims には使わない |
| スーパームーンの定義を断言する | 国立天文台が定義なしと明言しているため、定義には触れない |
| 地平線の月が実際に大きいと誤解させる | c1/c3 で錯覚と反転を明示 |
| 自作図の権利・正確性 | 模式図と明記、出典を残す |
