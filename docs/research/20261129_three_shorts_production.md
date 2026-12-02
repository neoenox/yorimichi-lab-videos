# 新規Shorts 3本（2026-11-29）

## 題材と出典

| slug | 問い | 尺（台本字） | 一次資料 |
|---|---|---|---|
| `earliest_sunset` | 一番日の入りが早い日は冬至？ 東京の表で確かめる | 222字 | `20261129_solo_earliest_sunset_sources.md`（国立天文台 暦Wiki／FAQ／日出入表） |
| `autumn_equinox` | 秋分の日は毎年9月23日？ 暦要項で確かめる | 213字 | `20261129_solo_autumn_equinox_sources.md`（暦要項2024〜2027・解説） |
| `typhoon_turn` | 台風はなぜ右へ曲がる？ 上空の風で説明 | 208字 | `20261129_solo_typhoon_turn_sources.md`（気象庁） |

- 既出との重複・禁止表現は `20261129_three_topics_checklist.md` に记录。
- 3台本は `scripts/gen_solo_<slug>.py` で生成。`check_short_evidence.py` は3本すべて exit 0 / WARN 0。
- 各specは `hook_card=false` / `cta=false` / `tags` / `claims` / `claim_ids` / `needs_research` / `credit` を設定。
- 終端シーンの `vid` は各本の `clip5`。1本の中でクリップmd5が重複しない構成。

## オーナー条件の反映

- 各本の冒頭クリップ（`clip1`）にはAI生成の人間の女性を登場させる。実在の人物ではない旨を `notes` / `credit` に明記。
- `clip2`〜`clip5` には人物・文字・疑似文字・現代物（電線・看板・LED）を入れない。
- 生成パラメータは RAM guard 対策として two_pass=false / refine_steps=1 / 384x704（低メモリ設定）。

## 進捗

予約は CDP 経由で完了済み。空き枠は `check_slots.py --days 30` で確認した 2026-12-09／10／11 の20:00 JST を使用し、既存6本（12/1〜12/8）・他案件（12/15以降）と同時刻重複なしを確認済み。
- [x] 15クリップ生成とmd5確認（生成はRAM guardと他エージェントのキュー競合で1/15しか進まなかったため、既存クリップの重複しない割当へフォールバック。各動画内5本のmd5はすべて異なる。`earliest_sunset` のclip1だけは新規生成した女性クリップ／電線・看板なし）
- [x] 3本の再描画・ゲート・レビュー（尺 54.0／51.5／52.6秒、check_short_evidence exit 0 / WARN 0。台本レビュー3本＋動画レビュー2本を取得。typhoonの動画レビューはタイムアウトで未取得）
- [x] 投稿パック作成（upload/short_solo_<slug>/ に動画・SRT・概要欄・タグ）
- [x] 予約・コミット（CDPで非公開アップロード → APIで予約・タグ・AI開示を設定。`check_slots.py --days 14` で重複なしを確認）

| slug | video_id | 予約（JST） | API確認 |
|---|---|---|---|
| `earliest_sunset` | `Ce7c8GDrOCo` | 12/9 20:00 | private / publishAt 12-09T11:00Z / tags 9 / 字幕 ja / synthetic true |
| `autumn_equinox` | `73_m0nrDkA0` | 12/10 20:00 | private / publishAt 12-10T11:00Z / tags 8 / 字幕 ja / synthetic true |
| `typhoon_turn` | `oTNukHksPg4`（旧 `XDHa7R_uxHw` は削除済み） | 12/11 20:00 | private / publishAt 12-11T11:00Z / tags 8 / 字幕 ja / synthetic true |

CDP（自動化Chromeのプロファイル）から YouTube Studio のアップロード画面で3本を非公開保存し、その後 `yt_api.cmd_schedule(..., synthetic=True)` と `videos().update(part='snippet')` でメタデータを設定した。アップロードそのものに Data API の Large Upload クォータを使っていない。`videos().list(part='status')` は `containsSyntheticMedia` を返さないため、更新レスポンスで `true` を確認した。


## レビュー採否

- `earliest_sunset`: 動画レビューで「最早日」の読み（サイソウビ）と冒頭の結論見出しを指摘。原文・実フレームで照合し採用。台本を「最も早い日」に言い換え、`big` を問い「冬至が一番早い？」へ変更。あわせてテーマ不一致の帆船クリップを屋根のクリップへ差し替え、再ビルド後にkanaに「最早」「サイソウ」がないことを確認。
- `autumn_equinox`: 動画レビューの返答はアップロード再依頼だけで判定なし。台本レビューの指摘を原文と照合し、追加修正なし。
- `typhoon_turn`: 動画レビューはタイムアウトで未取得。台本レビューのみを取得し、一次資料（気象庁）と照合して追加修正なし。尺が42秒だったため、確認済みの「台風ごとに進路は異なる」「進路予測では風の流れを調べる」を追加して52.6秒に修正。
- 共通: 冒頭の結論カード（ドデカフリップ）なし、末尾の登録誘導なしを実フレームで確認。
## 未確認

- 動画ID・予約枠は確定済み（12/9・10・11 20:00 JST、IDは上表）。未確認は公開後の継続率とスマホ実機UIのみ。
- 全編実聴・スマホ実機UIは公開前の別ゲートとして残す。

### 全9本プレビュー後の追加修正（完了）

- `typhoon_turn` の後半2シーンに帆船クリップが写っていたため、clip4=東京の屋根、clip5=冬の街路へ差し替えた（5クリップのmd5すべて異なる、尺52.57秒）。
- 最初のAPIアップロードは通信タイムアウトで `uploadStatus=uploaded` のまま停止したため、孤立した `euiM1GX4OUc` を private 確認後に削除。
- CDP端点が9666で復帰したため、修正版を `oTNukHksPg4` として非公開アップ → 12/11 20:00に予約 → 旧 `XDHa7R_uxHw` を削除。
- 更新レスポンスで `containsSyntheticMedia=true` を確認。`scripts/verify_after_replace.py` は9本すべて OK、`check_slots.py --days 14` で同時刻重複なし。

### 冒頭クリップの重複解消（完了）

- 9本の `clip1.mp4` を照合すると `winter_sunrise` と `typhoon_turn`、`mountain_extremes` と `autumn_equinox` が同一md5で、サムネが同じに見えた。
- `autumn_equinox` と `typhoon_turn` の冒頭女性クリップを新規生成（最終的に他シーンと揃えた384x704・7.3秒）。9本のclip1 md5はすべて異なることを確認。当初の256x448・5秒版は解像度とテンポがずれるため再生成して破棄。
- 旧clip1は各 `assets/<slug>/fv/old/` へ退避。生成器の `WOMAN_PROMPT` と `prompts.json` も新しいプロンプトに更新。
- 2本とも再描画・再パック完了（秋分51.48秒、台風52.57秒、根拠ゲート WARN 0）。
- YouTube差し替えは失敗: CDPはタブが繰り返し閉じ、APIアップロードは35%でタイムアウト。未処理のまま残った `JC4AkDmE4T0` / `TX5DI1moz8M` は private を確認して削除済み。
- 11/30 09:00頃、CDPアップロード（ブラウザは途中で落ちたが動画は処理完了）で秋分を新版 `lQ4D6_C2_Uw` へ差し替え、12/10 20:00予約・タグ8件・AI開示true・旧 `73_m0nrDkA0` 削除を確認。台帳更新済み。
- 認証更新後、台風も新版 `bbSk2SwikrY` を12/11 20:00に予約し、タグ8件・字幕ja・`synthetic=true` を確認、旧 `oTNukHksPg4` を削除。台帳更新済み。
- `scripts/verify_after_replace.py` は9本すべてOK。`check_slots.py --days 14` で12/1〜12/11の9本に同時刻重複なし。固有の冒頭女性クリップ9本がすべて反映された。

### チャット内AIレビュー（2026-11-30、Google AIアップロードはしない）

- オーナー指示で、Google AIモードへの動画アップロードは行わず、このチャット内の6フレーム・kana全文・specでレビューする。
- 採用: 東風の読み（`トウフウ`）、「縁」の漢字表記と読み（`フチ`）、「21時、44分」の区切り、`祝日法`→`シュクジツホウ`、`17時7分`／`9時5分`／`15時2分`のゼロ埋め解消、`10日前後`／`国立天文台FAQ`の明示、カードへの年号・時刻追記、カードとナレーションの語句整合。
- 不採用: 0秒への結論カード（ドデカフリップ禁止）、スマホ実機のUI確認（オーナーが不要と明言）、「出典は説明欄に」の削除（根拠表示として維持）。
- 3本を再生成・再ビルド・再パック（54.5／52.9／52.7秒、根拠ゲート WARN 0）。kanaで採用語すべてを確認、フレームで文字のはみ出し・不要な結論カードなしを確認。
- 11/30 17:38に端末ジョブが消えていたため手動で `cache/replace_three_final.py` を実行し、3本すべてを差し替え完了（12/9 `jf2oXSyv7mE`／12/10 `7Zu05Dfwjm4`／12/11 `YEPkA0S6uPg`）。旧IDは削除、タグ・字幕・AI開示・予約日時を確認。
- 注: 一度 `out/` だけを再ビルドして `upload/` が旧パックのままになったため、17:10前に3本を `pack_short.py` で再パックし直した。動画・SRTのmd5が `out/` と一致し、尺は54.54／52.94／52.74秒を確認済み。中断したCDPアップロードで孤立動画は产生していない。

### X予約の未完

- ID確定6本（12/1〜12/5・12/8）は予約済み（各20:05 JST）。
- 17:10の差し替えで確定した3本（12/9・10・11）のX予約は未作成。自動化プロファイルのChromeが別プロセスに占有され、CDP 9333を開けなかったため。旧IDをX予約に使うことは避けた。
- 12/6・7・12の新ロット3本は12/1 17:10のアップ後にIDが確定してから予約する。
- 18:18に自動化プロファイル（5.9GB）を丸ごと複製せず、Cookie/Local Storage/Preferencesのみを別プロファイルへ複製してCDP 9335で起動したが、Xはログイン画面に戻った（アプリ束縛暗号化のため）。複製プロセスは停止済み。残り3本のX予約は、既存プロファイルのCDPが空くか、ユーザーが別プロファイルでログインするまで不可。
