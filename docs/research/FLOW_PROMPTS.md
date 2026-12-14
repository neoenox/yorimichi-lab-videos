# Google Flow 用プロンプト集（全動画まとめ）

Flow に貼るプロンプトを**1ファイルに集約**したもの。動画ごとに節を分けてある。新しい動画を作ったらこのファイルに追記する。

## 共通の指定（毎回コピーする）

- **解像度: 無料枠の書き出しは「720p 元のサイズ」**（2026-12-14 実測。360p の選択肢は無くなった。一覧の先頭は「270p GIF アニメーション」なので掴まない）。こちらで lanczos で 1080x1920 に拡大する
- 長さ: **8秒**（Flow の最短で可）
- カメラ: 動きは1カットに1つだけ（前進 or 固定 or ゆっくりパン／ティルト）
- 人物は**顔が判別できない構図**（後ろ姿・手元・遠景）
- **文字・数字・ロゴを出さない**（読める文字は不可）
- 実在の人物・実在の場所の再現はしない（イメージ映像）

## 生成後の扱い（こちらでやること）

1. 720p（9:16）で受け取り（2026-12-14 以降。360p は選択肢から消えた）、`ffmpeg -vf scale=1080:1920:flags=lanczos` で拡大
2. 9:16 でない場合は中央を cover で切る
3. `data/short_<slug>.json` の `scenes[].vid` を生成物に差し替え
4. `bg-check` → 台本レビュー → 描画 → フレーム目視 → アップロード → 予約

---

## 1. 結婚と離婚（`marriage_divorce_2023`・公開済み `PlBhKJ7hhxw`）

保存先: `assets/marriage_divorce_2023/video/clip1.mp4` 〜 `clip5.mp4`

### clip1（冒頭）
```text
Vertical 9:16 cinematic shot, slow dolly forward through a quiet Japanese
wedding chapel aisle at midday, empty wooden pews, soft daylight through
tall windows, dust motes in the light, calm and slightly melancholy mood,
shallow depth of field, no people, no text, no logos, no legible characters
```

### clip2
```text
Vertical 9:16 cinematic shot, close-up of two gold wedding rings resting on
a folded white cloth on a dark wooden table, gentle window light from the
left, very slow push in, quiet atmosphere, no hands, no people, no text,
no logos, no legible characters
```

### clip3
```text
Vertical 9:16 cinematic shot, an empty Japanese municipal office counter at
dusk, a single blank paper form and a pen on the counter, fluorescent light
mixed with blue evening light from the window, static camera, muted colors,
no people, no text, no logos, no legible characters
```

### clip4
```text
Vertical 9:16 cinematic shot, aerial slow drift over a dense Japanese
residential district at blue hour, rows of rooftops and small streets,
windows beginning to glow, calm and neutral mood, no people, no text,
no logos, no legible characters
```

### clip5
```text
Vertical 9:16 cinematic shot, wide view of a Japanese town at dawn, pale
sky with thin clouds, rooftops in silhouette, camera very slowly tilting up
toward the sky, quiet and spacious, no people, no text, no logos,
no legible characters
```

---

## 2. 春分の日は毎年同じ日？（`vernal_equinox_dates`・台本のみ・未レンダー）

保存先: `assets/vernal_equinox_dates/video/clip1.mp4` 〜 `clip5.mp4`（**シーン5は図のフリップなのでクリップ不要**）

### clip1（0〜3秒 / 冒頭）
```text
Vertical 9:16 cinematic shot, soft spring sunlight falling through cherry
blossom branches in a Japanese park, buds just opening, shallow depth of
field, gentle breeze, very slow push in, airy pastel tones, no people, no
text, no numbers, no logos, no legible characters
```

### clip2（3〜9秒 / 日付の話）
```text
Vertical 9:16 cinematic shot, close-up of hands flipping pages of a paper
calendar on a wooden desk, pages out of focus so no numbers are readable,
warm morning light from the left, shallow depth of field, no faces, no
legible characters, no text, no logos
```

### clip3（9〜14秒 / 黄経0度）
```text
Vertical 9:16 cinematic shot, time-lapse of the sun arcing across a clear
sky above a distant Japanese town, long shadows sweeping over rooftops,
static camera, warm to cool color shift, no people, no text, no numbers,
no logos, no legible characters
```

### clip4（14〜18秒 / 1日ずれる）
```text
Vertical 9:16 cinematic shot, sunrise over a flat horizon seen from a
hilltop in Japan, the sun rising slightly to the right of frame with the
light flooding a valley, static camera, serene mood, no people, no text,
no numbers, no logos, no legible characters
```

### clip5（26〜32秒 / 締め）
```text
Vertical 9:16 cinematic shot, pre-dawn sky over a quiet Japanese
neighborhood, light gradually spreading across thin clouds, rooftops in
silhouette, very slow tilt up toward the sky, calm and spacious, no
people, no text, no numbers, no logos, no legible characters
```

---

## 3. 日の出がいちばん遅い日（`tokyo_sunrise_latest`・台本のみ・2026-12-14 追加）

保存先: `assets/tokyo_sunrise_latest/video/clip1.mp4` 〜 `clip4.mp4`

**7シーンを4クリップで回す**（クレジット節約。各8クレジット＝計32）。

| クリップ | 使うシーン |
| --- | --- |
| clip1 | 0〜3秒（暗い住宅街）、14〜20秒（ほぼ静止で再利用） |
| clip2 | 9〜14秒（凍った路面と東の空）、20〜28秒（**速度を1.6倍にして雲の流れとして再利用**） |
| clip3 | 3〜9秒（朝焼けの地平線）、28〜34秒（再利用） |
| clip4 | 34〜40秒（夕方の商店街） |

### clip1（0〜3秒 / 冒頭）
```text
Vertical 9:16 cinematic shot, slow dolly forward along a narrow Japanese
residential street before dawn, dark blue sky, dim streetlights, frost on
the asphalt, no people, static mood, deep shadows, no text, no numbers,
no logos, no legible characters
```

### clip2（9〜14秒 / 凍った路面と東の空）
```text
Vertical 9:16 cinematic shot, close-up of frost crystals on a frozen road
edge, beyond it the eastern sky slowly turning from navy to pale orange,
static camera, shallow depth of field, crisp winter air, no people, no
text, no numbers, no logos, no legible characters
```

### clip3（3〜9秒 / 朝焼けの地平線）
```text
Vertical 9:16 cinematic shot, sunrise over a flat horizon seen from a low
hill in Japan, thin clouds lit orange, long soft shadows on the fields,
very slow push in, serene and cold, no people, no text, no numbers, no
logos, no legible characters
```

### clip4（34〜40秒 / 夕方の商店街）
```text
Vertical 9:16 cinematic shot, a small Japanese shopping street at dusk in
winter, shop windows beginning to glow warm, blue evening light, wet
pavement reflecting the lights, static camera, no people, no text, no
numbers, no logos, no legible characters
```
