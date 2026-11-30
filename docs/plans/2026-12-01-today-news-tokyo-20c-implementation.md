# 今日のニュースShorts（東京20℃） Implementation Plan

> **For Claude:** REQUIRED SUB-SKILL: Use superpowers:executing-plans to implement this plan task-by-task.

**Goal:** 2026年12月1日のニュースから、気象庁の一次資料だけで裏取りした30〜45秒のShortsを1本、設計どおりに制作・検査する。

**Architecture:** `shorts/today_tokyo_20c/` に brief.yaml と result.json を置き、standard の検査を通した後に描画用specへ変換する。背景はシーンごとに別のAI生成画像、気象庁の数値は前景資料として重ねる。

**Tech Stack:** Python 3.12、`scripts/shorts_standard.py`、`scripts/check_short_evidence.py`、VOICEVOX/FFmpeg 既存パイプライン、AI画像生成（CDP経由）。

---

### Task 1: 専用worktreeとbrief.yaml作成

**Files:**
- Create: `shorts/today_tokyo_20c/brief.yaml`
- Reference: `shorts/edo_map_date/brief.yaml`
- Reference: `shorts-standard/PROMPT.md`

**Step 1: 作業用worktreeを作る**

Run: `git worktree add E:\rekishikaisetu-honnoji-news-short -b agent/today-tokyo-20c origin/feature/shared-script-review-v2`

Expected: worktree が作成され、HEAD が `85dd893` 系になる。

**Step 2: brief のひな形を作る**

Run: `C:/Users/neoen/AppData/Local/Programs/Python/Python312/python.exe scripts/shorts_standard.py new today_tokyo_20c --topic "12月1日、東京20℃ってどれだけ珍しい？"`

Expected: `shorts/today_tokyo_20c/brief.yaml` が生成される。

**Step 3: brief を設計どおりに編集する**

`source_urls` には実際に開いた2URLのみを書く:

- `https://www.jma.go.jp/bosai/forecast/data/forecast/130000.json`
- `https://www.data.jma.go.jp/obd/stats/etrn/view/nml_sfc_ym.php?prec_no=44&block_no=47662&year=&month=&day=&view=`

`verified_facts` には3つの事実のみ:

1. 2026年12月1日の東京の予想最高気温は20℃（気象庁予報JSON、reportDatetime 2026-12-01T05:00+09:00）
2. 東京の12月の日最高気温の平年値は12.0℃（1991〜2020年、気象庁平年値表）
3. 予想と平年の差は8℃（20 - 12.0 = 8.0）

`caveats` には「これは予想であり観測値ではない」「16年ぶりは高松など別地点の記事情報で東京の記録には使わない」を書く。

**Step 4: brief 検査**

Run: `C:/Users/neoen/AppData/Local/Programs/Python/Python312/python.exe scripts/shorts_standard.py brief-check shorts/today_tokyo_20c/brief.yaml`

Expected: 終了コード 0。

**Step 5: コミット**

`git add shorts/today_tokyo_20c/brief.yaml && git commit -m "feat: 東京20℃Shortsのbriefを追加"`

---

### Task 2: result.json を作成し形式検査を通す

**Files:**
- Create: `shorts/today_tokyo_20c/result.json`
- Reference: `shorts-standard/output.schema.json`
- Reference: `shorts-standard/PROMPT.md`

**Step 1: JSONを書く**

設計文書の6シーン表に従って `result.json` を書く。6シーン・42秒。`claims` は c1/c2/c3 の3つだけ。全シーンに `claim_ids` を設定する。字幕は1行14文字以内・2行以内。末尾の定型挨拶は入れない。冒頭の結論カード画像は使わない。

**Step 2: 標準検査を実行する**

Run: `C:/Users/neoen/AppData/Local/Programs/Python/Python312/python.exe scripts/shorts_standard.py check shorts/today_tokyo_20c/result.json`

Expected: ERROR 0。WARN は内容を確認して判断する。

**Step 3: ERRORがあれば直す**

出力された ERROR を読み、該当シーン／claim を修正して Step 2 を再実行する。WARN の文字数・実測速度はナレーション調整で解消する。

**Step 4: コミット**

`git add shorts/today_tokyo_20c/result.json && git commit -m "feat: 東京20℃Shortsのresult.jsonを追加"`

---

### Task 3: 出典原文を再照合して status を ready にする

**Files:**
- Modify: `shorts/today_tokyo_20c/result.json`

**Step 1: 2つの一次資料URLを再度開く**

Run: fetch または CDP で2URLを開き、20 と 12.0 の数値が今も記載されていることを確認する。

Expected: 両方の数値が確認できる。

**Step 2: status を ready に変更する**

`needs_research` が空であることを確認してから `"status": "ready"` に書き換える。

**Step 3: 再検査**

Run: `C:/Users/neoen/AppData/Local/Programs/Python/Python312/python.exe scripts/shorts_standard.py check shorts/today_tokyo_20c/result.json`

Expected: ERROR 0、status ready。

**Step 4: コミット**

`git add shorts/today_tokyo_20c/result.json && git commit -m "chore: 東京20℃Shortsをreadyに更新"`

---

### Task 4: 描画用specへ変換する

**Files:**
- Create: `data/short_today_tokyo_20c.json`（出力先は `--out` で明示）

**Step 1: to-spec を実行する**

Run: `C:/Users/neoen/AppData/Local/Programs/Python/Python312/python.exe scripts/shorts_standard.py to-spec shorts/today_tokyo_20c/result.json --slug today_tokyo_20c --out data/short_today_tokyo_20c.json`

Expected: spec JSON が生成される。

**Step 2: 根拠ゲートを実行する**

Run: `C:/Users/neoen/AppData/Local/Programs/Python/Python312/python.exe scripts/check_short_evidence.py data/short_today_tokyo_20c.json`

Expected: 終了コード 0。ERROR があれば claims/claim_ids を直す。

**Step 3: コミット**

`git add data/short_today_tokyo_20c.json && git commit -m "feat: 東京20℃Shortsの描画specを追加"`

---

### Task 5: AI背景と前景資料を用意する

**Files:**
- Create: `shorts/today_tokyo_20c/art_map.json`
- Create: 6枚のAI生成背景（ローカル、gitignore対象）
- Create: 気象庁の抜粋画像と自作棒グラフ（前景資料）

**Step 1: 6シーン分の背景を生成する**

各シーンに異なるAI生成画像／動画を割り当てる。実写・一次資料そのものは背景に使わない。

**Step 2: art_map.json を書く**

シーン数と同じ長さのJSON配列にする。同じ背景を2回使わない。

**Step 3: 前景資料を作る**

- 予報JSONの該当部分（temps 20）
- 平年値表の12月行（日最高 12.0）
- 自作棒グラフ（20 vs 12.0）

出典表示を画面下端に残す。

**Step 4: コミット**

`git add shorts/today_tokyo_20c/art_map.json && git commit -m "feat: 東京20℃Shortsの背景割当を追加"`

---

### Task 6: 描画・技術検査・視聴確認

**Files:**
- Create: `out/short_today_tokyo_20c.mp4`（ローカル、gitignore対象）

**Step 1: 描画する**

既存の `make_short2.py` 系パイプラインで `data/short_today_tokyo_20c.json` を描画する。既存成果物を上書きしない名前を使う。

**Step 2: ffprobe で技術確認**

Run: `ffprobe -v error -show_entries format=duration -show_entries stream=codec_type,width,height -of default=noprint_wrappers=1 out/short_today_tokyo_20c.mp4`

Expected: 尺42秒前後、1080x1920、映像・音声ストリームあり。

**Step 3: 代表フレーム確認**

0秒、6秒、13秒、20秒、27秒、34秒、41秒を抽出し、字幕折り返し・安全域・結論カード不在・背景重複を確認する。

**Step 4: 全編の音声を聴く**

ナレーションの読み、音切れ、BGMバランス、字幕同期を確認する。LUFSだけでは代替しない。

**Step 5: 品質ゲート**

Run: `C:/Users/neoen/AppData/Local/Programs/Python/Python312/python.exe -m pytest -q tests`

Expected: 53 passed。

**Step 6: 報告**

技術検査、連続視聴、全編聴取、出典照合を別々に記載し、未確認項目を完了扱いにしない。YouTubeアップロードは本次範囲外と明記する。

---

## Checkpoints

### Checkpoint 1（Task 1–3後）
- brief-check と standard check が ERROR 0
- status が ready
- 一次資料2URLの数値が再確認済み

### Checkpoint 2（Task 4–5後）
- to-spec 成功
- 根拠ゲート成功
- 背景が6シーンすべて異なる

### Checkpoint 3（Task 6後）
- ffprobe・代表フレーム・全編聴取の結果を分けて記録
- pytest 53 passed
- アップロードは未実施と明記

## Risks

| Risk | Mitigation |
|---|---|
| 予想値と観測値の混同 | 台本・字幕・タイトルすべてで「予想」と明記する |
| 「16年ぶり」を東京の記録として誤って使う | その表現は台本に入れず、caveats に別地点の話と記録する |
| 背景の権利・再利用 | AI生成のみ、シーンごとに別背景、クレジットに明記 |
| 字幕のはみ出し | 14文字以内を機械検査し、代表フレームで目視確認 |
