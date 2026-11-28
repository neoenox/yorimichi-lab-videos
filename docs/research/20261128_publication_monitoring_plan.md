# 予約済み6本の公開後KPI監視の準備（2026-11-28）

## 目的と調査範囲

予約済み6本（初回は 2026-12-01 20:00 JST の `solo_sakoku`）について、公開直後と公開後の監視で何が取れて何が取れないかを整理した。作成時はコードとドキュメントの静的調査のみだったが、2026-11-28 17:23 JST の差し替え時に API 読み戻しを実施し、新3本の `publishAt`、旧3IDの削除、`videos().update` レスポンスの `containsSyntheticMedia=true` を確認済み（`videos().list` は当該フィールドを返さない）。下表の「公開予定」は台帳 `data/youtube_ids.json` の記録値を JST に換算したもので、API 読み戻しとも一致している。

根拠としたファイル: `scripts/yt_api.py`、`scripts/solo_schedule.py`、`scripts/check_published.py`、`scripts/check_publish.py`、`scripts/collect_stats.py`、`scripts/attach_captions.py`、`scripts/_wait_processed.py`、`scripts/preflight_replace.py`、`data/youtube_ids.json`、`docs/SHORTS_PRODUCTION_NOTES.md`、`docs/PRODUCTION_CYCLE.md`、`docs/SOLO_SHORT_PROCEDURE.md`、`docs/ANALYSIS_2026-11-01_long_zero_views.md`、および既存の記録 `docs/research/20261128_four_shorts_production.md` / `20261127_person_experiment_build.md` / `20261127_person_experiment_reviews.md` / `20261127_shorts_competitor_survey.md` / `data/studio_notes.md`。

## 1. 対象6本（台帳 `data/youtube_ids.json:1772-1819`）

| # | 台帳キー | video_id | 公開予定（JST） | publishAt（UTC／台帳記録） | 備考 |
|---|---|---|---|---|---|
| 1 | `short_solo_sakoku` | `_MyERLN94-c` | 2026-12-01(火) 20:00 | `2026-12-01T11:00:00Z` | 人物あり版。初回公開 |
| 2 | `short_solo_hinoeuma` | `CKuwF7lJpog`（旧 `xjgG6JdyME8` は削除済み） | 2026-12-02(水) 20:00 | `2026-12-02T11:00:00Z` | 人物なし版。上と対の比較実験 |
| 3 | `short_solo_cold_bath` | `MwRrMU8NGw0` | 2026-12-03(木) 20:00 | `2026-12-03T11:00:00Z` | 2026-11-28 制作の4本 |
| 4 | `short_solo_winter_sunrise` | `DcnTyCM8KMk` | 2026-12-04(金) 20:00 | `2026-12-04T11:00:00Z` | 同上 |
| 5 | `short_solo_edo_soba` | `Awcs4EE0NzY`（旧 `RBvI_H3J5vo` は削除済み） | 2026-12-05(土) 20:00 | `2026-12-05T11:00:00Z` | 同上 |
| 6 | `short_solo_mountain_extremes` | `eFBN1EDGa78`（旧 `H34gTvrXkEI` は削除済み） | 2026-12-08(火) 20:00 | `2026-12-08T11:00:00Z` | 同上 |

台帳上の6本はいずれも `privacy: "private"`、`via: "api"`、`superseded: []`。差し替え3本は旧IDが `deleted` に移動済み。UTC→JST は +9時間で、`cmd_schedule()` も同じ換算を使う（`scripts/yt_api.py:257-270`）。予約後も `privacyStatus` は `private` のままで、`publishAt` に UTC が入る（`docs/SHORTS_PRODUCTION_NOTES.md:166-175`）。

## 2. 既存コマンドで取得できる情報

すべて**実行例のみ**。この計画の作成では実行していない。

| 取得候補 | 実在するコマンド／コード | 取れる項目 | 注意 |
|---|---|---|---|
| 公開状態・privacy・予約時刻 | `python scripts/check_published.py short_solo_sakoku short_solo_hinoeuma ...`（`scripts/check_published.py:1-27`） | `privacyStatus`、`publishAt`、再生数、コメント数。予約時刻を過ぎたのに `private` なら「要確認」と表示 | 台帳キーを渡す。読み取り専用。`docs/SOLO_SHORT_PROCEDURE.md:296` は予約時刻の5分後の実行を求めている |
| privacy・タイトル・予約日時・再生数・高評価・尺 | `python scripts/yt_api.py list`／`python scripts/yt_api.py stats`（`scripts/yt_api.py:273-298`） | `list`: ID / privacy / タイトル。`stats`: 公開日時（JST）/ privacy / viewCount / likeCount / duration | 全チャンネル対象。6本だけを指定するオプションは無い |
| uploadStatus | `python scripts/_wait_processed.py <video_id>`（`scripts/_wait_processed.py:1-10`）、`scripts/solo_schedule.py:22-25` | `status.uploadStatus`（`processed` 等）と `contentDetails.duration` | 専用の監視コマンドではなく、アップ後の待ち合わせ用ポーラー。6本まとめての表示コマンドは無い |
| 再生回数・コメント・高評価の時系列 | `python scripts/collect_stats.py`（`scripts/collect_stats.py:34-56`）、`--report`（同 `:68-88`） | viewCount / likeCount / commentCount / privacy / 公開からの時間を `data/channel_stats.jsonl` に追記 | 追記というローカル書き込みを伴うため本担当では未実行。`--report` はログのみで API 不要。`current_videos()` は `browser_uploads.txt` と一部の台帳キーを見るため、**今回の6本はそのままでは対象外** |
| 説明欄 | `scripts/check_publish.py` の `fetch()`（`scripts/check_publish.py:38-61`）が `videos().list(part='status,snippet')` で `snippet.description` を取得 | privacy / publishAt / 概要欄 | `--check` は `EXPECTED`（古い11月の予約）と照合するため6本へそのまま使うと誤判定の恐れ。`--write` は `data/publish_snapshot.json` を書き換える。6本の説明欄を表示する専用コマンドは無い |
| 字幕の有無 | `captions().list(part='snippet', videoId=...)` を使う既存コード: `scripts/attach_captions.py:27-31`、`scripts/finish_pending.py:31`、`scripts/daily_quota_run.py:81` | 日本語トラック (`language == 'ja'`) の存在と ID | **監視用の読み取り専用コマンドは無い**。`attach_captions.py` は無い場合に `captions().insert` する（書き込み）ため、監視目的で実行してはいけない |
| サムネイル | 取得コマンドなし。設定は `thumbnails().set` のみ（`scripts/yt_api.py:156-158`、`165-201`） | — | 6本の投稿パックには `thumbnail.jpg` が無い（例: `upload/short_solo_sakoku/` は `tags.txt` / `title.txt` / `description.txt` / `subtitles_ja.srt`）ため、アップロード時に設定処理は走らない。`scripts/preflight_replace.py:208-216` は YouTube ではなくローカルのパック内画像の存在・ハッシュ照合 |

```bash
# 公開時刻の5分後などに使う想定（未実行。読み取り専用）
python scripts/check_published.py short_solo_sakoku short_solo_hinoeuma \
  short_solo_cold_bath short_solo_winter_sunrise short_solo_edo_soba \
  short_solo_mountain_extremes

# 全体の再生数・高評価・尺を見る場合（未実行）
python scripts/yt_api.py stats
```

## 3. 未実装／既存の API コマンドでは取れない情報

| 取得候補 | 状況 | 根拠・代替手段 |
|---|---|---|
| 平均継続時間（averageViewDuration） | **未実装**。YouTube Data API の `videos().list` には無く、Analytics API（`youtubeAnalytics`）の実装は `scripts/` に存在しない | `scripts/collect_stats.py:4-5` に「Data API では取れない（Analytics API の権限が未承認）」と明記。Studio のアナリティクスを手で読み `data/studio_notes.md` へ追記する運用（同ファイル、 `docs/PRODUCTION_CYCLE.md:65`） |
| 継続率（Studio の「視聴を継続」／Stayed to watch）・視聴維持率グラフ | **未実装**。主指標だが API コマンドが無い。Analytics API の `averageViewPercentage` 等に近い指標はあっても、Studio 表示の継続率そのものを返すコマンドは無い | `docs/SHORTS_PRODUCTION_NOTES.md:5-24`、`docs/research/20261127_shorts_competitor_survey.md:50-78`。現状はオーナーが Studio で読んだ値を記録する（`docs/SHORTS_PRODUCTION_NOTES.md:7` も「私が Studio へアクセスして取得した値ではない」と明記） |
| インプレッション数・CTR | **未実装**。Analytics API の承認が必要 | `docs/ANALYSIS_2026-11-01_long_zero_views.md:147` |
| 流入元・検索語・登録者数の変化・維持率の山と谷 | **未実装**。Studio 画面の手読みが必要 | `data/studio_notes.md:2` の書式（日付 / key / 視聴 / 平均視聴時間 / 平均視聴率 / 視聴者維持の山と谷 / 気づき）、`docs/ANALYSIS_2026-11-01_long_zero_views.md:149` |
| サムネイルのYouTube側の設定値を読むコマンド | **未実装**。書き込み (`thumbnails().set`) のみ存在 | `scripts/yt_api.py:156-158`。Shorts はフィード上でサムネイルを選ばないため、監視の優先度は低い |
| 6本の説明欄・字幕有無を一括表示する専用コマンド | **未実装**。内部で取得するコードはあるが、監視向けの CLI ではない | `scripts/check_publish.py:38-61`、`scripts/attach_captions.py:27-31` |
| 投稿可・スマホ実機のUI被り・全編実聴・連続再生 | API では取得不可。公開前QA（別担当）のゲート | `docs/SHORTS_PRODUCTION_NOTES.md:28-54`、`docs/research/20261128_four_shorts_production.md:38-43` |

## 4. 公開前に準備できること／公開後しかできないこと

### 公開前に準備できること（API 書き込みなし）

1. 上表の6本の台帳キー・video_id・JST/UTC を固定し、公開時刻ごとの確認枠を決める（12/1, 12/2, 12/3, 12/4, 12/5, 12/8 の各 20:05 JST）。
2. 公開直後に使うコマンドを `check_published.py <6キー>` に決める。読み取り専用で、予約時刻を過ぎたのに `private` のままであることを検出できる（`scripts/check_published.py:20-24`）。
3. 記録先と項目名を確定する（第5節）。数値の一次記録は `data/studio_notes.md`（48時間後・7日後）と `data/channel_stats.jsonl`、判断の記録は `docs/research/` の追記、という役割分担を明示する。
4. 比較実験の対を固定する: `solo_sakoku`（人物あり）対 `solo_hinoeuma`（人物なし）。主指標は継続率、補助は視聴回数、別題材なので「傾向を見る」実験として扱う（`docs/research/20261127_shorts_competitor_survey.md:88-96`）。
5. 判定のベースラインを記録する: 直近5本の継続率 14.55〜22.62%（平均約19.5%）、暫定目標は次回5本の平均22%以上、2週間分の傾向で判断（`docs/SHORTS_PRODUCTION_NOTES.md:5-24`、競合調査 `:78`）。冬の息（ループ再生）は例外扱い。
6. 「API で取れる値」と「Studio からオーナーが読む値」を記録欄で分け、後者を私が取得したと書かないルールを共有する。

### 公開後しかできないこと

- `privacyStatus` が `public` になったこと／予約時刻を過ぎても `private` のままではないことの実確認（`check_published.py`）。
- `viewCount` / `commentCount` / `likeCount` の実測と、公開からの経過時間ごとの推移。
- Studio の「視聴を継続」率、平均視聴時間、維持率グラフの山と谷、流入元、検索語、登録者数の変化（48時間後・7日後）。
- 人物あり／なしの継続率の比較と、暫定目標22%に対する判定。サンプルが少ないため1本ずつの一喜一憂はしない。
- スマホ実機での下部字幕の配置・UI被りの実確認（`docs/research/20261128_four_shorts_production.md:41` の保留事項）。

## 5. 記録先と追記項目の提案

既存ファイルを上書きせず、次の追記先を使う。**本担当はこれらのファイルも変更していない。**

| 記録する内容 | 追記先（既存ファイル） | 提案する見出し／項目名 |
|---|---|---|
| 6本の公開確認と KPI のサマリ | `docs/research/20261128_four_shorts_production.md` | 末尾「未確認・保留」の後に `## 公開後KPI（追記・2026-12-01以降）`。列: `公開時刻(JST) / 確認時刻 / 台帳キー / video_id / privacy / publishAt / viewCount / commentCount / 平均視聴時間 / 継続率(Studio) / 維持率の山と谷 / 流入元 / 数値の出典 / 判定`。「公開後の継続率（主指標）。予約時刻後のKPI確認は未実施。」(`:42`) をこの節で更新する |
| 人物あり／なし比較の実測 | `docs/research/20261127_person_experiment_build.md` | 「未確認・保留（更新）」の `投稿・予約後の継続率の実測（12/1・12/2の公開後）` を更新する形で `## 比較実験の実測（2026-12-01/02 公開後）`。列: `slug / 人物 / 継続率 / 視聴回数 / 平均視聴時間 / 確認日 / 出典 / 考察（題材差と人物差は分離できない旨）` |
| 比較実験の設計・判定基準の追跡 | `docs/research/20261127_person_experiment_reviews.md`、`docs/research/20261127_shorts_competitor_survey.md` | 前者は「確認した範囲と未確認」の `未確認: ... スマホ実機のUI被り、連続視聴、全編の実聴` を更新。後者は「検証中の仮説」および「効果判定の基準（暫定）」(`:78`) に `## 効果判定の追記（2026-12-01以降）` を足し、22%目標との差分を記録 |
| 数値の一次データ（Studio） | `data/studio_notes.md` | 既存書式を維持: `日付 / key / 視聴 / 平均視聴時間 / 平均視聴率 / 視聴者維持の山と谷 / 気づき`。6本分は48時間後・7日後に追記 |
| 数値の一次データ（Data API） | `data/channel_stats.jsonl` | `scripts/collect_stats.py` の追記形式（`t / key / id / privacy / views / likes / comments / hours`）に合わせる。ただし現状の `current_videos()` は今回の6本を対象にしていないため、そのまま実行しても6本分は入らない（第2節の注意） |

## 6. 未実施・限界

- `yt_api.py` をはじめとする API コマンドは一切実行していない。したがって「現在も private か」「予約が残っているか」は台帳記録からの推測であり、公開直前の実態確認は別途必要。
- 平均継続時間・継続率・維持率グラフは、この計画だけでは取得できない。オーナーが Studio で読んで提供する値を待つ必要がある。
- `check_publish.py --check` の `EXPECTED` は古い予約のハードコードなので、6本の監視にそのまま使わない。
- `collect_stats.py` はローカルファイルへの追記を伴う。本担当の変更範囲はこの報告書1ファイルのみで、ほかのファイルは変更していない。
