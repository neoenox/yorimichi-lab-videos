"""投稿済みと確認できた動画のローカルコピーと中間生成物を整理する(既定dry-run。--applyで削除)。

  python scripts/cleanup_posted_media.py          # 対象と容量の一覧
  python scripts/cleanup_posted_media.py --apply  # 削除して sigcmp_view/cleanup_posted_<日付>.txt に記録

判定:
- data/youtube_ids.json の video_id が YouTube に実在するもの(=投稿済み)
- 台帳に無くても、upload/<key>/title.txt や data/short_*.json の title が
  チャンネルの実タイトル(cache/_channel_videos.json。無ければAPIで取得)と一致するもの
- 上記以外(未投稿・制作中・旧版・実験)は残す

消すもの:
- out/ の投稿済み mp4、out/ の中間生成物(サブディレクトリ全般と *_chk.png 等。
  ただし rights_evidence/・channel/ と *.md/*.json/*.txt/*.srt は残す)
- upload/<key>/video.mp4(投稿済みパックの動画だけ。説明文・字幕・タグは残す)
- cache/<slug>/(投稿済み題材の描画キャッシュ)
- assets/<題材>/ のうち、参照するspecが全て投稿済みのもの(bgms/earth/portraits等は残す)
"""
import sys, os, json, glob, re, shutil, datetime, collections

R = os.path.dirname(os.path.dirname(os.path.abspath(__file__)))
sys.path.insert(0, os.path.join(R, 'scripts'))
sys.stdout.reconfigure(encoding='utf8')
APPLY = '--apply' in sys.argv

# ---------- 1. 投稿済み判定 ----------
ids = json.load(open(R + '/data/youtube_ids.json', encoding='utf8'))
ledger = {k: v.get('video_id') for k, v in ids.items() if v.get('video_id')}

cv = R + '/cache/_channel_videos.json'
if not os.path.exists(cv):
    import yt_api
    yt = yt_api.service()
    CH = 'UCN_do9fcssctmkrNsRWOO9A'
    up = yt.channels().list(part='contentDetails', id=CH).execute()['items'][0]['contentDetails']['relatedPlaylists']['uploads']
    vids, tok = [], None
    while True:
        r = yt.playlistItems().list(part='contentDetails', playlistId=up, maxResults=50, pageToken=tok).execute()
        vids += [i['contentDetails']['videoId'] for i in r['items']]
        tok = r.get('nextPageToken')
        if not tok:
            break
    out = {}
    for i in range(0, len(vids), 50):
        for v in yt.videos().list(part='snippet,status', id=','.join(vids[i:i + 50])).execute()['items']:
            out[v['id']] = {'title': v['snippet']['title'], 'privacy': v['status']['privacyStatus']}
    os.makedirs(os.path.dirname(cv), exist_ok=True)
    json.dump(out, open(cv, 'w', encoding='utf8'), ensure_ascii=False)
ch = json.load(open(cv, encoding='utf8'))
CHANNEL_TITLES = [v['title'] for v in ch.values()]


def norm(s):
    return re.sub(r'[\s\u3000\W_]+', '', s or '').lower()


NT = [norm(t) for t in CHANNEL_TITLES]


def title_match(t):
    n = norm(t)
    if not n:
        return False
    return any(n == x or (len(n) > 8 and (n in x or x in n)) for x in NT)


# 台帳キーのうち YouTube に実在するもの(存在確認は API。一括50件)
exist = set()
try:
    import yt_api
    s = yt_api.service()
    vals = list(set(ledger.values()))
    for i in range(0, len(vals), 50):
        for it in s.videos().list(part='id', id=','.join(vals[i:i + 50])).execute()['items']:
            exist.add(it['id'])
except Exception as e:
    print('API確認失敗(台帳をそのまま使う):', e)
    exist = set(ledger.values())
LEDGER_OK = {k for k, v in ledger.items() if v in exist}

# upload パック題名 → 投稿済み topic
posted_topics = set()
for n in os.listdir(R + '/upload'):
    p = R + '/upload/' + n
    if not os.path.isdir(p):
        continue
    key = re.sub(r'^\d+_', '', n)
    if n in LEDGER_OK:
        posted_topics.add(key)
        continue
    tf = p + '/title.txt'
    if os.path.exists(tf):
        t = open(tf, encoding='utf8', errors='ignore').read().strip().split('\n')[0]
        if title_match(t):
            posted_topics.add(key)

_slug_posted_cache = {}


def spec_title(slug):
    for p in (R + '/data/%s.json' % slug, R + '/data/short_%s.json' % slug,
              R + '/shorts/%s/result.json' % slug, R + '/shorts/%s/short_spec.json' % slug):
        if os.path.exists(p):
            try:
                d = json.load(open(p, encoding='utf8'))
                t = d.get('title') or (d.get('meta') or {}).get('title')
                if t:
                    return t
            except Exception:
                pass
    for p in (R + '/upload/%s/title.txt' % slug, R + '/upload/short_%s/title.txt' % slug,
              R + '/upload/%s/title.txt' % slug[6:] if slug.startswith('short_') else '',
              R + '/upload/%s/title.txt' % slug[6:] if slug.startswith('muse_') else ''):
        if p and os.path.exists(p):
            try:
                t = open(p, encoding='utf8', errors='ignore').read().strip().split('\n')[0]
                if t:
                    return t
            except Exception:
                pass
    return None


def slug_posted(slug):
    """spec/ファイル名の slug が投稿済みか"""
    if slug in _slug_posted_cache:
        return _slug_posted_cache[slug]
    res = False
    is_short = slug.startswith(('short_', 'solo_', 'tiktok_'))
    cands = {slug}
    for pre in ('short_', 'solo_', 'short_solo_', 'tiktok_'):
        if slug.startswith(pre):
            cands.add(slug[len(pre):])
    cands |= {'short_' + slug, 'short_solo_' + slug}
    for c in cands:
        if c in LEDGER_OK:
            res = True
    if not res and not is_short:
        # 長尺 topic(接頭辞なし)だけ topic 名での照合を許す。
        # short_/tiktok_ は同名の長尺が投稿済みでも別動画なので題名一致を必須にする
        base = re.sub(r'_(spec|scenes|timeline|pronunciations|pron|art_map|result|brief)$', '', slug)
        if base in posted_topics or any(k.endswith('_' + base) for k in LEDGER_OK):
            res = True
    if not res:
        t = spec_title(slug) or spec_title('short_' + slug) or spec_title(slug[6:] if slug.startswith('short_') else slug)
        if t and title_match(t):
            res = True
    _slug_posted_cache[slug] = res
    return res


def dsz(p):
    return sum(os.path.getsize(os.path.join(r, f)) for r, _, fs in os.walk(p) for f in fs)


plan = []  # (区分, path, bytes)

# ---------- 2. out/ ----------
KEEP_MP4 = set()  # 未確認・制作中は個別に残す(下で posted 判定に任せ、明示KEEPも足す)
for f in os.listdir(R + '/out'):
    p = R + '/out/' + f
    if os.path.isdir(p):
        if f in ('rights_evidence', 'channel'):
            continue
        plan.append(('out_dir', p, dsz(p)))
        continue
    if f.endswith('.mp4'):
        slug = f[:-4]
        base = slug[5:] if slug.startswith('muse_') else slug
        if slug_posted(base) or slug_posted(slug):
            plan.append(('out_mp4', p, os.path.getsize(p)))
        continue
    # 中間ファイル: md/json/txt/srt 以外は消す
    if not f.lower().endswith(('.md', '.json', '.txt', '.srt')):
        plan.append(('out_file', p, os.path.getsize(p)))

# ---------- 3. upload/ ----------
for n in os.listdir(R + '/upload'):
    p = R + '/upload/' + n
    if not os.path.isdir(p):
        continue
    key = re.sub(r'^\d+_', '', n)
    posted = (n in LEDGER_OK) or (key in posted_topics) or slug_posted(n) or slug_posted(key)
    if posted:
        for f in glob.glob(p + '/*.mp4'):
            plan.append(('upload_mp4', f, os.path.getsize(f)))

# ---------- 4. cache/ ----------
for n in os.listdir(R + '/cache'):
    p = R + '/cache/' + n
    if not os.path.isdir(p):
        continue
    if n.startswith('_'):
        # 実験・レビュー用の中間キャッシュは消す(gsi_tiles等の再取得困難なものは残す)
        if n in ('_experiment_frames', '_fvcheck') or n.startswith('review_'):
            plan.append(('cache_tmp', p, dsz(p)))
        continue
    base = n[6:] if n.startswith('short_') else n
    if slug_posted(n) or slug_posted(base):
        plan.append(('cache', p, dsz(p)))

# ---------- 5. assets/(参照specが全て投稿済みの題材フォルダ) ----------
KEEP_ASSETS = {'bgm_maou', 'earth', 'portraits', 'natural_earth', 'naturalearth', 'sigcmp', 'gm_short', 'imagen'}
asset_refs = collections.defaultdict(set)
for f in os.listdir(R + '/data'):
    if f.endswith('.json'):
        asset_refs_src = 'data/' + f
        try:
            txt = open(R + '/' + asset_refs_src, encoding='utf8', errors='ignore').read()
        except Exception:
            continue
        slug = f[:-5]
        if slug.startswith('short_'):
            slug = slug[6:]
        for m in set(re.findall(r'assets/([A-Za-z0-9_\-]+)', txt)):
            asset_refs[m].add(slug)
for d in os.listdir(R + '/shorts'):
    for f in os.listdir(R + '/shorts/' + d):
        if f.endswith('.json'):
            try:
                txt = open(R + '/shorts/' + d + '/' + f, encoding='utf8', errors='ignore').read()
            except Exception:
                continue
            for m in set(re.findall(r'assets/([A-Za-z0-9_\-]+)', txt)):
                asset_refs[m].add(d)

for d, slugs in asset_refs.items():
    p = R + '/assets/' + d
    if not os.path.isdir(p) or d in KEEP_ASSETS:
        continue
    sts = [slug_posted(s) for s in slugs]
    if sts and all(sts):
        plan.append(('assets', p, dsz(p)))

# ---------- 集計 ----------
tot = collections.Counter()
cnt = collections.Counter()
for t, p, n in plan:
    tot[t] += n
    cnt[t] += 1
for t in sorted(tot):
    print(f'{t:10s} {cnt[t]:4d}件 {tot[t]/1e6:9.1f}MB')
print('合計', len(plan), '件', round(sum(tot.values()) / 1e9, 2), 'GB', '(削除します)' if APPLY else '(dry-run。--apply で削除)')

if APPLY:
    log = []
    for t, p, n in plan:
        try:
            if os.path.isdir(p) and not os.path.isfile(p):
                shutil.rmtree(p)
            else:
                os.remove(p)
            log.append(f'{t}\t{p}\t{n}')
        except Exception as e:
            print('失敗', p, e)
    out = 'E:/rekishikaisetu/sigcmp_view/cleanup_posted_' + datetime.date.today().strftime('%Y%m%d') + '.txt'
    os.makedirs(os.path.dirname(out), exist_ok=True)
    open(out, 'w', encoding='utf8').write('削除したファイル(投稿済み確認分と中間生成物)\n' + '\n'.join(log))
    print('記録', out)
