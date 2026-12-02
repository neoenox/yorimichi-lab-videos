# 幕末の大阪でマダイが庶民食 Shorts Implementation Plan

> **For Claude:** REQUIRED SUB-SKILL: Use superpowers:executing-plans to implement this plan task-by-task.

**Goal:** 今日のニュースから、論文の一次資料だけで裏取りした30〜45秒のShortsを1本、設計どおりに制作・検査する。

**Architecture:** `shorts/bakumatsu_madai/` に brief.yaml と result.json を置き、standard 検査を通した後に描画用specへ変換する。背景はシーンごとに別のAI生成画像、論文抜粋と自作図は前景資料として重ねる。

**Tech Stack:** Python 3.12、`scripts/shorts_standard.py`、`scripts/check_short_evidence.py`、VOICEVOX/FFmpeg 既存パイプライン、AI画像生成（CDP経由）。

---

### Task 1: brief.yaml 作成

**Files:**
- Create: `shorts/bakumatsu_madai/brief.yaml`
- Reference: `shorts/edo_map_date/brief.yaml`

**Step 1:** worktree を作成する（グローバル既定推奨）。
Run: `git worktree add C:/Users/neoen/.config/superpowers/worktrees/yorimichi-lab-videos/bakumatsu-madai -b agent/bakumatsu-madai HEAD`

**Step 2:** ひな形を作る。
Run: `C:/Users/neoen/AppData/Local/Programs/Python/Python312/python.exe scripts/shorts_standard.py new bakumatsu_madai --topic "幕末の大阪、庶民がマダイを食べていた？ 歯石が示す『天下の台所』"`

**Step 3:** `source_urls` に論文 DOI `https://doi.org/10.1537/ase.260519` のみ。`verified_facts` には c1/c2/c3 の3事実のみ。`caveats` に「共同通信の8人中6人は補助情報で断定に使わない」「天下の台所は比喩」「馬寿司の再現図は使わず模式図と明記」を書く。

**Step 4:** 検査。
Run: `C:/Users/neoen/AppData/Local/Programs/Python/Python312/python.exe scripts/shorts_standard.py brief-check shorts/bakumatsu_madai/brief.yaml`
Expected: 終了コード 0。

**Step 5:** コミット。
`git add shorts/bakumatsu_madai/brief.yaml && git commit -m "feat: 幕末マダイShortsのbriefを追加"`

---

### Task 2: result.json を作成し形式検査を通す

**Files:**
- Create: `shorts/bakumatsu_madai/result.json`

**Step 1:** 設計文書の6シーン表に従ってJSONを書く。6シーン・42秒。`claims` は c1/c2/c3 のみ。全シーンに `claim_ids`。字幕1行14文字以内・2行以内。status `needs_review`。

**Step 2:** 検査。
Run: `C:/Users/neoen/AppData/Local/Programs/Python/Python312/python.exe scripts/shorts_standard.py check shorts/bakumatsu_madai/result.json`
Expected: ERROR 0。WARN は内容確認して記録。

**Step 3:** コミット。
`git add shorts/bakumatsu_madai/result.json && git commit -m "feat: 幕末マダイShortsのresult.jsonを追加"`

---

### Task 3: 出典原文を再照合して ready にする

**Step 1:** 論文アブストラクトを再オープンし、8体／17分類群／38種類／Pagrus major／Salmonidae／陸生哺乳類／綿実の記述を確認。

**Step 2:** `needs_research` が空なら `"status": "ready"` に変更。原文照合済みの旨を evidence_note に記録。

**Step 3:** 再検査（ERROR 0）後コミット。
`git commit -am "chore: 幕末マダイShortsをreadyに更新"`

---

### Task 4: 描画用specへ変換

**Step 1:** to-spec。
Run: `C:/Users/neoen/AppData/Local/Programs/Python/Python312/python.exe scripts/shorts_standard.py to-spec shorts/bakumatsu_madai/result.json --slug bakumatsu_madai --out data/short_bakumatsu_madai.json`

**Step 2:** 根拠ゲート。
Run: `C:/Users/neoen/AppData/Local/Programs/Python/Python312/python.exe scripts/check_short_evidence.py data/short_bakumatsu_madai.json`
Expected: 終了コード 0。

**Step 3:** コミット。
`git add data/short_bakumatsu_madai.json && git commit -m "feat: 幕末マダイShortsの描画specを追加"`

---

### Task 5: AI背景と前景資料

**Files:**
- Create: `shorts/bakumatsu_madai/art_map.json`
- Create: 6枚のAI生成背景（ローカル）
- Create: 論文アブストラクト抜粋と自作図（分析イメージ・流通ルート）

**Step 1:** 6シーンすべて異なるAI背景を生成。実写資料は背景に使わない。

**Step 2:** `art_map.json` をシーン数と同じ長さで書く。

**Step 3:** 自作図に「模式図」と明記。出典表示を残す。

**Step 4:** コミット。
`git add shorts/bakumatsu_madai/art_map.json && git commit -m "feat: 幕末マダイShortsの背景割当を追加"`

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
brief-check / standard check ERROR 0、status ready、アブストラクトの記述を再確認。

### Checkpoint 2（Task 4–5）
to-spec 成功、根拠ゲート成功、背景6シーンすべて異なる。

### Checkpoint 3（Task 6）
ffprobe・代表フレーム・全編聴取の結果を分けて記録、pytest 53 passed、アップロード未実施。

## Risks

| Risk | Mitigation |
|---|---|
| 共同通信の「8人中6人」を一次資料扱いにする | アブストラクトに無いため台本の断定には使わない |
| 「天下の台所」を研究の断定として誤記する | 比喩表現として扱う |
| 馬寿司の再現図が実写資料と混同される | 魚のイラストは「模式図」と明記 |
| 38種類・17分類群の数字の誤記 | アブストラクト原文を再照合してから ready にする |
| 字幕のはみ出し | 14文字以内を機械検査し、代表フレームで目視確認 |
