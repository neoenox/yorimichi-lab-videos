"""比較実験用ビルダー: ytcore.make_short2 で場面ごとの動画背景(vid)を描画する。

ローカルの scripts/make_short2.py は sc['vid'] を無視して spec['art'] の静止画を描くため、
人物あり(solo_sakoku) / なし(solo_hinoeuma) の差が映像に出ない。共有コアを直接呼び、
末尾のナレーションにも登録誘導を足さない(cta=false を守る)。既存のコアは書き換えない。
"""
import inspect
import json
import os
import sys
from pathlib import Path

R = Path(__file__).resolve().parents[1]
os.environ.setdefault('YT_PROJECT_ROOT', str(R))
sys.path.insert(0, str(Path(__file__).resolve().parents[2]))
sys.path.insert(0, str(Path(__file__).resolve().parent))

import procedure_gate
procedure_gate.require()

import ytcore.make_short as base
base.SPEED = 0.95
import ytcore.make_short2 as ms2


def patch_end_card():
    """nolong の末尾カードから登録誘導の1行だけを除く（この process 内のみ）。"""
    if getattr(ms2.draw_scene, '_experiment_no_cta', False):
        return
    src = inspect.getsource(ms2.draw_scene)
    target = "d.text((540, top + 165), 'チャンネル登録', font=font(92, True), fill=GOLD + (A,), anchor='mm')"
    if src.count(target) != 1:
        raise SystemExit(f'想定した登録カード行が見つかりません (count={src.count(target)})')
    patched = src.replace(target, 'pass  # experiment: nolong 末尾の登録誘導を削除')
    ns = dict(ms2.__dict__)
    exec(compile(patched, '<experiment_draw_scene>', 'exec'), ns)
    ms2.draw_scene = ns['draw_scene']
    ms2.draw_scene._experiment_no_cta = True


def build(slug):
    spec = json.loads((ms2.ROOT / 'data' / f'short_{slug}.json').read_text(encoding='utf8'))
    if spec.get('hook_card') is not False or spec.get('cta') is not False:
        raise SystemExit('hook_card=false / cta=false が必要です')
    for sc in spec['scenes']:
        if sc.get('vid') and not (ms2.ROOT / sc['vid']).exists():
            raise SystemExit('背景クリップがありません: ' + sc['vid'])
    texts = [s['text'] for s in spec['scenes']]
    texts[-1] = spec.get('end_text_plain') or '出典は、説明欄にまとめています。'
    if 'チャンネル登録' in texts[-1] or 'お願いします' in texts[-1]:
        raise SystemExit('末尾に登録誘導があります')
    work = ms2.ROOT / 'cache' / f'short_{slug}'
    work.mkdir(parents=True, exist_ok=True)
    segs, total = ms2.synth(dict(pron=spec['pron'], scenes=[dict(text=t, kind='') for t in texts]), work)
    (ms2.ROOT / 'out' / f'short_{slug}_kana.txt').write_text(
        '\n'.join(f"{s['text']}\n    {s['kana']}" for s in segs), encoding='utf8')
    print('narration', round(total, 1), 's')
    if '--kana' in sys.argv:
        return
    patch_end_card()
    raw = work / 'raw.mp4'
    ms2.render(spec, segs, total, raw, slug)
    ms2.mix(spec, work, total, raw, ms2.ROOT / 'out' / f'short_{slug}.mp4')
    spec['sec'] = round(total)
    (ms2.ROOT / 'out' / f'short_{slug}_description.md').write_text(ms2.description(spec), encoding='utf8')
    print('done -> out/short_%s.mp4' % slug)


if __name__ == '__main__':
    for s in (x for x in sys.argv[1:] if not x.startswith('--')):
        build(s)
