"""data/youtube_ids.json 台帳の整合性チェック。

usage:
  python scripts/check_ledger.py          # オフライン検査（常に実行可）
  python scripts/check_ledger.py --api    # YouTube API と突合（全件。時間がかかる）

オフライン検査:
  - video_id が 11 文字の YouTube ID 形式か
  - 現行 video_id が複数キーで重複していないか
  - superseded / deleted の ID 形式
  - publishAt が ISO 形式か

--api 検査（読み取りのみ）:
  - 台帳の video_id が YouTube 上に存在するか
  - publishAt を過ぎたのに public になっていないもの
  （privacy フィールドはアップロード時点の記録で、公開後の更新はしない設計のため比較しない）
"""
import json
import re
import sys
from pathlib import Path

R = Path(__file__).resolve().parents[1]
sys.path.insert(0, str(R / 'scripts'))
sys.stdout.reconfigure(encoding='utf8')

IDS = R / 'data' / 'youtube_ids.json'
VID = re.compile(r'^[A-Za-z0-9_-]{11}$')


def offline(ids):
    errs = []
    seen = {}
    for k, rec in ids.items():
        vid = rec.get('video_id', '')
        if not VID.match(vid):
            errs.append(f'{k}: video_id の形式が不正: {vid!r}')
        elif vid in seen:
            errs.append(f'{k}: video_id {vid} が {seen[vid]} と重複')
        else:
            seen[vid] = k
        for field in ('superseded', 'deleted'):
            for old in rec.get(field) or []:
                if not VID.match(old):
                    errs.append(f'{k}: {field} の ID 形式が不正: {old!r}')
                if old == vid:
                    errs.append(f'{k}: 現行 video_id {vid} が {field} にも入っている（台帳不整合）')
        pa = rec.get('publishAt')
        if pa:
            try:
                from datetime import datetime
                datetime.fromisoformat(pa.replace('Z', '+00:00'))
            except ValueError:
                errs.append(f'{k}: publishAt が ISO 形式でない: {pa!r}')
    return errs


def api_check(ids):
    import datetime
    import yt_api
    s = yt_api.service()
    vids = {k: r['video_id'] for k, r in ids.items() if VID.match(r.get('video_id', ''))}
    errs = []
    now = datetime.datetime.now(datetime.timezone.utc)
    items = []
    keys = list(vids)
    for i in range(0, len(keys), 50):
        chunk = keys[i:i + 50]
        resp = s.videos().list(part='status,statistics', id=','.join(vids[k] for k in chunk)).execute()
        items.extend(resp.get('items', []))
    found = {it['id']: it for it in items}
    for k in keys:
        it = found.get(vids[k])
        if it is None:
            errs.append(f'{k}: YouTube 上に動画が見つからない ({vids[k]})')
            continue
        st = it['status']
        pa = st.get('publishAt')
        if st['privacyStatus'] != 'public' and pa and \
                datetime.datetime.fromisoformat(pa.replace('Z', '+00:00')) < now:
            errs.append(f'{k}: 予約時刻 {pa} を過ぎたのに {st["privacyStatus"]}（要確認）')
    return errs


def main():
    ids = json.loads(IDS.read_text(encoding='utf8'))
    errs = offline(ids)
    print(f'台帳 {len(ids)} 件 / オフライン検査')
    if '--api' in sys.argv:
        print('--api 突合を実行します（読み取りのみ）')
        errs += api_check(ids)
    for e in errs:
        print('NG', e)
    print('結果:', f'{len(errs)} 件の問題' if errs else '問題なし')
    return 1 if errs else 0


if __name__ == '__main__':
    sys.exit(main())
