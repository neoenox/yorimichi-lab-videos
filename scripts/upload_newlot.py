"""新ロット3本をアップ・予約する（使い捨て、再実行安全）。
実行: PYTHONUTF8=1 <Python312> scripts/upload_newlot.py
"""
import importlib.util
import time
from pathlib import Path

R = Path(__file__).resolve().parents[1]
sp = importlib.util.spec_from_file_location('yt', R / 'scripts' / 'yt_api.py')
yt = importlib.util.module_from_spec(sp)
sp.loader.exec_module(yt)

JOBS = [
    ('short_solo_earliest_sunrise', '2026-12-06 20:00', '2026-12-06T11:00:00Z'),
    ('short_solo_typhoon_eye', '2026-12-07 20:00', '2026-12-07T11:00:00Z'),
    ('short_solo_tsunami_surge', '2026-12-12 20:00', '2026-12-12T11:00:00Z'),
]

s = yt.service()
for key, when, publish_at in JOBS:
    rec = yt.load_ids().get(key)
    if rec and rec.get('video_id') and rec.get('publishAt') == publish_at:
        print(f'SKIP {key}: 予約済み {rec["video_id"]}', flush=True)
        continue
    print(f'=== {key}: upload ===', flush=True)
    for attempt in range(4):
        try:
            yt.cmd_upload(key)
            break
        except Exception as e:
            cur = yt.load_ids().get(key, {})
            if cur.get('video_id'):
                print('upload registered despite error; continue', flush=True)
                break
            if 'quota' not in str(e).lower() or attempt == 3:
                raise
            print(f'quota error; retry in 300s ({attempt + 1}/4)', flush=True)
            time.sleep(300)
    vid = yt.load_ids()[key]['video_id']
    for _ in range(90):
        st = s.videos().list(part='status', id=vid).execute()['items'][0]['status']
        if st['uploadStatus'] == 'processed':
            break
        time.sleep(20)
    yt.cmd_schedule(vid, when, synthetic=True)
    v = s.videos().list(part='snippet', id=vid).execute()['items'][0]['snippet']
    tags = [t.strip() for t in (R / 'upload' / key / 'tags.txt').read_text(encoding='utf8').split(',') if t.strip()]
    s.videos().update(part='snippet', body=dict(id=vid, snippet=dict(
        title=v['title'], description=v['description'], categoryId=v['categoryId'],
        tags=tags, defaultLanguage='ja', defaultAudioLanguage='ja'))).execute()
    d = yt.load_ids()
    d[key]['privacy'] = 'private'
    d[key]['publishAt'] = publish_at
    yt.save_ids_atomic(d)
    cur = s.videos().list(part='status', id=vid).execute()['items'][0]['status']
    r = s.videos().update(part='status', body=dict(id=vid, status=dict(
        privacyStatus='private', publishAt=cur.get('publishAt'),
        selfDeclaredMadeForKids=cur.get('selfDeclaredMadeForKids', False),
        embeddable=cur.get('embeddable', True), license=cur.get('license', 'youtube'),
        containsSyntheticMedia=True))).execute()['status']
    print('FINAL', key, vid, r.get('publishAt'), 'synthetic', r.get('containsSyntheticMedia'), flush=True)
print('NEW LOT SCHEDULED', flush=True)
