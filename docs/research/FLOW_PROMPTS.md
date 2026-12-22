# Google Flow 用プロンプト集（全動画まとめ）

Flow に貼るプロンプトを**1ファイルに集約**したもの。動画ごとに節を分けてある。新しい動画を作ったらこのファイルに追記する。

## レビュー（必須・生成前）

- 新しい節のプロンプトは、**生成の前に ChatGPT と Gemini の両方でレビューを受ける**（AGENTS.md の工程5）。
- **両AIの判定が揃うまで繰り返す**。片方が要修正なら直して再依頼し、双方が生成可（または公開可）になるまで続ける。固定基準と矛盾する指摘（例: 禁止されている結論カードの追加）は、理由を残して不採用として終了してよい。
- 指摘は「重大度: 高/中/低」ごとに採否を決め、**同じ箇所への複数AIの指摘は優先**して検討する。推測に過ぎない指摘（実測の裏付けがない）は不採用にして理由を残す。
- 記録先: `data/studio_notes.md` に「指摘 / 出所 / 採否 / 理由」の表、修正後の最終プロンプトはこのファイルの該当節へ反映する。
- 観点: 禁止要素（人物・手・読める文字・数字・ロゴ・現代物）、実在の人物・場所の再現、文字生成を誘発する語、シーン対応、1カット1カメラ運動。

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

---

## 4. 日本の最低気温はマイナス41.0℃（`record_low_temp_japan`・2026-12-15 追加）

保存先: `assets/record_low_temp_japan/video/clip1.mp4` 〜 `clip4.mp4`

**6シーンを4クリップで回す**（各10クレジット＝計40）。

| クリップ | 使うシーン |
| --- | --- |
| clip1 | 0〜3秒（冒頭）、9〜15秒（1902年の記録） |
| clip2 | 3〜9秒（旭川）、26〜32秒（締め） |
| clip3 | 15〜21秒（2位 帯広 -38.2℃） |
| clip4 | 21〜26秒（4位 富士山）、26〜32秒は使わない |

### clip1（0〜3秒 / 冒頭・北国の町）
```text
Vertical 9:16 cinematic shot, slow dolly forward along a snow-covered
street in a northern Japanese town at dawn, deep snow on both sides,
warm light in a few windows, breath-cold air, static quiet mood, no
people, no text, no numbers, no logos, no legible characters
```

### clip2（3〜9秒 / 旭川・凍った木々）
```text
Vertical 9:16 cinematic shot, rime ice on bare trees in a snowy field,
low winter sun behind them, sparkling frost, very slow push in, pale
blue and white tones, no people, no text, no numbers, no logos, no
legible characters
```

### clip3（15〜21秒 / 帯広・雪原の一本道）
```text
Vertical 9:16 cinematic shot, a straight road cutting through a flat
snow-covered farmland with a windbreak forest on the horizon, clear
cold sky, slow lateral pan, harsh winter light, no people, no text, no
numbers, no logos, no legible characters
```

### clip4（21〜26秒 / 富士山・雪の稜線）
```text
Vertical 9:16 cinematic shot, a snow-capped mountain ridge above a sea
of clouds at sunrise, crisp blue sky, very slow tilt up along the ridge,
silent and vast, no people, no text, no numbers, no logos, no legible
characters
```
---

## 5. 日本の最大瞬間風速は時速328キロ？（`max_gust_japan`・2026-12-15 追加）

保存先: `assets/max_gust_japan/video/clip1.mp4` 〜 `clip6.mp4`

生成条件: Google Flow（アカウント gemienox003）、Omni 1.2 Flash 既定・縦型9:16、360p指定、長さはシーン尺どおり（3/6/6/6/6/7秒）。消費は3/6/6/6/6/7＝計34クレジット。ダウンロードはエディタの「メディアをダウンロード」→「360p 元のサイズ」が確実（タイルの⋮メニューは開閉が不安定）

| クリップ | 使うシーン |
| --- | --- |
| clip1 | 0〜3秒（富士山頂の強風） |
| clip2 | 3〜9秒（富士山全景） |
| clip3 | 9〜15秒（荒れた空の山肌） |
| clip4 | 15〜21秒（南国の海岸・宮古島） |
| clip5 | 21〜27秒（岬の灯台・室戸岬） |
| clip6 | 27〜34秒（山頂の雪・締め） |

### clip1（0〜3秒 / 富士山頂の強風）
```text
Vertical 9:16 cinematic shot, strong wind streaming over the snowy summit ridge of Mt. Fuji, fast-moving clouds, snow blowing sideways in the wind, deep blue sky, no people, no text, no numbers, no logos, no legible characters
```

### clip2（3〜9秒 / 富士山全景）
```text
Vertical 9:16 cinematic shot, wide view of a snow-covered Mt. Fuji ridge from a distance, snow smoke streaming sideways off the summit in strong wind, slow push in, crisp blue sky, no people, no text, no numbers, no logos, no legible characters
```

### clip3（9〜15秒 / 荒れた空）
```text
Vertical 9:16 cinematic shot, dark stormy sky over a rugged snowy mountain slope, low fast clouds crossing the frame, gusts of snow sweeping across the ridge, moody grey-blue tones, no people, no text, no numbers, no logos, no legible characters
```

### clip4（15〜21秒 / 宮古島の海岸）
```text
Vertical 9:16 cinematic shot, white waves crashing onto a tropical island coast, turquoise sea and bright sky, wind-blown spray, slow lateral pan, no people, no text, no numbers, no logos, no legible characters
```

### clip5（21〜27秒 / 室戸岬の灯台）
```text
Vertical 9:16 cinematic shot, a lighthouse on a windswept cape above a rough sea, white-capped waves crashing on rocks, overcast sky, slow push in, no people, no text, no numbers, no logos, no legible characters
```

### clip6（27〜34秒 / 締めの山頂）
```text
Vertical 9:16 cinematic shot, thin snow streaming horizontally near a snowy mountain summit, sky gradually clearing to calm blue, very slow tilt up, serene ending mood, no people, no text, no numbers, no logos, no legible characters
```
### 追加クリップ（2026-12-15・Gemini指摘対応で生成、360p・6秒・各6クレジット）

#### clip5（9〜15秒 / 1902年の記録・雪原の農家）
```text
Vertical 9:16 cinematic shot, wide snowy farmland with a windbreak forest on the horizon and a small distant farmhouse, pale winter morning light, slow push in, quiet rural mood in 1902, no people, no text, no numbers, no logos, no legible characters
```

#### clip6（26〜32秒 / 締め・朝の雪原）
```text
Vertical 9:16 cinematic shot, calm wide snowy field at dawn with a single distant mountain peak, soft pink and blue sky, very slow tilt up, peaceful closing mood, no people, no text, no numbers, no logos, no legible characters
```
---

## 6. 日本で一番雪が積もった場所は？（`deepest_snow_ibukiyama`・台本のみ・2026-12-17 追加）

保存先: `assets/deepest_snow_ibukiyama/video/clip1.mp4` 〜 `clip6.mp4`（**シーン5（21.4〜27秒）はランキング表のフリップなのでクリップ不要**）

**7シーンを6クリップで回す**（8秒×6＝60クレジット見込み。720p・9:16。実際の残クレジットは生成前に確認する）。実尺は 39.8 秒。

| クリップ | 使うシーン |
| --- | --- |
| clip1 | 0〜3.5秒（冒頭・吹雪の雪山） |
| clip2 | 3.5〜9.0秒（雪の山並み＋ランキングのフリップ前景） |
| clip3 | 9.0〜16.3秒（青森・ブナの雪原） |
| clip4 | 16.3〜21.4秒（雪壁へ前進） |
| clip5 | 27.0〜33.7秒（朝の雪原・注記） |
| clip6 | 33.7〜39.8秒（夕暮れの雪山・締め） |

### clip1（0〜3.5秒 / 冒頭・吹雪の雪山）
```text
Vertical 9:16 cinematic shot, heavy snowstorm sweeping across a dark mountain ridge at dusk, dense blowing snow, low visibility, deep blue-grey tones, camera slowly pushing forward through the blizzard, no people, no hands, no text, no numbers, no logos, no legible characters, no buildings, no roads, no vehicles, no power lines
```

### clip2（3.5〜11秒 / 雪の山並み・ランキング資料）
```text
Vertical 9:16 cinematic shot, pale winter dawn over a chain of snow-covered mountains, soft haze between the ridges, very slow lateral pan, calm and factual mood, no people, no hands, no text, no numbers, no logos, no legible characters, no buildings, no roads, no vehicles, no power lines
```

### clip3（11〜17秒 / 青森・ブナの雪原）
```text
Vertical 9:16 cinematic shot, deep snow-covered beech forest on a mountain slope, heavy snow on the branches, soft diffused light through the trees, slow push in, quiet cold atmosphere, no people, no hands, no text, no numbers, no logos, no legible characters, no buildings, no roads, no vehicles, no power lines
```

### clip4（16.3〜21.4秒 / 雪壁へ接近）
```text
Vertical 9:16 cinematic shot, a towering wall of pure white snow filling the frame, camera slowly moving forward toward the snow wall, overcast white light, strong sense of scale, untouched winter landscape, no people, no hands, no text, no numbers, no logos, no legible characters, no buildings, no roads, no vehicles, no power lines
```

### clip5（27.0〜33.7秒 / 朝の雪原・統計の注記）
```text
Vertical 9:16 cinematic shot, wide snowy field at sunrise with long blue shadows, crisp morning air, very slow tilt up toward a pale sky, calm and precise mood, no people, no hands, no text, no numbers, no logos, no legible characters, no buildings, no roads, no vehicles, no power lines
```

### clip6（33.7〜39.8秒 / 夕暮れの雪山・締め）
```text
Vertical 9:16 cinematic shot, snowy mountain silhouette at sunset, warm pink and orange sky fading to blue, very slow push in, serene closing mood, no people, no hands, no text, no numbers, no logos, no legible characters, no buildings, no roads, no vehicles, no power lines
```

---

## 7. 最低気温が一番高かったのは？（`hottest_night_itogawa`・台本のみ・2026-12-19 追加）

保存先: `assets/hottest_night_itogawa/video/clip1.mp4` 〜 `clip6.mp4`（**シーン2（3.5〜12.2秒）はランキング表のフリップなのでクリップ不要**）

**7シーンを6クリップで回す**（8秒×6＝48クレジット見込み・360pは1秒1クレジット。720pは24クレジット/8秒）。実尺は 41.8 秒。

| クリップ | 使うシーン |
| --- | --- |
| clip1 | 0〜3.5秒（冒頭・蒸し暑い夏の夜） |
| clip2 | 12.2〜17.5秒（暗い夏空・棒グラフの背景） |
| clip3 | 17.5〜25.2秒（夜の東京の街明かり） |
| clip4 | 25.2〜31.5秒（夜明け前の空） |
| clip5 | 31.5〜36.0秒（静かな夜明けの山並み） |
| clip6 | 36.0〜41.8秒（朝焼け・締め） |

### clip1（0〜3.5秒 / 冒頭・蒸し暑い夏の夜）
```text
Vertical 9:16 cinematic shot, soft warm glow filtering through humid summer night haze, gentle abstract bokeh, faint heat shimmer in the air, very slow push in, still and oppressive mood, no recognizable objects, no people, no hands, no text, no numbers, no logos, no legible characters, no buildings, no signs, no streetlights, no vehicles, no roads, no power lines
```

### clip2（12.2〜17.5秒 / 暗い夏空）
```text
Vertical 9:16 cinematic shot, a deep indigo summer night sky over a dark mountain ridge, faint distant clouds lit from below by a far-off city glow, very slow lateral pan, heavy humid atmosphere, no people, no hands, no text, no numbers, no logos, no legible characters, no buildings, no roads, no vehicles, no power lines
```

### clip3（17.5〜25.2秒 / 夜の東京の街明かり）
```text
Vertical 9:16 cinematic shot, abstract field of soft warm bokeh light points floating in deep darkness, gentle slow drift forward, dreamlike humid haze, no recognizable objects, no people, no hands, no text, no numbers, no logos, no legible characters, no buildings, no roads, no vehicles, no power lines
```

### clip4（25.2〜31.5秒 / 夜明け前の空）
```text
Vertical 9:16 cinematic shot, the sky before dawn shifting from deep blue to pale grey, thin clouds drifting slowly, very slow tilt up, quiet and still mood, no people, no hands, no text, no numbers, no logos, no legible characters, no buildings, no rooftops, no roads, no vehicles, no power lines
```

### clip5（31.5〜36.0秒 / 静かな夜明けの山並み）
```text
Vertical 9:16 cinematic shot, calm mountain range at first light, layers of ridges fading into pale mist, very slow push in, serene and precise mood, no people, no hands, no text, no numbers, no logos, no legible characters, no buildings, no roads, no vehicles, no power lines
```

### clip6（36.0〜41.8秒 / 朝焼け・締め）
```text
Vertical 9:16 cinematic shot, warm sunrise sky over a snowy-free mountain silhouette, orange and pink light spreading slowly, very slow push in, hopeful closing mood, no people, no hands, no text, no numbers, no logos, no legible characters, no buildings, no roads, no vehicles, no power lines
```

---

## 8. 1日に降った雨の最大は？（`heaviest_rain_hakone`・台本のみ・2026-12-20 追加）

保存先: `assets/heaviest_rain_hakone/video/clip1.mp4` 〜 `clip6.mp4`（**シーン2（3.5〜11秒）はランキング表のフリップなのでクリップ不要**）

**7シーンを6クリップで回す**（8秒×6＝48クレジット見込み・360pは1秒1クレジット）。実尺は描画時に確定する。

| クリップ | 使うシーン |
| --- | --- |
| clip1 | 0〜3.5秒（冒頭・激しい雨の山並み） |
| clip2 | 11〜17秒（雨に煙る森林） |
| clip3 | 17〜23.5秒（雨の谷あい） |
| clip4 | 23.5〜29.5秒（雨上がりの空） |
| clip5 | 29.5〜34秒（静かな雨の山） |
| clip6 | 34〜38秒（雨上がりの夕暮れ・締め） |

### clip1（0〜3.5秒 / 冒頭・激しい雨）
```text
Vertical 9:16 cinematic shot, heavy rain falling over a dark mountain ridge, dense curtains of rain drifting across the frame, deep grey-blue tones, very slow push in, intense and heavy atmosphere, no people, no hands, no text, no numbers, no logos, no legible characters, no buildings, no roads, no vehicles, no power lines
```

### clip2（11〜17秒 / 雨に煙る森林）
```text
Vertical 9:16 cinematic shot, a misty forest slope in steady rain, water dripping from dark evergreen branches, soft fog between the trees, very slow lateral pan, calm and cold mood, no people, no hands, no text, no numbers, no logos, no legible characters, no buildings, no roads, no vehicles, no power lines
```

### clip3（17〜23.5秒 / 雨の谷あい）
```text
Vertical 9:16 cinematic shot, a mountain valley under falling rain, layers of wet ridges fading into mist, low clouds moving slowly, very slow push in, muted greens and greys, no people, no hands, no text, no numbers, no logos, no legible characters, no buildings, no roads, no vehicles, no power lines
```

### clip4（23.5〜29.5秒 / 雨上がりの空）
```text
Vertical 9:16 cinematic shot, the sky clearing after rain over a quiet ridge, pale light breaking through thinning clouds, very slow tilt up, quiet relief in the mood, no people, no hands, no text, no numbers, no logos, no legible characters, no buildings, no roads, no vehicles, no power lines
```

### clip5（29.5〜34秒 / 静かな雨の山）
```text
Vertical 9:16 cinematic shot, steady rain easing over a calm mountain slope, soft mist drifting between the ridges, deep muted tones, very slow lateral pan, still and reflective mood, no people, no hands, no text, no numbers, no logos, no legible characters, no buildings, no roads, no vehicles, no power lines
```

### clip6（34〜38秒 / 雨上がりの夕暮れ・締め）
```text
Vertical 9:16 cinematic shot, warm evening light after rain, wet mountain silhouette against a soft orange and grey sky, very slow push in, peaceful closing mood, no people, no hands, no text, no numbers, no logos, no legible characters, no buildings, no roads, no vehicles, no power lines
```

---

## 9. 10分間に降った雨の最大は？（`heaviest_10min_rain`・台本のみ・2026-12-20 追加）

保存先: `assets/heaviest_10min_rain/video/clip1.mp4` 〜 `clip6.mp4`（**シーン2（3.5〜10.5秒）はランキング表のフリップなのでクリップ不要**）

**7シーンを6クリップで回す**（8秒×6＝48クレジット見込み・360pは1秒1クレジット）。

| クリップ | 使うシーン |
| --- | --- |
| clip1 | 0〜3.5秒（冒頭・激しい雨の山） |
| clip2 | 10.5〜16.5秒（雨の山肌） |
| clip3 | 16.5〜23秒（強い雨） |
| clip4 | 23〜29秒（雨の谷あい） |
| clip5 | 29〜34秒（雨上がりの空） |
| clip6 | 34〜37秒（雨に洗われた夕暮れ・締め） |

### clip1（0〜3.5秒 / 冒頭・激しい雨の山）
```text
Vertical 9:16 cinematic shot, heavy rain sweeping across a dark mountain slope, thick curtains of rain in the air, deep grey-blue tones, very slow push in, intense and heavy atmosphere, no people, no hands, no text, no numbers, no logos, no legible characters, no buildings, no roads, no vehicles, no power lines
```

### clip2（10.5〜16.5秒 / 雨の山肌）
```text
Vertical 9:16 cinematic shot, rain-soaked mountain slope, wet dark stone, low mist drifting, very slow lateral pan, cold and wet mood, no people, no hands, no text, no numbers, no logos, no legible characters, no buildings, no roads, no vehicles, no power lines
```

### clip3（16.5〜23秒 / 強い雨）
```text
Vertical 9:16 cinematic shot, torrential rain falling straight down over dark trees, muted greens and greys, very slow push in, overwhelming and heavy mood, no people, no hands, no text, no numbers, no logos, no legible characters, no buildings, no roads, no vehicles, no power lines
```

### clip4（23〜29秒 / 雨の谷あい）
```text
Vertical 9:16 cinematic shot, steady rain over a misty mountain slope, soft fog drifting between dark ridges, very slow push in, quiet mood, no people, no hands, no text, no numbers, no logos, no legible characters, no buildings, no roads, no vehicles, no power lines
```

### clip5（29〜34秒 / 雨上がりの空）
```text
Vertical 9:16 cinematic shot, the sky softening after rain, pale grey clouds slowly parting over a dark ridge, very slow tilt up, calm relief in the mood, no people, no hands, no text, no numbers, no logos, no legible characters, no buildings, no roads, no vehicles, no power lines
```

### clip6（34〜37秒 / 雨に洗われた夕暮れ・締め）
```text
Vertical 9:16 cinematic shot, damp evening light after rain, dark mountain silhouette under a soft amber and grey sky, very slow push in, quiet closing mood, no people, no hands, no text, no numbers, no logos, no legible characters, no buildings, no roads, no vehicles, no power lines
```

---

## 10. 1時間に降った雨の最大は？（`heaviest_1h_rain`・台本のみ・2026-12-20 追加）

保存先: `assets/heaviest_1h_rain/video/clip1.mp4` 〜 `clip6.mp4`（**シーン2（3.5〜10.5秒）はランキング表のフリップなのでクリップ不要**）

**7シーンを6クリップで回す**（8秒×6＝48クレジット見込み・360pは1秒1クレジット）。

| クリップ | 使うシーン |
| --- | --- |
| clip1 | 0〜3.5秒（冒頭・激しい雨の山） |
| clip2 | 10.5〜17秒（雨の山肌） |
| clip3 | 17〜22.5秒（南の海と雨） |
| clip4 | 22.5〜28.5秒（雨に煙る山） |
| clip5 | 28.5〜33秒（雨上がりの空） |
| clip6 | 33〜36秒（雨に洗われた夕暮れ・締め） |

### clip1（0〜3.5秒 / 冒頭・激しい雨の山）
```text
Vertical 9:16 cinematic shot, heavy rain falling over a dark mountain slope, thick curtains of rain drifting through the air, deep grey-blue tones, very slow push in, intense and heavy atmosphere, no people, no hands, no text, no numbers, no logos, no legible characters, no buildings, no roads, no vehicles, no power lines
```

### clip2（10.5〜17秒 / 雨の山肌）
```text
Vertical 9:16 cinematic shot, rain running over a dark mountain slope, wet stone and low mist drifting, very slow lateral pan, cold and wet mood, no people, no hands, no text, no numbers, no logos, no legible characters, no buildings, no roads, no vehicles, no power lines
```

### clip3（17〜22.5秒 / 南の海と雨）
```text
Vertical 9:16 cinematic shot, warm rain falling over a featureless distant ocean, no visible coastline or land, soft grey-green tones, sea mist blending with rain, very slow push in, humid and heavy mood, no people, no hands, no text, no numbers, no logos, no legible characters, no boats, no buildings, no roads, no vehicles, no power lines
```

### clip4（22.5〜28.5秒 / 雨に煙る山）
```text
Vertical 9:16 cinematic shot, steady rain over a misty mountain slope, soft fog drifting between dark ridges, very slow push in, quiet mood, no people, no hands, no text, no numbers, no logos, no legible characters, no buildings, no roads, no vehicles, no power lines
```

### clip5（28.5〜33秒 / 雨上がりの空）
```text
Vertical 9:16 cinematic shot, the sky softening after rain, pale grey clouds slowly parting over a dark ridge, very slow tilt up, calm relief in the mood, no people, no hands, no text, no numbers, no logos, no legible characters, no buildings, no roads, no vehicles, no power lines
```

### clip6（33〜36秒 / 雨に洗われた夕暮れ・締め）
```text
Vertical 9:16 cinematic shot, damp evening light after rain, dark mountain silhouette under a soft amber and grey sky, very slow push in, quiet closing mood, no people, no hands, no text, no numbers, no logos, no legible characters, no buildings, no roads, no vehicles, no power lines
```

---

## 11. 風速72.5m/sは時速何キロ？（`wind_speed_units`・台本のみ・2026-12-21 追加）

保存先: `assets/wind_speed_units/video/clip1.mp4` 〜 `clip6.mp4`（**シーン2（3.5〜10秒）はランキング表のフリップなのでクリップ不要**）

**7シーンを6クリップで回す**（8秒×6＝48クレジット見込み・360pは1秒1クレジット）。

| クリップ | 使うシーン |
| --- | --- |
| clip1 | 0〜3.5秒（冒頭・強風の山頂） |
| clip2 | 10〜16秒（流れる雲・換算の背景） |
| clip3 | 16〜22秒（荒れた海・2位の室戸岬） |
| clip4 | 22〜28秒（風の吹く稜線・注記） |
| clip5 | 28〜32.5秒（風下の空） |
| clip6 | 32.5〜36秒（夕暮れの山・締め） |

### clip1（0〜3.5秒 / 冒頭・強風の山頂）
```text
Vertical 9:16 cinematic shot, gale-force wind streaming over a dark mountain summit, clouds rushing sideways, snow and mist torn into streaks, very slow push in, intense and cold atmosphere, no people, no hands, no text, no numbers, no logos, no legible characters, no buildings, no roads, no vehicles, no power lines
```

### clip2（10〜16秒 / 流れる雲・換算の背景）
```text
Vertical 9:16 cinematic shot, fast-moving clouds streaming across a pale winter sky above a dark ridge, strong wind shaping their edges, very slow lateral pan, crisp and clear mood, no people, no hands, no text, no numbers, no logos, no legible characters, no buildings, no roads, no vehicles, no power lines
```

### clip3（16〜22秒 / 荒れた海・2位の室戸岬）
```text
Vertical 9:16 cinematic shot, rough grey sea breaking against dark rocks, white spray torn by strong wind, overcast sky, very slow push in, raw and cold atmosphere, no people, no hands, no text, no numbers, no logos, no legible characters, no boats, no buildings, no roads, no vehicles, no power lines
```

### clip4（22〜28秒 / 風の吹く稜線・注記）
```text
Vertical 9:16 cinematic shot, wind bending dark grass on a mountain ridge, low mist rushing past, deep muted tones, very slow lateral pan, exposed and quiet mood, no people, no hands, no text, no numbers, no logos, no legible characters, no buildings, no roads, no vehicles, no power lines
```

### clip5（28〜32.5秒 / 風下の空）
```text
Vertical 9:16 cinematic shot, wind-driven clouds thinning over a dark mountain slope, pale light behind them, very slow tilt up, calm after the gust, no people, no hands, no text, no numbers, no logos, no legible characters, no buildings, no roads, no vehicles, no power lines
```

### clip6（32.5〜36秒 / 夕暮れの山・締め）
```text
Vertical 9:16 cinematic shot, dark mountain silhouette at dusk with wind still moving thin clouds, warm amber fading to blue, very slow push in, quiet closing mood, no people, no hands, no text, no numbers, no logos, no legible characters, no buildings, no roads, no vehicles, no power lines
```

---

## 12. うるう年は4年に1度？（`leap_year_rule`・台本のみ・2026-12-21 追加）

保存先: `assets/leap_year_rule/video/clip1.mp4` 〜 `clip6.mp4`（**シーン5（21〜27秒）は年表のフリップなのでクリップ不要**）

**7シーンを6クリップで回す**（8秒×6＝48クレジット見込み・360pは1秒1クレジット）。実尺は 40.7 秒。

| クリップ | 使うシーン |
| --- | --- |
| clip1 | 0〜3.5秒（冒頭・巡る季節） |
| clip2 | 3.5〜7秒（空の移ろい） |
| clip3 | 7〜13.5秒（淡い光の背景） |
| clip4 | 13.5〜21秒（規則の説明の背景） |
| clip5 | 27〜31.5秒（星空・うるう秒） |
| clip6 | 31.5〜40.7秒（朝の空・締め） |

### clip1（0〜3.5秒 / 冒頭・巡る季節）
```text
Vertical 9:16 cinematic shot, warm light drifting over soft abstract shapes, hinting at the turning seasons, gentle blur, very slow push in, calm and curious mood, no people, no hands, no text, no numbers, no logos, no legible characters, no buildings, no roads, no vehicles, no power lines
```

### clip2（3.5〜7秒 / 空の移ろい）
```text
Vertical 9:16 cinematic shot, a pale sky with thin drifting clouds, the light shifting slowly from cool to warm, very slow tilt up, crisp and quiet mood, no people, no hands, no text, no numbers, no logos, no legible characters, no buildings, no roads, no vehicles, no power lines
```

### clip3（7〜13.5秒 / 淡い光の背景）
```text
Vertical 9:16 cinematic shot, soft abstract light patterns drifting in darkness, warm and cool tones blending, very slow lateral pan, thoughtful and calm mood, no recognizable objects, no people, no hands, no text, no numbers, no logos, no legible characters, no buildings, no roads, no vehicles, no power lines
```

### clip4（13.5〜21秒 / 規則の説明の背景）
```text
Vertical 9:16 cinematic shot, light through bare winter branches shifting as clouds pass, muted browns and greys, very slow push in, focused and quiet mood, no people, no hands, no text, no numbers, no logos, no legible characters, no buildings, no roads, no vehicles, no power lines
```

### clip5（27〜31.5秒 / 星空・うるう秒）
```text
Vertical 9:16 cinematic shot, a clear starry night sky, faint stars slowly becoming visible, very slow tilt up, quiet and vast mood, no people, no hands, no text, no numbers, no logos, no legible characters, no buildings, no roads, no vehicles, no power lines
```

### clip6（31.5〜40.7秒 / 朝の空・締め）
```text
Vertical 9:16 cinematic shot, soft morning light spreading across a pale open sky, blue turning warm, very slow push in, calm closing mood, no people, no hands, no text, no numbers, no logos, no legible characters, no buildings, no roads, no vehicles, no power lines
```

---

## 13. 節分はいつも2月3日？（`setsubun_date`・台本のみ・2026-12-21 追加）

保存先: `assets/setsubun_date/video/clip1.mp4` 〜 `clip6.mp4`（**シーン2（3.5〜10.5秒）は暦要項の表フリップなのでクリップ不要**）

**7シーンを6クリップで回す**（8秒×6＝48クレジット見込み・360pは1秒1クレジット）。

| クリップ | 使うシーン |
| --- | --- |
| clip1 | 0〜3.5秒（冒頭・冬の冷たい光） |
| clip2 | 10.5〜17.5秒（暗がりの暖かい光） |
| clip3 | 17.5〜24秒（冬の星空） |
| clip4 | 24〜30秒（夜空の光） |
| clip5 | 30〜34.5秒（夜明け前） |
| clip6 | 34.5〜38秒（朝の空・締め） |

### clip1（0〜3.5秒 / 冒頭・冬の冷たい光）
```text
Vertical 9:16 cinematic shot, cold blue winter light over a dark still surface, thin frost haze drifting, very slow push in, quiet and chilly mood, no people, no hands, no text, no numbers, no logos, no legible characters, no buildings, no roads, no vehicles, no power lines
```

### clip2（10.5〜17.5秒 / 暗がりの暖かい光）
```text
Vertical 9:16 cinematic shot, soft warm light glowing in deep darkness, gentle warm flicker, very slow lateral pan, intimate and calm mood, no recognizable objects, no people, no hands, no text, no numbers, no logos, no legible characters, no buildings, no roads, no vehicles, no power lines
```

### clip3（17.5〜24秒 / 冬の星空）
```text
Vertical 9:16 cinematic shot, clear winter night sky with sharp stars above a faint horizon glow, very slow tilt up, crisp and cold mood, no people, no hands, no text, no numbers, no logos, no legible characters, no buildings, no roads, no vehicles, no power lines
```

### clip4（24〜30秒 / 夜空の光）
```text
Vertical 9:16 cinematic shot, slow drifting wisps of night cloud lit faintly from below, deep blue tones, very slow lateral pan, contemplative mood, no people, no hands, no text, no numbers, no logos, no legible characters, no buildings, no roads, no vehicles, no power lines
```

### clip5（30〜34.5秒 / 夜明け前）
```text
Vertical 9:16 cinematic shot, the sky before dawn, deep indigo fading toward pale grey, a few last stars visible, very slow tilt up, quiet anticipation, no people, no hands, no text, no numbers, no logos, no legible characters, no buildings, no roads, no vehicles, no power lines
```

### clip6（34.5〜38秒 / 朝の空・締め）
```text
Vertical 9:16 cinematic shot, soft morning light spreading across a pale open sky, blue turning warm, very slow push in, calm closing mood, no people, no hands, no text, no numbers, no logos, no legible characters, no buildings, no roads, no vehicles, no power lines
```

---

## 14. 「させていただきます」は正しい敬語？（`keigo_sasete`・台本のみ・2026-12-22 追加）

保存先: `assets/keigo_sasete/video/clip1.mp4` 〜 `clip6.mp4`（**シーン2（3〜9秒）は二条件の図フリップなのでクリップ不要**）

**7シーンを6クリップで回す**（8秒×6＝48クレジット見込み・360pは1秒1クレジット）。

| クリップ | 使うシーン |
| --- | --- |
| clip1 | 0〜3秒（冒頭・墨が水に広がる） |
| clip2 | 9〜15秒（柔らかな暖色の光） |
| clip3 | 15〜21秒（包むような光） |
| clip4 | 21〜27秒（落ち着いた寒色） |
| clip5 | 27〜33秒（静かな緑の光） |
| clip6 | 33〜42秒（朝の光・締め） |

### clip1（0〜3秒 / 冒頭・墨が水に広がる）
```text
Vertical 9:16 cinematic shot, soft dark shapes slowly diffusing through clear tones, gentle swirling forms, very slow push in, quiet and thoughtful mood, no people, no hands, no text, no numbers, no logos, no legible characters, no objects, no buildings, no roads, no vehicles, no power lines
```

### clip2（9〜15秒 / 柔らかな暖色の光）
```text
Vertical 9:16 cinematic shot, soft warm light gradients blending slowly in the frame, gentle glow, very slow lateral pan, calm and polite mood, no recognizable objects, no people, no hands, no text, no numbers, no logos, no legible characters, no buildings, no roads, no vehicles, no power lines
```

### clip3（15〜21秒 / 包むような光）
```text
Vertical 9:16 cinematic shot, warm golden light softly enveloping the frame, slow drifting haze, very slow push in, gracious and gentle mood, no recognizable objects, no people, no hands, no text, no numbers, no logos, no legible characters, no buildings, no roads, no vehicles, no power lines
```

### clip4（21〜27秒 / 落ち着いた寒色）
```text
Vertical 9:16 cinematic shot, cool muted blue-grey light slowly shifting, faint drifting mist, very slow lateral pan, reserved and quiet mood, no recognizable objects, no people, no hands, no text, no numbers, no logos, no legible characters, no buildings, no roads, no vehicles, no power lines
```

### clip5（27〜33秒 / 静かな緑の光）
```text
Vertical 9:16 cinematic shot, quiet green-tinted light diffusing through haze, gentle slow movement, very slow push in, calm and thoughtful mood, no recognizable objects, no people, no hands, no text, no numbers, no logos, no legible characters, no buildings, no roads, no vehicles, no power lines
```

### clip6（33〜42秒 / 朝の光・締め）
```text
Vertical 9:16 cinematic shot, pale early light spreading gradually across the frame, soft warm tones returning, very slow push in, resolved and calm closing mood, no recognizable objects, no people, no hands, no text, no numbers, no logos, no legible characters, no buildings, no roads, no vehicles, no power lines
```


---

## 15. WSTS 半導体1.8兆ドル、なぜ2倍超？（`wsts_semiconductor_18t`・台本のみ・2026-12-22 追加）

保存先: `assets/wsts_semiconductor_18t/video/clip1.mp4` 〜 `clip6.mp4`（**全6シーンで6クリップ。シーン5は前景に自作の棒グラフを重ねる**）

**6シーンを6クリップで回す**（8秒×6＝48クレジット見込み・360pは1秒1クレジット）。

| クリップ | 使うシーン |
| --- | --- |
| clip1 | 0〜3.5秒（冒頭・青いシリコンの抽象模様） |
| clip2 | 3.5〜10.5秒（青い回路のような光の背景） |
| clip3 | 10.5〜17秒（青い円形の反射・売上高の予測） |
| clip4 | 17〜24秒（青い光の層・主因はメモリー） |
| clip5 | 24〜33秒（暗い青の光・前年比345%増と2027年） |
| clip6 | 33〜42秒（夜の青い反射・締め） |

### clip1（0〜3.5秒 / 冒頭・青いシリコンの抽象模様）
```text
Vertical 9:16 cinematic shot, close view of a smooth blue-grey circular surface with faint geometric reflections, cool blue light drifting slowly across it, very slow push in, quiet and thoughtful mood, no people, no hands, no text, no numbers, no logos, no legible characters, no recognizable objects, no buildings, no roads, no vehicles, no power lines
```

### clip2（3.5〜10.5秒 / 青い回路のような光の背景）
```text
Vertical 9:16 cinematic shot, abstract deep blue surface with faint glowing intersecting light lines, soft light sweeping slowly across the frame, very slow lateral pan, clean and calm mood, no people, no hands, no text, no numbers, no logos, no legible characters, no recognizable objects, no buildings, no roads, no vehicles, no power lines
```

### clip3（10.5〜17秒 / 青い円形の反射・売上高の予測）
```text
Vertical 9:16 cinematic shot, sparse, irregular soft blue light patches shimmering on a dark smooth surface, gentle light drifting over them, very slow pull back, calm and analytical mood, no people, no hands, no text, no numbers, no logos, no legible characters, no recognizable objects, no buildings, no roads, no vehicles, no power lines
```

### clip4（17〜24秒 / 青い光の層・主因はメモリー）
```text
Vertical 9:16 cinematic shot, layered horizontal bands of deep blue light fading into darkness, soft glowing light pulses drifting gently along the layers, very slow lateral pan, focused and quiet mood, no people, no hands, no text, no numbers, no logos, no legible characters, no recognizable objects, no buildings, no roads, no vehicles, no power lines
```

### clip5（24〜33秒 / 暗い青の光・前年比345%増と2027年）
```text
Vertical 9:16 cinematic shot, soft blue light drifting through deep darkness, faint pulsing glimmers appearing and fading slowly, very slow push in, cool and deep mood, no people, no hands, no text, no numbers, no logos, no legible characters, no recognizable objects, no buildings, no roads, no vehicles, no power lines
```

### clip6（33〜42秒 / 夜の青い反射・締め）
```text
Vertical 9:16 cinematic shot, deep night-blue light reflections shimmering slowly across a dark smooth surface, soft glow fading toward the edges, very slow pull back, resolved and calm closing mood, no people, no hands, no text, no numbers, no logos, no legible characters, no recognizable objects, no buildings, no roads, no vehicles, no power lines
```
