"""12本の予約・タグ・字幕・旧ID削除をAPIで確認する。
使い方: PYTHONUTF8=1 <Python312> scripts/verify_after_replace.py
旧IDは台帳の deleted / superseded を videos().list で引き、1件も残っていないことを確認する。
"""
import importlib.util
from pathlib import Path

R = Path(__file__).resolve().parents[1]
sp = importlib.util.spec_from_file_location('yt', R / 'scripts' / 'yt_api.py')
yt = importlib.util.module_from_spec(sp)
sp.loader.exec_module(yt)

KEYS = [
    'short_solo_sakoku', 'short_solo_hinoeuma', 'short_solo_cold_bath',
    'short_solo_winter_sunrise', 'short_solo_edo_soba', 'short_solo_mountain_extremes',
    'short_solo_earliest_sunset', 'short_solo_autumn_equinox', 'short_solo_typhoon_turn',
    'short_solo_earliest_sunrise', 'short_solo_typhoon_eye', 'short_solo_tsunami_surge',
]

s = yt.service()
d = yt.load_ids()
bad = []
for key in KEYS:
    rec = d.get(key)
    if not rec or not rec.get('video_id'):
        bad.append((key, 'NO LEDGER'))
        print(key, 'NO LEDGER')
        continue
    vid = rec['video_id']
    items = s.videos().list(part='status,snippet', id=vid).execute()['items']
    if not items:
        bad.append((key, vid, 'NO VIDEO'))
        print(key, vid, 'NO VIDEO')
        continue
    st, sn = items[0]['status'], items[0]['snippet']
    caps = s.captions().list(part='snippet', videoId=vid).execute()['items']
    # この12本は旧版を保持していないため、deleted / superseded の両方を照合する。
    olds = sorted(set(rec.get('deleted') or []) | set(rec.get('superseded') or []))
    alive = []
    if olds:
        alive = [i['id'] for i in s.videos().list(part='id', id=','.join(olds)).execute()['items']]
    ok = (st['privacyStatus'] == 'private' and st.get('publishAt') == rec.get('publishAt')
          and len(sn.get('tags', []) or []) >= 8 and any(c['snippet']['language'] == 'ja' for c in caps)
          and not alive)
    print(key, vid, st['privacyStatus'], st.get('publishAt'),
          'tags', len(sn.get('tags', []) or []), 'caps', len(caps),
          'old', len(olds), 'alive', alive, 'OK' if ok else 'BAD')
    if not ok:
        bad.append((key, vid, st.get('publishAt'), rec.get('publishAt'), alive))

print('RESULT', 'FAIL' if bad else 'OK', bad)
raise SystemExit(1 if bad else 0)
