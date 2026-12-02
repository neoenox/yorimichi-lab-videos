"""旧形式 data/short_<slug>.json を制作標準 result.json へ機械移行する。

旧形式には出典URL・原文照合が無いため、移行結果は必ず status=needs_review になる。
claims は空のまま残し、needs_research に未確認項目を列挙する。人が出典を照合して
claims を埋め、status=ready に上げてから to-spec で spec に変換する。

usage:
  python scripts/migrate_short_to_standard.py data/short_akashi.json
  python scripts/migrate_short_to_standard.py data/short_akashi.json --slug akashi --out shorts/akashi/result.json
  python scripts/migrate_short_to_standard.py --all
"""
import argparse
import json
import re
import sys
from pathlib import Path

ROOT = Path(__file__).resolve().parents[1]
sys.path.insert(0, str(ROOT / 'scripts'))
import shorts_standard as S

CHARS_PER_SEC_TARGET = 4.5
MIN_SCENE, MAX_SCENE = 3, 9
MIN_TOTAL, MAX_TOTAL = 30, 45


def slug_from_path(path):
    name = Path(path).stem
    if name.startswith('short_'):
        name = name[len('short_'):]
    return name


def clamp(v, lo, hi):
    return max(lo, min(hi, v))


def estimate_scene_duration(narration):
    n = len(re.sub(r'\s', '', narration or ''))
    if n == 0:
        return MIN_SCENE
    dur = round(n / CHARS_PER_SEC_TARGET)
    return clamp(dur, MIN_SCENE, MAX_SCENE)


def adjust_durations(durs):
    durs = list(durs)
    total = sum(durs)
    while total < MIN_TOTAL:
        progressed = False
        for i in range(len(durs)):
            if durs[i] < MAX_SCENE:
                durs[i] += 1
                total += 1
                progressed = True
                if total >= MIN_TOTAL:
                    break
        if not progressed:
            break
    while total > MAX_TOTAL:
        progressed = False
        for i in range(len(durs)):
            if durs[i] > MIN_SCENE:
                durs[i] -= 1
                total -= 1
                progressed = True
                if total <= MAX_TOTAL:
                    break
        if not progressed:
            break
    return durs


def build_visual(scene):
    src = (scene.get('src') or '').strip()
    art = (scene.get('art') or '').strip()
    if src:
        return '資料画面（%s の説明を表示）' % src
    if art:
        return 'イメージ画像（%s を表示）' % art
    return 'イメージ画像（模式図を表示・説明を補足）'


def caption_from_big(big):
    big = (big or '').strip()
    if not big:
        return []
    if len(big) <= S.CAPTION_CHARS:
        return [big]
    first = big[:S.CAPTION_CHARS]
    rest = big[S.CAPTION_CHARS:]
    if not rest:
        return [first]
    second = rest[:S.CAPTION_CHARS]
    if len(rest) > S.CAPTION_CHARS:
        second = second[:S.CAPTION_CHARS - 1] + '…'
    return [first, second]


def migrate(old, slug):
    scenes_old = old.get('scenes') or []
    durs = [estimate_scene_duration(s.get('text') or '') for s in scenes_old]
    durs = adjust_durations(durs)

    scenes = []
    start = 0
    for i, s in enumerate(scenes_old):
        dur = durs[i]
        end = start + dur
        narration = (s.get('text') or '').strip()
        big = (s.get('big') or '').strip()
        if not narration:
            narration = big if big else 'くわしくは、長い動画で確かめています。'
        caption = caption_from_big(big)
        if not caption:
            caption = [narration[:S.CAPTION_CHARS]] if narration else ['（未設定）']
        caption = [c if str(c).strip() else '（未設定）' for c in caption]
        caption = [str(c)[:S.CAPTION_CHARS] for c in caption]
        scenes.append({
            'start': start,
            'end': end,
            'narration': narration,
            'caption': caption,
            'visual': build_visual(s),
            'claim_ids': [],
        })
        start = end

    duration_sec = clamp(sum(durs), MIN_TOTAL, MAX_TOTAL)

    needs_research = [
        '旧形式 data/short_%s.json からの機械移行。出典URL・原文照合は未実施のため status=needs_review のまま' % slug,
        'ナレーションの文字数/秒（目安 %.1f〜%.1f）と映像指示は人が確認する' % S.CHARS_PER_SEC,
        'caption は 14 文字 2 行以内に機械調整した可能性がある。元の big を確認する',
    ]
    srcs = []
    for i, s in enumerate(scenes_old, 1):
        src = (s.get('src') or '').strip()
        if src:
            srcs.append('シーン%d の根拠表記「%s」の一次資料URLと原文を確認する' % (i, src))
    seen = set()
    for r in srcs:
        if r not in seen:
            seen.add(r)
            needs_research.append(r)
    if old.get('notes'):
        needs_research.append('旧形式の notes の各事実は、claims に根拠URL付きで再構成する')
    if old.get('credit'):
        needs_research.append('旧形式の credit（出典・加工）を概要欄/credits に反映する')

    result = {
        'title': (old.get('title') or slug).strip() or slug,
        'hook': old.get('hook') or '',
        'duration_sec': duration_sec,
        'status': 'needs_review',
        'scenes': scenes,
        'claims': [],
        'needs_research': needs_research,
    }
    return result


def main():
    ap = argparse.ArgumentParser()
    ap.add_argument('input', nargs='?', help='旧形式の short JSON パス')
    ap.add_argument('--slug', help='slug（省略時はファイル名から推定）')
    ap.add_argument('--out', help='出力先 result.json')
    ap.add_argument('--all', action='store_true', help='data/short_*.json を一括移行')
    ap.add_argument('--force', action='store_true', help='既存 result.json を上書き')
    args = ap.parse_args()

    targets = []
    if args.all:
        targets = sorted((ROOT / 'data').glob('short_*.json'))
    elif args.input:
        targets = [Path(args.input)]
    else:
        ap.error('input または --all を指定してください')

    for inp in targets:
        inp = Path(inp)
        if not inp.is_absolute():
            inp = ROOT / inp
        old = json.loads(inp.read_text(encoding='utf-8'))
        if not isinstance(old, dict) or not isinstance(old.get('scenes'), list) or not old['scenes'] or not isinstance(old['scenes'][0], dict) or 'text' not in old['scenes'][0]:
            print('SKIP (not an old short spec): %s' % inp)
            continue
        slug = args.slug if (args.slug and not args.all) else slug_from_path(inp)
        dest = Path(args.out) if (args.out and not args.all) else ROOT / 'shorts' / slug / 'result.json'
        if not dest.is_absolute():
            dest = ROOT / dest
        if dest.exists() and not args.force:
            print('SKIP (exists): %s  (--force で上書き)' % dest)
            continue
        result = migrate(old, slug)
        dest.parent.mkdir(parents=True, exist_ok=True)
        dest.write_text(json.dumps(result, ensure_ascii=False, indent=2), encoding='utf-8')
        ok, issues = S.check_data(result)
        errs = [m for lv, m in issues if lv == 'ERROR']
        print('%s -> %s  ERROR=%d WARN=%d' % (inp, dest, len(errs), len(issues) - len(errs)))
        if errs:
            for m in errs:
                print('   ERROR: %s' % m)


if __name__ == '__main__':
    main()
