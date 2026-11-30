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

    # 5クリップ構成に固定する。元の gen_solo_* は変更せず、ここで実際のプロンプトを書き込む。
    FIVE = {
        'sakoku': [
            'A lone traveler in a simple dark cloak walking slowly along a misty coastal path at dawn, calm and unhurried, the sea and pale morning sky stretching wide behind them, gentle waves and soft drifting fog, camera slowly gliding forward.',
            'A large old wooden sailing ship with full sails gliding across a calm sea at dawn, golden sunrise light on the water and gentle waves, the camera slowly gliding alongside.',
            'A completely blank old paper scroll slowly unrolling on a dark wooden table, soft candlelight flickering across the empty paper, dust motes floating, the camera slowly pushing in.',
            'A foggy harbor at early morning with the silhouette of an old sailing ship on the calm water, soft ripples and drifting mist, the camera slowly gliding forward.',
            'A low-angle view of a wet Edo-period stone road between plain wooden house fronts at dawn, framing cropped below the rooftops so no open sky is visible, soft fog drifting over the stones, the camera gliding slowly along the road. Cinematic realistic look, no people, no hands, no text, no letters, no characters, no labels, no markings, no logos, no power lines, no modern objects.',
        ],
        'hinoeuma': [
            'A dark night with a large flickering bonfire, glowing orange flames and drifting sparks rising into the black sky, the camera slowly gliding forward.',
            'An empty plain wooden baby cradle gently rocking in soft warm lamplight, dust motes floating, the camera slowly pushing in.',
            'Close-up of a completely blank smooth white paper surface glowing warm orange, the lantern frame outside the frame, soft light flicker and a few drifting sparks, camera slowly gliding past.',
            'A thin bare branch in early spring with tiny buds and fresh sprouts swelling, soft golden morning light, a gentle breeze moving the branch, the camera slowly gliding.',
            'A quiet night scene with a plain paper lantern glowing softly beside a completely blank white paper surface and a dark clear night sky, faint drifting sparks, the camera slowly tilting upward.',
        ],
    }
    for _slug, _texts in FIVE.items():
        _p = R / 'assets' / _slug / 'fv' / 'prompts.json'
        _data = json.loads(_p.read_text(encoding='utf8'))
        for _i, _t in enumerate(_texts):
            while len(_data) <= _i:
                _data.append({'name': f'clip{len(_data) + 1}', 'sec': 7, 'text': ''})
            _data[_i]['text'] = _t
        _p.write_text(json.dumps(_data, ensure_ascii=False, indent=1) + '\n', encoding='utf8')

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
    spec['tags'] = ['鎖国', '江戸時代', '志筑忠雄', '鎖国論', '歴史', '言葉の由来', '雑学', 'Shorts']
    extra = (
        '\n・実験（2026-11-27）：冒頭1〜2秒の背景に人物を入れた版。'
        '人物はイメージで、実在の人物や史実の再現ではない。'
        '視聴を継続率への影響を、人物なし版（hinoeuma）と比較する。'
        '別題材のため題材差と人物差は完全には切り分けられない。\n'
    )
    spec['notes'] = spec.get('notes', '') + extra
    spec['credit'] = spec.get('credit', '') + '\n・人物：AI生成映像によるイメージ（実在の人物ではない）'
    # レビュー指摘を反映: 冒頭0〜3秒に結論を置く／根拠外の属性を削る／重複noteを消す
    spec['scenes'][0]['text'] = '「鎖国」は江戸時代の言葉だった？ 答えは、言葉はありましたが、一般に普及したのは明治以降。'
    spec['hook'] = spec['scenes'][0]['text']
    spec['scenes'][1]['text'] = spec['scenes'][1]['text'].replace('ドイツ人医師ケンペル', 'ケンペル')
    spec['scenes'][1]['text'] = (
        '1801年、この言葉の始まりは『鎖国論』です。'
        '志筑忠雄がケンペル『日本誌』オランダ語版の付録を訳して名付けました。'
    )
    spec['scenes'][3]['text'] = (
        '幕府で使われたのは1853年。1858年以降に定着し、'
        '明治時代以降に普及したとされます。'
    )
    spec['scenes'][2]['text'] = (
        'この本は出版されず、写本として一部に伝わりました。写本は約40種。'
        '1850年には別題『異人恐怖伝』として刊行します。禁令はありましたが、「鎖国令」という禁令は江戸時代には出されていません。'
    )
    # レビュー用: 末尾場面のナレーションと根拠を spec にも持たせる（描画側は end_text_plain を優先）
    spec['scenes'][-1]['text'] = '出典は、説明欄にまとめています。'
    spec['claims'] = [
        dict(id='c1', statement='「鎖国」という語は1801年成立の『鎖国論』で使われた', source_type='primary',
             source_url='https://ja.wikipedia.org/wiki/鎖国', evidence_note='2026-11-10原文確認、11-27再確認'),
        dict(id='c2', statement='写本は40種、1850年に別題で刊行された', source_type='primary',
             source_url='https://ja.wikipedia.org/wiki/鎖国', evidence_note='2026-11-27原文確認'),
        dict(id='c3', statement='幕府で1853年初使用、1858年以降定着、明治以降に普及', source_type='primary',
             source_url='https://ja.wikipedia.org/wiki/鎖国', evidence_note='2026-11-10原文確認。一次史料の照合は未実施'),
    ]
    spec['notes'] += ('・補足（原文照合2026-11-27）：写本は40種作られ、1850年には黒沢翁満により'
                      '『異人恐怖伝』として刊行された（Wikipedia「鎖国」参照）。\n')
    older = '・動画内の図は自作です。背景の映像は FreeVideo(MiniMax H3)によるAI生成で、イメージです。実際の風景・史実の再現ではありません。\n'
    spec['notes'] = spec['notes'].replace(older, '')
    for i, ids in {0: ['c1', 'c3'], 1: ['c1'], 2: ['c2'], 3: ['c3']}.items():
        spec['scenes'][i]['claim_ids'] = ids
    spec['needs_research'] = [
        '1853年・1858年の幕府文書と写本40種の根拠は一次史料未照合。答えに影響しない: 二次資料の原文に記載があり、表現は「とされます」で留保している。'
    ]
    spec['scenes'][-1]['vid'] = 'assets/sakoku/fv/clip5.mp4'
    sp.write_text(json.dumps(spec, ensure_ascii=False, indent=1) + '\n', encoding='utf8')

    # hinoeuma（人物なし版）にも hook_card=false / cta=false を明示する
    hp = R / 'data' / 'short_solo_hinoeuma.json'
    hs = json.loads(hp.read_text(encoding='utf8'))
    hs['hook_card'] = False
    hs['cta'] = False
    hs['tags'] = ['丙午', 'ひのえうま', '1966年', '出生数', '迷信', '歴史', '雑学', 'Shorts']
    hs['scenes'][0]['text'] = '2026年は丙午。前回の1966年は出生数が減ったのでしょうか。答えは、減りました。'
    hs['hook'] = hs['scenes'][0]['text']
    # 出典照合: Wikipedia「丙午」は「出生率は前年比25%減」「出生数は136万974人」。
    # 旧台本の「出生数が約25%減」は指標の取り違えなので、出典どおりに直す。
    hs['scenes'][1]['text'] = (
        '1966年の出生数は約136万人。前年より約25%減りました。'
        '当時の景気悪化の影響もあるとされます。'
    )
    hs['scenes'][1]['big'] = '出生数は約136万人'
    hs['scenes'][1]['sub'] = '前年より約25%減'
    hs['answer'] = '1966年は、出生数が約136万人に減った'
    hs['notes'] = hs['notes'].replace(
        '動画では「出生数が約25%減」「不況の影響もあるとされる」とした。',
        '動画では「出生数は約136万人」「出生率は前年比25%減」「不況の影響もあるとされる」とした。'
    )
    hs['notes'] = hs['notes'].replace(
        '動画では「出生数は約136万人」「出生率は前年比25%減」「不況の影響もあるとされる」とした。',
        '動画では「出生数は約136万人、前年より約25%減」「当時の景気悪化の影響もあるとされる」とした。'
        'Wikipediaは「出生率が前年比25%減」と記載。出生数も前年約182万人から136万974人へ約25%減。'
    )
    # 60秒で長すぎるため、出典を落とさずに削る（50〜55秒目標）
    hs['scenes'][2]['text'] = (
        '江戸時代には、丙午の年は、火事が多いとされました。'
        '八百屋お七が丙午生まれとされ、結婚の迷信へ変わった、とされます。'
    )
    # 提灯の擬似文字を避けるため、枠が入らない空白の紙面だけを写す構図に差し替える
    fp = R / 'assets' / 'hinoeuma' / 'fv' / 'prompts.json'
    fd = json.loads(fp.read_text(encoding='utf8'))
    fd[2]['text'] = (
        'Close-up of a completely blank smooth white paper surface glowing warm orange, '
        'the lantern frame outside the frame, soft light flicker and a few drifting sparks, '
        'camera slowly gliding past. Cinematic realistic look, no people, no hands, no text, '
        'no letters, no characters, no labels, no markings, no logos, no buildings, no modern objects.'
    )
    fp.write_text(json.dumps(fd, ensure_ascii=False, indent=1) + '\n', encoding='utf8')
    hs['scenes'][3]['text'] = (
        '2026年はどうか。11月24日公表の速報値で、1月から9月の出生数は'
        '前年同期と比べ、0.3パーセント減。1966年のような落ち込みは見られていません。'
    )
    hs['scenes'][3]['sub'] = '2026年11月24日公表の速報値'
    hs['scenes'][3]['src'] = '厚生労働省 人口動態統計速報(2026年9月分)'
    hs['scenes'][3]['viz']['events'] = [
        ('2026年1〜9月', '速報値は前年同期比0.3%減'),
        ('1966年のような', '大きな落ち込みは見られていない'),
        ('注意', '速報値で、年の確定値はまだ'),
    ]
    hs['notes'] = hs['notes'].replace(
        '人口動態統計速報」(2026年8月分)にもとづく整理です(2026年11月9日時点)',
        '人口動態統計速報」(2026年9月分)にもとづく整理です(2026年11月24日公表、11月27日確認)')
    hs['notes'] = hs['notes'].replace(
        '(2026年8月分)で、2026年1〜8月の出生数は46万4110人、前年同期46万4517人から407人(0.1%)減。'
        '8月単月は5万9563人で前年同月比3.7%減。1〜6月は前年同期比0.8%増。速報値は外国人などを含み、'
        '確定数とは差が出る(検索結果の要約で確認。PDFの原文は未確認)。出生数は少子化の流れで年々減っており、1〜8月はほぼ横ばい。',
        '(2026年9月分、11月24日公表)で、1〜9月の出生数は52万3304人、前年同期比0.3%減(1760人減)。'
        '速報値は外国人などを含み、確定数とは差が出る。PDF原文は2026-11-27に確認。')
    hs['notes'] = '\n'.join(
        line for line in hs['notes'].splitlines()
        if not line.startswith('・更新（2026-11-27）：11月24日公表の2026年9月分速報で')
    ) + '\n'
    hs['scenes'][-1]['text'] = '出典は、説明欄にまとめています。'
    hs['claims'] = [
        dict(id='c1', statement='1966年の出生数は136万974人、出生率は前年比25%減', source_type='primary',
             source_url='https://ja.wikipedia.org/wiki/丙午', evidence_note='2026-11-27原文確認'),
        dict(id='c2', statement='2026年1〜9月の出生数は523304人、前年同期比0.3%減', source_type='primary',
             source_url='https://www.mhlw.go.jp/toukei/saikin/hw/jinkou/geppo/s2026/09.html', evidence_note='2026-11-27にPDF原文で確認'),
        dict(id='c3', statement='丙午の迷信は火事と八百屋お七に由来するとされる', source_type='primary',
             source_url='https://ja.wikipedia.org/wiki/丙午', evidence_note='2026-11-9原文確認。因果は諸説あり'),
    ]
    for i, ids in {0: ['c1'], 1: ['c1'], 2: ['c3'], 3: ['c2']}.items():
        hs['scenes'][i]['claim_ids'] = ids
    hs['needs_research'] = [
        '厚労省の年間確定値と八百屋お七の生年の史料は未照合。答えに影響しない: 速報値と伝承として留保し、確定値を断定していない。'
    ]
    hs['scenes'][-1]['vid'] = 'assets/hinoeuma/fv/clip5.mp4'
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
        ''
    )
    t.write_text(text, encoding='utf8')
    # hinoeuma の台本テキストも spec と同じ内容に揃える
    ht = Path('E:/rekishikaisetu/out/script_solo_hinoeuma.txt')
    htext = ht.read_text(encoding='utf8')
    htext = htext.replace('冒頭の結論カード: 1966年は、出生数が約25%減った',
                          '冒頭の結論カード: 1966年は、出生数が約136万人に減った')
    htext = htext.replace(
        '答えは、減りました。1966年の出生数は、約136万人。前の年から、約25パーセント下がっています。ただし、当時の不況の影響もあるとされます。',
        hs['scenes'][1]['text'])
    htext = htext.replace('大見出し: 1966年は出生数が約25%減 / 小見出し: 不況の影響もあるとされる',
                          '大見出し: 出生数は約136万人 / 小見出し: 出生率は前年比25%減')
    htext = htext.replace('動画では「出生数が約25%減」「不況の影響もあるとされる」とした。',
                          '動画では「出生数は約136万人」「出生率は前年比25%減」「不況の影響もあるとされる」とした。')
    htext = htext.replace(
        '江戸時代の初め、丙午の年は火事が多い、と言われました。それが、八百屋お七が丙午生まれとされたことで、結婚をめぐる、女性の迷信に変わった、とされます。',
        hs['scenes'][2]['text'])
    htext = htext.replace(
        'では、2026年は。2026年11月9日時点の速報値で、1月から8月の出生数は、前の年の同じ時期より、0.1パーセント減。1966年のような、大きな落ち込みは、見られていません。',
        hs['scenes'][3]['text'])
    ht.write_text(htext, encoding='utf8')
    # レビュー用台本のナレーションを、最終 spec に合わせて同期する
    for slug, path in (
        ('sakoku', Path('E:/rekishikaisetu/out/script_solo_sakoku.txt')),
        ('hinoeuma', Path('E:/rekishikaisetu/out/script_solo_hinoeuma.txt')),
    ):
        final = json.loads((R / 'data' / f'short_solo_{slug}.json').read_text(encoding='utf8'))
        lines = path.read_text(encoding='utf8').splitlines()
        n = 0
        for i, line in enumerate(lines):
            if line.startswith('  ナレーション: '):
                end_text = '出典は、説明欄にまとめています。'
                lines[i] = '  ナレーション: ' + (end_text if n == len(final['scenes']) - 1 else (final['scenes'][n].get('text') or ''))
                n += 1
        path.write_text('\n'.join(lines) + '\n', encoding='utf8')

    print('ok sakoku(人物あり) prompts[0] replaced, hook_card=false, cta=false, notes/credit updated')
    print('ok hinoeuma(人物なし) 出生数/出生率の指標を出典どおりに修正')


if __name__ == '__main__':
    main()
