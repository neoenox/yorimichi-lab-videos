# Google Flow 用プロンプト一式（12/28 の動画「春分の日は毎年同じ日？」）

1本の動画に必要な**全カット（5本）**をまとめたもの。Flow に1本ずつ貼って生成し、書き出したファイルを `assets/vernal_equinox_dates/video/clip1.mp4` 〜 `clip5.mp4` として保存してください。

## 共通の指定（毎回コピーする）

- **解像度: 360p（縦 9:16）**。書き出しは 360p を選ぶ（低解像度でよい。こちらで後から 1080x1920 へ拡大する）
- 長さ: **8秒**（Flow の最短で可）
- カメラ: 動きは1カットに1つだけ（前進 or 固定 or ゆっくりパン/ティルト）
- 人物を入れる場合は**顔が判別できない構図**（後ろ姿・手元・遠景）
- **文字・数字・ロゴを出さない**（カレンダーの数字も読めないように）
- 実在の人物・実在の場所の再現はしない（イメージ映像として）

## 生成するカット

### clip1（冒頭・0〜3秒 / 「春分の日は毎年同じ日？」）
```text
Vertical 9:16 cinematic shot, soft spring sunlight falling through cherry
blossom branches in a Japanese park, buds just opening, shallow depth of
field, gentle breeze, very slow push in, airy pastel tones, no people, no
text, no numbers, no logos, no legible characters
```
### clip2（3〜9秒 / 「2026年は20日、2027年は21日」）
```text
Vertical 9:16 cinematic shot, close-up of hands flipping pages of a paper
calendar on a wooden desk, pages out of focus so no numbers are readable,
warm morning light from the left, shallow depth of field, no faces, no
legible characters, no text, no logos
```
### clip3（9〜14秒 / 「太陽が黄経0度になる瞬間」）
```text
Vertical 9:16 cinematic shot, time-lapse of the sun arcing across a clear
sky above a distant Japanese town, long shadows sweeping over rooftops,
static camera, warm to cool color shift, no people, no text, no numbers,
no logos, no legible characters
```
### clip4（14〜18秒 / 「年によって1日ずれる」）
```text
Vertical 9:16 cinematic shot, sunrise over a flat horizon seen from a
hilltop in Japan, the sun rising slightly to the right of frame with the
light flooding a valley, static camera, serene mood, no people, no text,
no numbers, no logos, no legible characters
```
### clip5（26〜32秒 / 「3月20日か21日になる」）
```text
Vertical 9:16 cinematic shot, pre-dawn sky over a quiet Japanese
neighborhood, light gradually spreading across thin clouds, rooftops in
silhouette, very slow tilt up toward the sky, calm and spacious, no
people, no text, no numbers, no logos, no legible characters
```
## 生成後の扱い（こちらでやること）

1. 書き出しは **360p（9:16）のままでOK** → ffmpeg の lanczos で 1080x1920 に拡大（`scale=1080:1920:flags=lanczos`）
2. 9:16 でない場合は中央を cover で切る
3. `data/short_vernal_equinox_dates.json` の `scenes[].vid` を生成物に差し替え（**シーン5は図のフリップなのでクリップ不要**）
4. `bg-check` → 台本レビュー → 描画 → フレーム目視 → アップロード → 予約

## この動画の数字（画面・台本で使う）

国立天文台「暦要項」

- 2026年: 春分 **3月20日23時46分**（黄経0度）／秋分 9月23日／冬至 12月22日
- 2027年: 春分 **3月21日5時25分**（黄経0度）／秋分 9月23日／冬至 12月22日

※「1年は365.2422日」のような説明は**出典を確認していないので台本に入れていません**。
