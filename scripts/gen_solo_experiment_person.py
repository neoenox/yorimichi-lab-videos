"""実験用: 人物あり/なしの比較ショーツ2本の spec を整える。

既存の gen_solo_sakoku.py / gen_solo_hinoeuma.py / solo_spec.py は書き換えない。
- gen_solo_sakoku.py を実行して spec と prompts.json を作る
- fv_prompts() が付けた「no people...」を消し、clip1 だけ人物が入る説明に差し替える
- 否定形は使わない（SHORTS_PRODUCTION_NOTES: 避けたい物を書くと逆効果）
- 室内の机・本は文字が混ざりやすいため、人物は屋外の自然の中に置く
- 両方の spec に hook_card=false / cta=false を明示する
  （make_short2.py はデフォルト True で、冒頭カードと登録誘導が出てしまう）
"""
import json
import runpy
import sys
from pathlib import Path

R = Path(__file__).resolve().parents[1]
sys.path.insert(0, str(Path(__file__).resolve().parent))

import procedure_gate
procedure_gate.require()

# 見せたいものだけを書く。否定形（no / without）は使わない。
PERSON_PROMPT = (
    'A lone traveler in a simple dark cloak walking slowly along a misty coastal path '
    'at dawn, calm and unhurried, the sea and pale morning sky stretching wide behind them, '
    'gentle waves and soft drifting fog, camera slowly gliding forward.'
)


def main():
    runpy.run_path(str(Path(__file__).resolve().parent / 'gen_solo_sakoku.py'), run_name='__main__')

    p = R / 'assets' / 'sakoku' / 'fv' / 'prompts.json'
    data = json.loads(p.read_text(encoding='utf8'))
    if len(data) < 1:
        raise SystemExit('prompts.json が空です')
    data[0]['text'] = PERSON_PROMPT
    p.write_text(json.dumps(data, ensure_ascii=False, indent=1) + '\n', encoding='utf8')

    sp = R / 'data' / 'short_solo_sakoku.json'
    spec = json.loads(sp.read_text(encoding='utf8'))
    spec['hook_card'] = False
    spec['cta'] = False
    extra = (
        '\n・実験（2026-11-27）：冒頭1〜2秒の背景に人物を入れた版。'
        '人物はイメージで、実在の人物や史実の再現ではない。'
        '視聴を継続率への影響を、人物なし版（hinoeuma）と比較する。'
        '別題材のため題材差と人物差は完全には切り分けられない。\n'
    )
    spec['notes'] = spec.get('notes', '') + extra
    spec['credit'] = spec.get('credit', '') + '\n・人物：AI生成映像によるイメージ（実在の人物ではない）'
    # レビュー指摘を反映: 冒頭0〜3秒に結論を置く／根拠外の属性を削る／重複noteを消す
    spec['scenes'][0]['text'] = '「鎖国」は江戸時代の言葉だった？ 答えは、言葉はあったが広まらず、普及したのは明治以降。'
    spec['hook'] = spec['scenes'][0]['text']
    spec['scenes'][1]['text'] = spec['scenes'][1]['text'].replace('ドイツ人医師ケンペル', 'ケンペル')
    older = '・動画内の図は自作です。背景の映像は FreeVideo(MiniMax H3)によるAI生成で、イメージです。実際の風景・史実の再現ではありません。\n'
    spec['notes'] = spec['notes'].replace(older, '')
    sp.write_text(json.dumps(spec, ensure_ascii=False, indent=1) + '\n', encoding='utf8')

    # hinoeuma（人物なし版）にも hook_card=false / cta=false を明示する
    hp = R / 'data' / 'short_solo_hinoeuma.json'
    hs = json.loads(hp.read_text(encoding='utf8'))
    hs['hook_card'] = False
    hs['cta'] = False
    hs['scenes'][0]['text'] = '2026年は丙午。前回の1966年は出生数が減ったのでしょうか。答えは、減りました。'
    hs['hook'] = hs['scenes'][0]['text']
    hp.write_text(json.dumps(hs, ensure_ascii=False, indent=1) + '\n', encoding='utf8')

    # 台本レビュー用テキストを実態に合わせる
    t = Path('E:/rekishikaisetu/out/script_solo_sakoku.txt')
    text = t.read_text(encoding='utf8')
    text = text.replace(
        '背景(AI生成映像)の予定: 古い和綴じの無地の本が、机の上で、ページがゆっくりめくれる(人物なし・文字なし)',
        '背景(AI生成映像)の予定: 霧の海岸道を歩く人物(実験: 人物あり。史実の再現ではない)'
    )
    text = text.replace(
        '【終わりの画面のナレーション】出典は、説明欄にまとめています。チャンネル登録も、お願いします。',
        '【終わりの画面のナレーション】出典は、説明欄にまとめています。'
    )
    t.write_text(text, encoding='utf8')

    print('ok sakoku(人物あり) prompts[0] replaced, hook_card=false, cta=false, notes/credit updated')
    print('ok hinoeuma(人物なし) hook_card=false, cta=false')


if __name__ == '__main__':
    main()
