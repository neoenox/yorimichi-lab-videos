"""単独Short：冬の入浴事故は交通事故の3倍？(描画slug: solo_bath_accident / 生成器slug: bath_accident)。

根拠は 2026-12-06 に原文を開いて確認した 消費者庁「コラムVol.12」(厚生労働省 人口動態統計 令和5年=2023年を基に作成)、
政府広報オンライン、日本赤十字社 2026-11-30 のプレスリリース。solo_spec.py は書き換えない。
生成後に spec へ tags・claims・needs_research を足す(gen_solo_cold_bath.py と同じ型)。
"""
import json
import sys
from pathlib import Path

R = Path(__file__).resolve().parents[1]
sys.path.insert(0, str(Path(__file__).resolve().parent))

from solo_spec import build, T, fv_prompts

W = '消費者庁・人口動態統計(2023年)'

pron = {
    '浴槽': 'ヨクソウ', '溺死': 'デキシ', '溺水': 'デキスイ', '脱衣所': 'ダツイショ',
    '人口動態統計': 'ジンコウドウタイトウケイ', '消費者庁': 'ショウヒシャチョウ',
    '厚生労働省': 'コウセイロウドウショウ', '事故': 'ジコ', '一因': 'イチイン',
    '暖める': 'アタタメル', '湯': 'ユ', '限': 'カギリ', '寒暖差': 'カンダンサ',
    '居住施設': 'キョジュウシセツ', '溺れて': 'オボレテ', '目安': 'メヤス',
}

scenes = [
    dict(
        text='実は冬のお風呂、交通事故の約3倍。65歳以上が浴槽で亡くなったのは6,541人です。',
        big='交通事故の約3倍', sub='浴槽でおぼれた 6,541人', src='消費者庁(人口動態統計2023年)',
        viz=dict(type='compare', l_label='浴槽での溺死', l_val='6,541人', r_label='交通事故', r_val='2,116人'),
    ),
    dict(
        text='65歳以上で、おぼれて亡くなった人は8,270人。その約8割が浴槽での事故。そのうち6,073人が、家や居住施設の浴槽でした。',
        big='約8割が浴槽', sub='おぼれて亡くなった 8,270人', src=W,
        viz=T(2.6, [('おぼれて死亡', '8,270人'), ('うち浴槽', '6,541人'), ('うち自宅など', '6,073人')]),
    ),
    dict(
        text='入浴中の死亡事故は12月と1月に多い。暖かい部屋から寒い脱衣所へ。急な温度差で血圧が変わる。ヒートショックが一因と考えられています。',
        big='12月と1月に多い', sub='急な温度差による血圧変動', src='消費者庁・政府広報(注意喚起)',
        viz=T(2.8, [('多い月', '12月と1月'), ('原因', '温度差で血圧'), ('注記', '一因と考えられる')]),
    ),
    dict(
        text='対策のポイントは、脱衣所と浴室を暖めること。お湯は41度以下、10分までを目安に。入る前、暖めていますか。',
        big='脱衣所と浴室を暖める', sub='41℃以下・10分まで', src='消費者庁・入浴事故の注意喚起',
        viz=T(2.6, [('暖める', '脱衣所と浴室'), ('湯温', '41℃以下'), ('時間', '10分まで')]),
    ),
]

bg = [
    '湯気の立つ浴室。静止した湯船の水面がゆっくり揺れ、窓の光がにじむ(人物なし・文字なし)',
    '湯船の水面の寄り。湯気が流れ、琥珀色の光が反射する(人物なし・文字なし)',
    '寒い脱衣所。木の台に置いた畳んだタオルと、戸口から漏れる湯気。光が青から暖色へ変わる(人物なし・文字なし)',
    '白いタイルの壁をつたう水滴と、立ちのぼる湯気。暖かい光がゆっくり広がる(人物なし・文字なし)',
]


def main():
    notes = (
        '■ 2026年12月6日に原文を開いて確認した公的資料にもとづく整理です。\n'
        '・消費者庁「コラムVol.12 高齢者の事故 ―冬の入浴中の溺水や食物での窒息に注意―」(2024年12月19日、'
        'https://www.caa.go.jp/policies/policy/consumer_safety/child/project_001/mail/20241219/)：'
        '厚生労働省「人口動態統計」令和5年(2023年)を基に、65歳以上の「不慮の溺死及び溺水」8,270人、'
        'そのうち浴槽での事故6,541人(うち家や居住施設の浴槽6,073人)、交通事故での死者2,116人、'
        '12月・1月に多いことを確認。\n'
        '・政府広報オンライン「交通事故死の約3倍？！冬の入浴中の事故に要注意！」'
        '(https://www.gov-online.go.jp/article/202111/entry-9952.html)：同じ6,541人と2,116人、「およそ3倍」、'
        '湯温41度以下・10分まで・かけ湯・手すりなどの対策を確認。\n'
        '・日本赤十字社 2026年11月30日のプレスリリース'
        '(https://www.jrc.or.jp/press/2026/1130_057201.html)：65歳以上の「不慮の溺死及び溺水」8,270人、'
        '約8割が浴槽内、12月と1月に多いこと、および「不慮の溺死及び溺水」の死亡者数は'
        'ヒートショックによる死亡者数を示すものではない、という注記を確認。\n'
        '・使わなかった事実：「ヒートショック関連死は年間約1万9千人」などの推計値は、出所を確認できなかったため使っていません。'
        '「入浴中に亡くなった人は必ずヒートショックが原因」とも書いていません。原因は「一因と考えられています」に留めました。\n'
        '・比較の枠組み：6,541人は65歳以上の浴槽での溺死、2,116人は全年齢の交通事故死者です。'
        '出典(消費者庁・政府広報)と同じ比較ですが、対象の年齢が揃っていない点は説明欄で明示します。\n'
        '・未確認：2026年の年間死者数は公表前のため使っていません(2023年の値のみ)。'
        '「入浴事故の9割が高齢者」などの割合は、原文で確認できた数値のみを書いています。\n'
        '・レビューで直した点(2026年12月6日、ChatGPT・Gemini)：比較の母集団が違うため「3倍」を「約3倍」にし、画面の比較カードは「浴槽での溺死」と「交通事故」に分けた。'
        '「溺死と溺水」は耳で分かりにくいので「おぼれて亡くなった人」に言い換えた。「寒暖差」は同音語に迷うため「急な温度差」にした。'
        '「6,073人」の主語を補い「そのうち6,073人が、家や居住施設でした」とした。「対策は」の断定を「対策のポイントは」に弱めた。\n'
        '・レビューで採らなかった点：冒頭を「これ、本当でしょうか？」と問いで引き延ばす案(答えを先に出す方針のため)、'
        '末尾の「2026年12月6日時点の情報です」を画面だけに移す案(年月日のルールを優先)、「10分まで」から「目安」を外す案(原資料の表現を残す)。\n'
        '・背景の映像はFreeVideo(MiniMax H3)によるAI生成で、イメージです。実際の浴室・入浴の映像ではありません(人物は写していません)。\n'
    )
    build('bath_accident',
          '浴槽の溺死6,541人 交通事故の約3倍',
          '浴槽で6,541人',
          '脱衣所と浴室を暖める',
          pron, scenes, bg, notes)

    spec_path = R / 'data' / 'short_solo_bath_accident.json'
    spec = json.loads(spec_path.read_text(encoding='utf8'))
    spec['hook_card'] = False
    spec['cta'] = False
    spec['tags'] = ['ヒートショック', '入浴事故', '浴槽', '溺死', '交通事故', '人口動態統計', '消費者庁', '高齢者', '冬', 'Shorts']
    spec['claims'] = CLAIMS
    spec['needs_research'] = NEEDS
    for i, ids in enumerate([['c1', 'c3'], ['c2'], ['c4'], ['c5']]):
        spec['scenes'][i]['claim_ids'] = ids
    spec['end_summary'] = True   # 無関係な本編誘導を出さず、結論で終わる
    spec['long_id'] = ''         # 物価の長尺への無関係な概要欄リンクを入れない
    spec_path.write_text(json.dumps(spec, ensure_ascii=False, indent=1) + '\n', encoding='utf8')


CLAIMS = [
    dict(
        id='c1', statement='2023年、65歳以上が浴槽で亡くなったのは6,541人',
        source_type='primary',
        source_url='https://www.caa.go.jp/policies/policy/consumer_safety/child/project_001/mail/20241219/',
        evidence_note='2026-12-06に本文を開き、「浴槽での事故で亡くなったのは6,541人(うち、家や居住施設の浴槽での死亡者数は6,073人)」を確認。原資料は厚生労働省「人口動態統計」令和5年。',
    ),
    dict(
        id='c2', statement='65歳以上の不慮の溺死及び溺水は8,270人で、その約8割が入浴中',
        source_type='primary',
        source_url='https://www.caa.go.jp/policies/policy/consumer_safety/child/project_001/mail/20241219/',
        evidence_note='2026-12-06に本文の「8,270人」「約8割が入浴中に亡くなっています」を確認。日本赤十字社の2026-11-30のリリースでも同じ数値と「約8割が浴槽内」を確認。',
    ),
    dict(
        id='c3', statement='2023年の交通事故死者は2,116人で、浴槽での溺死はその約3倍',
        source_type='primary',
        source_url='https://www.gov-online.go.jp/article/202111/entry-9952.html',
        evidence_note='2026-12-06に政府広報オンラインで「6,541人」「交通事故死亡者数2,116人のおよそ3倍」を確認。2,116人は全年齢の値で、6,541人は65歳以上という違いは説明欄に明記。',
    ),
    dict(
        id='c4', statement='入浴中の死亡事故は12月と1月に多い',
        source_type='primary',
        source_url='https://www.jrc.or.jp/press/2026/1130_057201.html',
        evidence_note='2026-12-06に日本赤十字社のリリースで「12月と1月の寒い時期に多発している傾向」を確認。消費者庁のコラムにも「特に12月、1月といった冬場に多く」とある。',
    ),
    dict(
        id='c5', statement='対策として脱衣所を暖め、湯温41度以下・10分までが示されている',
        source_type='primary',
        source_url='https://www.gov-online.go.jp/article/202111/entry-9952.html',
        evidence_note='2026-12-06に政府広報オンラインで「お湯の温度は41度以下」「10分までを目安」「入浴前に脱衣所や浴室を暖める」を確認。消費者庁の注意喚起にも同じ項目がある。',
    ),
]

NEEDS = [
    '「ヒートショックに関連する死亡は年間約1万9千人」などの推計値は出所を確認できなかった。答えに影響しない: 台本は公的統計の6,541人だけで結論を出しており、推計値を足しても「交通事故の約3倍」は変わらないため。',
    '6,541人は「ヒートショックによる死亡者数」ではない(日赤が明記)。答えに影響しない: 台本は原因を「一因と考えられています」と弱め、死亡の場所と数を主語にしているため。',
    '交通事故2,116人は全年齢、浴槽の6,541人は65歳以上で、対象年齢が揃っていない。答えに影響しない: 出典と同じ比較で、説明欄に違いを明記しているため。',
    '2026年の年間死者数は未公表。答えに影響しない: 最新の公表年である2023年の値を使い、年を画面とナレーションに入れているため。',
]


if __name__ == '__main__':
    main()
    fv_prompts('bath_accident', [
        'Steam rising slowly from a still bathtub in a dim warm bathroom, the water surface rippling gently, soft light glowing through a frosted window, the camera slowly pushing in.',
        'Extreme close view of a warm water surface with gentle steam drifting across, amber light reflecting and shifting on the ripples, very slow camera glide.',
        'A cold changing room with a folded towel on a low wooden bench, a faint plume of steam at the door edge, the light shifting from cool blue to warm amber, slow dolly forward.',
        'Water droplets sliding down plain white tiles with steam curling upward, warm light gradually spreading across the wall, slow vertical pan.',
        'A quiet warm bathroom with a still bathtub and drifting steam, soft amber light fading in, the camera slowly pulling back.',
    ])
    print('built bath_accident')
