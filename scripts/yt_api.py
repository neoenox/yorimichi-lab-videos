"""YouTube Data API で、upload/<pack>/ を「非公開」でアップロードする。

使い方:
  python scripts/yt_api.py auth                 # 初回のみ。ブラウザで寄り道ラボのアカウントを承認
  python scripts/yt_api.py whoami               # 認証中のチャンネルを表示
  python scripts/yt_api.py upload 03_ninja_myths [--dry] [--new-version]   # 動画・サムネ・字幕を非公開で登録（作り直したときは --new-version。旧IDは superseded に残す）
  python scripts/yt_api.py schedule <動画ID> "2026-10-23 19:00"   # 公開予約（日本時間。許可を得てから）
  python scripts/yt_api.py delete-superseded    # 作り直しで不要になった旧版（非公開のものだけ）を削除
  python scripts/yt_api.py list                 # チャンネルの動画と公開状態
  python scripts/yt_api.py stats --csv data/short_ledger.csv   # 計測台帳 CSV を更新（手入力列は保持）
  python scripts/yt_api.py due48                # 48時間の継続率を記入する時期に来た動画を列挙

方針: このスクリプトは公開しない（privacyStatus は常に private）。公開は人が Studio で行う。
認証情報は secrets/（git管理外）。アップロード済みは data/youtube_ids.json に記録し、二重投稿を防ぐ。
"""
import json
import socket as _socket
import sys
from pathlib import Path

_orig_gai = _socket.getaddrinfo


def _gai_v6_first(*a, **k):
    """この環境ではIPv4でYouTube APIに接続できない時があるので、IPv6を先に試す。"""
    r = _orig_gai(*a, **k)
    return sorted(r, key=lambda x: 0 if x[0] == _socket.AF_INET6 else 1)


_socket.getaddrinfo = _gai_v6_first

R = Path(__file__).resolve().parents[1]
SEC = R / 'secrets'
CLIENT = SEC / 'client_secret.json'
TOKEN = SEC / 'token.json'
IDS = R / 'data' / 'youtube_ids.json'
CHANNEL_ID = 'UCN_do9fcssctmkrNsRWOO9A'  # 寄り道ラボ
SCOPES = ['https://www.googleapis.com/auth/youtube.upload',
          'https://www.googleapis.com/auth/youtube.force-ssl']
CATEGORY = '27'  # Education


def creds():
    from google.auth.transport.requests import Request
    from google.oauth2.credentials import Credentials
    c = Credentials.from_authorized_user_file(str(TOKEN), SCOPES) if TOKEN.exists() else None
    if c and c.expired and c.refresh_token:
        c.refresh(Request())
        TOKEN.write_text(c.to_json(), encoding='utf8')
    if not c or not c.valid:
        sys.exit('未認証です。先に: python scripts/yt_api.py auth')
    return c


def service():
    from googleapiclient.discovery import build
    return build('youtube', 'v3', credentials=creds())


def cmd_auth():
    from google_auth_oauthlib.flow import InstalledAppFlow
    if not CLIENT.exists():
        sys.exit(f'{CLIENT} がありません（Google Cloud で作成した OAuth クライアントJSONを置く）')
    flow = InstalledAppFlow.from_client_secrets_file(str(CLIENT), SCOPES)
    c = flow.run_local_server(port=0, prompt='consent',
                              authorization_prompt_message='ブラウザで寄り道ラボのアカウントを選んで承認してください')
    TOKEN.write_text(c.to_json(), encoding='utf8')
    cmd_whoami()


def mine(yt):
    return yt.channels().list(part='id,snippet', mine=True).execute().get('items', [])


def cmd_whoami():
    items = mine(service())
    for it in items:
        print(it['id'], it['snippet']['title'])
    if not any(it['id'] == CHANNEL_ID for it in items):
        print(f'!! 寄り道ラボ({CHANNEL_ID})ではありません。個人チャンネルへは上げません。auth をやり直してください')


def load_ids():
    if not IDS.exists():
        return {}
    try:
        return json.loads(IDS.read_text(encoding='utf8'))
    except json.JSONDecodeError as e:
        # 壊れた台帳を黙って {} で上書きしないよう、はっきり止める
        raise SystemExit(f'台帳の JSON が壊れています: {IDS}（{e}）') from e


def save_ids_atomic(ids):
    """台帳の既存ファイルを途中書き込みで壊さないよう原子的に保存する。"""
    import os
    import tempfile

    IDS.parent.mkdir(parents=True, exist_ok=True)
    temp_name = None
    try:
        with tempfile.NamedTemporaryFile(
            mode='w', encoding='utf8', newline='\n', dir=IDS.parent,
            prefix=IDS.name + '.', suffix='.tmp', delete=False
        ) as temp:
            temp_name = temp.name
            json.dump(ids, temp, ensure_ascii=False, indent=1)
            temp.flush()
            os.fsync(temp.fileno())
        os.replace(temp_name, IDS)
    finally:
        if temp_name is not None:
            Path(temp_name).unlink(missing_ok=True)


def cmd_upload(pack, dry=False, new_version=False):
    from googleapiclient.http import MediaFileUpload
    d = R / 'upload' / pack
    title = (d / 'title.txt').read_text(encoding='utf8').strip()
    desc = (d / 'description.txt').read_text(encoding='utf8').strip()
    tags = [t.strip() for t in (d / 'tags.txt').read_text(encoding='utf8').split(',') if t.strip()]
    assert len(title) <= 100, f'タイトルが{len(title)}字'
    assert len(desc) <= 5000, f'概要欄が{len(desc.encode("utf8"))}バイト'
    assert sum(len(t) for t in tags) <= 480, 'タグが長すぎる'
    assert '<' not in title + desc and '>' not in title + desc, '概要欄/タイトルに < > は使えない'
    ids = load_ids()
    if pack in ids and not new_version:
        sys.exit(f'{pack} は登録済み: {ids[pack]["video_id"]}（二重投稿を防ぐため中止。作り直した動画を別IDで上げるなら --new-version）')
    print(f'{pack}: 「{title}」 tags={len(tags)} desc={len(desc.encode("utf8"))}B')
    if dry:
        return
    yt = service()
    if not any(it['id'] == CHANNEL_ID for it in mine(yt)):
        sys.exit('認証中のチャンネルが寄り道ラボではありません。中止')
    body = {'snippet': {'title': title, 'description': desc, 'tags': tags, 'categoryId': CATEGORY,
                             'defaultLanguage': 'ja', 'defaultAudioLanguage': 'ja'},
                'status': {'privacyStatus': 'private', 'selfDeclaredMadeForKids': False,
                            'containsSyntheticMedia': False, 'embeddable': True, 'license': 'youtube'}}
    req = yt.videos().insert(part='snippet,status', body=body,
                             media_body=MediaFileUpload(str(d / 'video.mp4'), chunksize=8 * 1024 * 1024, resumable=True))
    resp = None
    import time
    fails = 0
    while resp is None:
        try:
            st, resp = req.next_chunk(num_retries=5)
        except Exception as e:  # 回線の一時的な切れ（再開可能なアップロードなので、同じ位置から再試行）
            if 'quota' in str(e).lower():
                raise  # クォータ切れは待っても直らないので、すぐ上位へ
            fails += 1
            print('  retry', fails, type(e).__name__, flush=True)
            if fails > 30:
                raise
            time.sleep(min(60, 5 * fails))
            continue
        if st:
            print(f'  upload {int(st.progress() * 100)}%', flush=True)
    vid = resp['id']
    print('video id', vid, resp['status']['privacyStatus'])
    previous = ids.get(pack, {})
    ids[pack] = {'video_id': vid, 'privacy': resp['status']['privacyStatus'], 'via': 'api',
                     'superseded': previous.get('superseded', []) + ([previous['video_id']] if previous.get('video_id') else []),
                     'deleted': previous.get('deleted', [])}
    # アップロード済みIDを失わないよう原子的に記録する（失敗時は表示したIDを手動で復旧）。
    save_ids_atomic(ids)
    if (d / 'thumbnail.jpg').exists():
        yt.thumbnails().set(videoId=vid, media_body=MediaFileUpload(str(d / 'thumbnail.jpg'))).execute()
        print('thumbnail ok')
    if (d / 'subtitles_ja.srt').exists():
      yt.captions().insert(part='snippet', body={'snippet': {'videoId': vid, 'language': 'ja', 'name': '', 'isDraft': False}},
                         media_body=MediaFileUpload(str(d / 'subtitles_ja.srt'), mimetype='application/octet-stream')).execute()
      print('captions ok')


def cmd_finish(pack, vid, at=None):
    """ブラウザ（Studio）で動画本体だけを上げた場合の仕上げ。台帳に登録（旧IDは superseded へ）→ タイトル・概要欄・タグ → サムネイル → 字幕 → 公開予約（at があれば）。API枠は約2,000ユニット/本のところ、約600で済む。"""
    from googleapiclient.http import MediaFileUpload
    d = R / 'upload' / pack
    title = (d / 'title.txt').read_text(encoding='utf8').strip()
    desc = (d / 'description.txt').read_text(encoding='utf8').strip()
    tags = [t.strip() for t in (d / 'tags.txt').read_text(encoding='utf8').split(',') if t.strip()]
    assert len(title) <= 100 and len(desc) <= 5000 and '<' not in title + desc and '>' not in title + desc
    yt = service()
    if not any(it['id'] == CHANNEL_ID for it in mine(yt)):
        sys.exit('認証中のチャンネルが寄り道ラボではありません。中止')
    ids = load_ids()
    old = ids.get(pack, {}).get('video_id')
    status = {'privacyStatus': 'private', 'selfDeclaredMadeForKids': False, 'embeddable': True, 'license': 'youtube'}
    if at:
        import datetime as dt
        t = dt.datetime.strptime(at, '%Y-%m-%d %H:%M') - dt.timedelta(hours=9)
        status['publishAt'] = t.strftime('%Y-%m-%dT%H:%M:00Z')
    else:   # 予約済みの動画に finish しても、公開予約を消さない
        cur = yt.videos().list(part='status', id=vid).execute()['items'][0]['status']
        if cur.get('publishAt'):
            status['publishAt'] = cur['publishAt']
    yt.videos().update(part='snippet,status', body={'id': vid, 'snippet': {'title': title, 'description': desc, 'tags': tags, 'categoryId': CATEGORY,
                       'defaultLanguage': 'ja', 'defaultAudioLanguage': 'ja'}, 'status': status}).execute()
    print('metadata ok', status.get('publishAt', ''))
    if (d / 'thumbnail.jpg').exists():
        yt.thumbnails().set(videoId=vid, media_body=MediaFileUpload(str(d / 'thumbnail.jpg'))).execute()
        print('thumbnail ok')
    if (d / 'subtitles_ja.srt').exists():
        yt.captions().insert(part='snippet', body={'snippet': {'videoId': vid, 'language': 'ja', 'name': '', 'isDraft': False}},
                             media_body=MediaFileUpload(str(d / 'subtitles_ja.srt'), mimetype='application/octet-stream')).execute()
        print('captions ok')

    # API の全工程が完了するまで旧版を削除候補にしない。
    if old != vid:
        ids[pack] = {'video_id': vid, 'privacy': 'private', 'via': 'browser',
                         'superseded': ids.get(pack, {}).get('superseded', []) + ([old] if old else []),
                         'deleted': ids.get(pack, {}).get('deleted', [])}
        save_ids_atomic(ids)
        print('ledger', pack, old, '->', vid)


def cmd_delete_superseded():
    """削除成功を確認した非公開動画だけを superseded から deleted に移す。

    取得不能・削除失敗は保留し、非ゼロ終了で知らせる。台帳は原子的に保存する。
    """
    yt = service()
    if not any(it['id'] == CHANNEL_ID for it in mine(yt)):
        sys.exit('認証中のチャンネルが寄り道ラボではありません。削除を中止')
    ids = load_ids()
    pending = []
    quota_exceeded = False
    for rec in ids.values():
        for vid in list(rec.get('superseded', [])):
            try:
                items = yt.videos().list(part='status,snippet', id=vid).execute().get('items', [])
            except Exception as e:
                print('lookup failed; keep pending:', vid, type(e).__name__)
                pending.append(vid)
                if 'quota' in str(e).lower():
                    quota_exceeded = True
                    break
                continue
            if not items:
                # list() の空結果は「削除済み」と「権限なし」を区別できない。
                print('missing or inaccessible; keep pending:', vid)
                pending.append(vid)
                continue
            if items[0]['status']['privacyStatus'] != 'private':
                print('skip (not private); keep pending:', vid)
                pending.append(vid)
                continue
            try:
                yt.videos().delete(id=vid).execute()
            except Exception as e:
                print('delete failed; keep pending:', vid, type(e).__name__)
                pending.append(vid)
                if 'quota' in str(e).lower():
                    quota_exceeded = True
                    break
                continue
            print('deleted', vid, items[0]['snippet']['title'][:24])
            rec['superseded'].remove(vid)
            rec.setdefault('deleted', []).append(vid)
        if quota_exceeded:
            break

    # 成功した削除だけを、共通の原子的保存ヘルパーで記録する。
    save_ids_atomic(ids)
    if pending:
        sys.exit(f'削除未完了 {len(pending)} 件（台帳に保留）: {", ".join(pending)}')



def cmd_schedule(video_id, when, synthetic=None):
    """公開予約（日本時間 'YYYY-MM-DD HH:MM'）。動画は private のまま、公開日時だけ設定する。ユーザーの許可を得てから使う。"""
    import datetime
    jst = datetime.datetime.strptime(when, '%Y-%m-%d %H:%M')
    # 過去の時刻を指定すると YouTube は「今すぐ公開」に切り替えてしまう（2026-12-12 に実際に発生）。
    now_jst = datetime.datetime.now()
    if jst <= now_jst:
        sys.exit(f'中止: 指定時刻 {jst.strftime("%Y-%m-%d %H:%M")} は現在（{now_jst.strftime("%Y-%m-%d %H:%M")}）より前です。未来の時刻を指定してください')
    utc = jst - datetime.timedelta(hours=9)
    yt = service()
    if not any(it.get('id') == CHANNEL_ID for it in mine(yt)):
        sys.exit('認証中のチャンネルが寄り道ラボではありません。中止')
    cur = yt.videos().list(part='status', id=video_id).execute()['items'][0]['status']
    body = {'id': video_id, 'status': {'privacyStatus': 'private', 'publishAt': utc.strftime('%Y-%m-%dT%H:%M:%S.000Z'),
                                         'selfDeclaredMadeForKids': cur.get('selfDeclaredMadeForKids', False), 'embeddable': cur.get('embeddable', True),
                                         'license': cur.get('license', 'youtube'), 'containsSyntheticMedia': (cur.get('containsSyntheticMedia', False) if synthetic is None else synthetic)}}
    r = yt.videos().update(part='status', body=body).execute()
    print(video_id, r['status']['privacyStatus'], '公開予約(日本時間):', when, '->', r['status'].get('publishAt'))


def cmd_list():
    yt = service()
    up = yt.channels().list(part='contentDetails', mine=True).execute()['items'][0]['contentDetails']['relatedPlaylists']['uploads']
    ids = [i['contentDetails']['videoId'] for i in yt.playlistItems().list(part='contentDetails', playlistId=up, maxResults=50).execute()['items']]
    for v in yt.videos().list(part='snippet,status', id=','.join(ids)).execute()['items']:
        print(v['id'], v['status']['privacyStatus'], v['snippet']['title'])


MANUAL_COLS = ('retention_48h', 'avg_view_48h', 'api_avg_view_48h', 'studio_retention', 'headline_num', 'note')


def _duration_sec(iso):
    """PT41S / PT1M7S → 秒。"""
    import re
    m = re.match(r'PT(?:(\d+)H)?(?:(\d+)M)?(?:(\d+(?:\.\d+)?)S)?$', iso or '')
    if not m:
        return ''
    h, mi, s = (float(x) if x else 0 for x in m.groups())
    return int(round(h * 3600 + mi * 60 + s))


def write_ledger_csv(rows, path):
    """計測台帳 CSV を書く。手入力の列（MANUAL_COLS）は video_id で引き継ぐ。"""
    import csv
    import datetime
    path = Path(path)
    manual = {}
    prev = {}
    if path.exists():
        with path.open(encoding='utf-8-sig', newline='') as f:
            for r in csv.DictReader(f):
                vid = r.get('video_id')
                if vid:
                    manual[vid] = {c: r.get(c, '') for c in MANUAL_COLS}
                    prev[vid] = r
    ids = load_ids()
    slug = {}
    for k, rec in ids.items():
        slug.setdefault(rec.get('video_id'), k)
    cols = ['slug', 'video_id', 'published_jst', 'privacy', 'duration_sec', 'views',
            'likes', 'title', *MANUAL_COLS, 'measured_at']
    now = datetime.datetime.now(datetime.timezone(datetime.timedelta(hours=9))).strftime('%Y-%m-%d %H:%M')
    path.parent.mkdir(parents=True, exist_ok=True)
    kept = 0
    with path.open('w', encoding='utf-8-sig', newline='') as f:
        w = csv.DictWriter(f, fieldnames=cols)
        w.writeheader()
        for r in sorted(rows, key=lambda z: z['published']):
            m = manual.get(r['id'], {})
            kept += sum(1 for c in MANUAL_COLS if m.get(c))
            new = {'slug': slug.get(r['id'], ''), 'video_id': r['id'],
                   'published_jst': r['published'], 'privacy': r['privacy'],
                   'duration_sec': _duration_sec(r['duration']), 'views': r['views'],
                   'likes': r['likes'], 'title': r['title'],
                   **{c: m.get(c, '') for c in MANUAL_COLS}}
            old = prev.get(r['id']) or {}
            same = all(str(old.get(c, '')) == str(new[c]) for c in new if c != 'slug')
            new['measured_at'] = (old.get('measured_at') or now) if same else now
            w.writerow(new)
    print(f'台帳を書きました: {path}（{len(rows)}本 / 手入力の値を{kept}件引き継ぎ）')


def cmd_stats(csv_path=None):
    """全動画の公開予約日時(日本時間)・再生数・高評価・長さを、公開日順に表示する。

    `--csv <path>` を付けると計測台帳 CSV も書く（retention_48h など手入力の列は保持）。
    """
    import datetime
    yt = service()
    up = yt.channels().list(part='contentDetails', mine=True).execute()['items'][0]['contentDetails']['relatedPlaylists']['uploads']
    ids, tok = [], None
    while True:
        r = yt.playlistItems().list(part='contentDetails', playlistId=up, maxResults=50, pageToken=tok).execute()
        ids += [i['contentDetails']['videoId'] for i in r['items']]
        tok = r.get('nextPageToken')
        if not tok:
            break
    ids = list(dict.fromkeys(ids))  # アップロード プレイリストに同じ動画が重複して入ることがある
    rows = []
    for k in range(0, len(ids), 50):
        for v in yt.videos().list(part='snippet,status,statistics,contentDetails', id=','.join(ids[k:k + 50])).execute()['items']:
            t = v['status'].get('publishAt') or v['snippet']['publishedAt']
            jst = datetime.datetime.strptime(t[:16], '%Y-%m-%dT%H:%M') + datetime.timedelta(hours=9)
            st = v.get('statistics', {})
            rows.append({'published': jst.strftime('%Y-%m-%d %H:%M'), 'privacy': v['status']['privacyStatus'],
                             'views': st.get('viewCount', '-'), 'likes': st.get('likeCount', '-'),
                             'duration': v['contentDetails']['duration'], 'id': v['id'], 'title': v['snippet']['title']})
    if csv_path:
        write_ledger_csv(rows, csv_path)
    for r in sorted(rows, key=lambda z: z['published']):
        print(r['published'], r['privacy'], r['views'], r['likes'], r['duration'], r['id'], r['title'], sep=' | ')


def cmd_due48(csv_path='data/short_ledger.csv', done_after=48, late_after=168):
    """48時間の継続率を記入する時期に来た動画を、計測台帳から列挙する。

    `stats --csv` が書いた CSV を読み、公開から48時間を過ぎても
    retention_48h が空の行を「記入待ち」として出す。7日を過ぎた行は
    「取り逃し」に分ける（48時間時点の値は後から取れない）。
    """
    import csv
    import datetime
    path = Path(csv_path)
    if not path.exists():
        sys.exit(f'{path} がありません。先に `stats --csv {csv_path}` を実行してください')
    now = datetime.datetime.now(datetime.timezone(datetime.timedelta(hours=9))).replace(tzinfo=None)
    due, late, waiting = [], [], []
    with path.open(encoding='utf-8-sig', newline='') as f:
        for r in csv.DictReader(f):
            if r.get('privacy') != 'public':
                continue
            try:
                pub = datetime.datetime.strptime(r['published_jst'], '%Y-%m-%d %H:%M')
            except (KeyError, ValueError):
                continue
            h = (now - pub).total_seconds() / 3600
            if h < done_after:
                waiting.append((h, r))
            elif r.get('retention_48h', '').strip():
                continue
            elif h <= late_after:
                due.append((h, r))
            else:
                late.append((h, r))

    def show(title, items):
        print(f'{title}: {len(items)}本')
        for h, r in sorted(items, key=lambda x: x[0], reverse=True):
            print(f"  {r['published_jst']} | {h:5.1f}h | {r.get('slug') or '-'} | "
                  f"{r.get('duration_sec')}s | {r.get('views')}v | {r.get('title', '')[:34]}")

    print(f'基準時刻: {now.strftime("%Y-%m-%d %H:%M")} JST / {path}')
    show('記入待ち（48時間を過ぎた）', due)
    show('取り逃し（7日超過・48時間値は取得不可）', late)
    print(f'まだ早い（48時間未満）: {len(waiting)}本')


def cmd_audit(csv_path='data/short_ledger.csv'):
    """非公開動画を分類して出す（削除はしない）。棚卸しの入口。"""
    import collections
    import csv
    import datetime
    path = Path(csv_path)
    if not path.exists():
        sys.exit(f'{path} がありません。先に `stats --csv {csv_path}` を実行してください')
    now = datetime.datetime.now(datetime.timezone(datetime.timedelta(hours=9))).replace(tzinfo=None)
    rows = list(csv.DictReader(path.open(encoding='utf-8-sig', newline='')))
    sup = {}
    for k, rec in load_ids().items():
        for s in (rec.get('superseded') or []):
            sup[s] = k
    public_titles = {r['title'] for r in rows if r.get('privacy') == 'public'}
    labels = {'S': '予約済み', 'A': '公開後に非公開化', 'B': 'superseded',
              'C': '台帳に無い', 'D': '旧版（公開済みと同タイトル）', 'E': '未公開のまま'}
    groups = collections.defaultdict(list)
    for r in rows:
        if r.get('privacy') == 'public':
            continue
        try:
            pub = datetime.datetime.strptime(r['published_jst'], '%Y-%m-%d %H:%M')
        except (KeyError, ValueError):
            pub = None
        if pub and pub > now:
            k = 'S'
        elif r.get('views') not in ('0', '', None):
            k = 'A'
        elif r.get('video_id') in sup:
            k = 'B'
        elif not r.get('slug'):
            k = 'C'
        elif r.get('title') in public_titles:
            k = 'D'
        else:
            k = 'E'
        groups[k].append(r)
    print(f'非公開 {sum(len(v) for v in groups.values())}本 / {path}')
    for k in 'SABCDE':
        print(f'{labels[k]}: {len(groups[k])}本')
    for k in 'SABCD':
        if not groups[k]:
            continue
        print(f'\n== {labels[k]} ({len(groups[k])})')
        for r in sorted(groups[k], key=lambda x: x['published_jst']):
            print(f"  {r['published_jst']} | {r['duration_sec']}s | {r['views']}v | "
                  f"{r['slug'] or '(no slug)'} | {r['video_id']} | {r['title'][:38]}")


def cmd_redesc(pack):
    """台帳の video_id の概要欄だけを、upload/<pack>/description.txt に更新する（タイトル・予約は変えない）。"""
    yt = service()
    if not any(it.get('id') == CHANNEL_ID for it in mine(yt)):
        sys.exit('認証中のチャンネルが寄り道ラボではありません。中止')
    ids = load_ids()
    vid = ids[pack]['video_id']
    v = yt.videos().list(part='snippet', id=vid).execute()['items'][0]
    desc = (R / 'upload' / pack / 'description.txt').read_text(encoding='utf8').strip()
    assert len(desc) <= 5000 and '<' not in desc and '>' not in desc
    v['snippet']['description'] = desc
    yt.videos().update(part='snippet', body={'id': vid, 'snippet': v['snippet']}).execute()
    print('description updated', pack, vid)


if __name__ == '__main__':
    a = sys.argv[1:]
    if not a:
        sys.exit(__doc__)
    {'auth': cmd_auth, 'whoami': cmd_whoami, 'list': cmd_list,
     'stats': lambda: cmd_stats(a[a.index('--csv') + 1] if '--csv' in a and a.index('--csv') + 1 < len(a) else None), 'due48': lambda: cmd_due48(a[1] if len(a) > 1 else 'data/short_ledger.csv'), 'audit': lambda: cmd_audit(a[1] if len(a) > 1 else 'data/short_ledger.csv'), 'delete-superseded': cmd_delete_superseded, 'schedule': lambda: cmd_schedule(a[1], a[2]), 'redesc': lambda: cmd_redesc(a[1]), 'finish': lambda: cmd_finish(a[1], a[2], a[3] if len(a) > 3 else None)}.get(a[0], lambda: cmd_upload(a[1], '--dry' in a, '--new-version' in a) if a[0] == 'upload' else sys.exit(__doc__))()
