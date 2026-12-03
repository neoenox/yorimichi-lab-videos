"""Wikimedia Commons から肖像を取得する共通部品。fetch_portraits_<topic>.py はこれを使う。

使い方:
    from portrait_fetch import fetch_portraits
    fetch_portraits([('otani', '大谷吉継', 'Ōtani_Yoshitsugu.jpg'), ...], 'data/portraits_<topic>.json')

- 保存先は assets/portraits/<id>.jpg（幅1000pxに縮小、RGB）
- 権利メタデータ（LicenseShortName/Artist/ImageDescription/DateTimeOriginal/Credit）を out_json に記録
- 429 などは指数バックオフで最大8回リトライ。ファイルが既にあれば再取得しない
- 実績のある旧実装: scripts/fetch_portraits_{sekigahara,yamazaki,...}.py（凍結済み・新規はこれを使う）
"""
import hashlib
import io
import json
import re
import time
from pathlib import Path

import requests

ROOT = Path(__file__).resolve().parents[1]
HEADERS = {'User-Agent': 'rekishikaisetu-research/1.0 (educational use; low volume)'}


def _get(url, **kw):
    wait = 30
    for _ in range(8):
        r = requests.get(url, headers=HEADERS, timeout=90, **kw)
        if r.status_code == 200:
            return r
        print('HTTP', r.status_code, 'wait', wait, flush=True)
        time.sleep(wait)
        wait = min(wait * 2, 300)
    r.raise_for_status()


def fetch_portraits(items, out_json, root=None):
    """items=[(id, 名前, Commonsのファイル名), ...]。out_json は data/ 以下の相対パス。"""
    root = Path(root) if root else ROOT / 'assets' / 'portraits'
    root.mkdir(parents=True, exist_ok=True)
    out = []
    for id_, name, fn in items:
        meta = _get('https://commons.wikimedia.org/w/api.php',
                    params=dict(action='query', titles='File:' + fn, prop='imageinfo',
                                iiprop='extmetadata|url', format='json')).json()
        ii = list(meta['query']['pages'].values())[0]['imageinfo'][0]
        em = ii['extmetadata']
        strip = lambda k: re.sub('<[^>]+>', '', em.get(k, {}).get('value', ''))
        p = root / (id_ + '.jpg')
        if not (p.exists() and p.stat().st_size > 10000):
            r = _get('https://commons.wikimedia.org/wiki/Special:FilePath/' + fn, params={'width': 1000})
            from PIL import Image
            Image.open(io.BytesIO(r.content)).convert('RGB').save(p, quality=92)
            time.sleep(8)
        out.append(dict(id=id_, name=name, file=str(p.relative_to(ROOT)),
                        page='https://commons.wikimedia.org/wiki/File:' + fn,
                        license=strip('LicenseShortName'), artist=strip('Artist'),
                        desc=strip('ImageDescription')[:300], date=strip('DateTimeOriginal'),
                        credit=strip('Credit')[:200], sha256=hashlib.sha256(p.read_bytes()).hexdigest()))
        print(id_, out[-1]['license'], '|', out[-1]['artist'][:60], '|', out[-1]['desc'][:80], flush=True)
    (ROOT / out_json).write_text(json.dumps(out, ensure_ascii=False, indent=2), encoding='utf8')
    return out
