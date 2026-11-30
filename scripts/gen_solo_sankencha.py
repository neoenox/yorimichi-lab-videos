"""単独Short：石田三成の「三献茶」は本当にあった？(solo_sankencha)。nolong, nolink。
根拠は日本語版Wikipedia「石田三成」(2026年11月8日に原文を確認)。『武将感状記』『霊牌日鑑』の原本は読めていない。
背景はFreeVideo(各場面の中身に合わせた4本：茶碗3つ・鉄瓶・古い和本・空の茶碗)、図は自作。"""
import json
from pathlib import Path
R = Path(__file__).resolve().parents[1]
IDS = json.loads((R / 'data' / 'youtube_ids.json').read_text(encoding='utf8'))
slug = 'sankencha'
V = lambda n: f'assets/{slug}/fv/clip{n}.mp4'
T = lambda gap, ev: dict(type='timeline', gap=gap, events=ev)
W = 'Wikipedia（石田三成）'
pron = {'三献茶': 'サンコンチャ', '石田三成': 'イシダミツナリ', '三成': 'ミツナリ', '武将感状記': 'ブショウカンジョウキ', '寿聖院': 'ジュショウイン',
        '霊牌日鑑': 'レイハイニッカン', '小姓': 'コショウ', '姫路': 'ヒメジ', '近江': 'オウミ', '鷹狩': 'タカガリ', '秀吉': 'ヒデヨシ', '茶碗': 'チャワン', '心遣い': 'ココロヅカイ'}
(R / 'data' / f'{slug}_pron.json').write_text(json.dumps(pron, ensure_ascii=False), encoding='utf8')
scenes = [
    dict(text='秀吉に、温かさの違う3杯の茶を出して、見いだされた。石田三成の、三献茶です。でも、この話が載るのは、江戸時代の本です。', big='石田三成の「三献茶」', sub='秀吉に見いだされた話', src=W,
         viz=T(2.6, [('有名な話', '3杯の茶で、秀吉に見いだされる'), ('載っている本', '江戸時代のもの'), ('問い', '本当にあった？')])),
    dict(text='鷹狩の帰りの秀吉に、寺の小姓が、大きな茶碗でぬるい茶、次にやや熱い茶、最後に小さな茶碗で熱い茶を出した。その心遣いに感心して、家臣にした、という話です。', big='3杯の茶の中身', sub='近江の寺での話とされる', src=W,
         viz=T(2.6, [('1杯目', '大きな茶碗に、ぬるい茶'), ('2杯目', 'やや小さい茶碗に、やや熱い茶'), ('3杯目', '小さな茶碗に、熱い茶')])),
    dict(text='ところが、この話が載っているのは、1716年の、武将感状記など、江戸時代の本です。三成が生きた時代の記録では、ありません。', big='載っているのは江戸の本', sub='1716年『武将感状記』など', src=W,
         viz=T(2.8, [('三成が生まれる', '1560年'), ('武将感状記', '1716年に成立'), ('つまり', '同時代の記録ではない')])),
    dict(text='さらに、三成の息子が書いた記録では、秀吉に仕えたのは、18歳のとき、姫路で、とされます。近江の寺の話とは、合いません。後世の創作、とする説があります。', big='息子の記録とずれる', sub='寿聖院『霊牌日鑑』', src=W,
         viz=T(2.6, [('息子の記録', '18歳のとき、姫路で仕えた'), ('三献茶', '近江の寺で見いだされた'), ('評価', '後世の創作とする説')])),
]
sc = []
for i, s in enumerate(scenes):
    d = dict(s, vid=V(i + 1), dim=0.7)
    d['big'] = d['big'].replace('、', ''); d['sub'] = d['sub'].replace('、', '')
    if i: d['col'] = 'white'
    sc.append(d)
sc.append(dict(text='', end=True, vid=V(1), dim=0.7))
notes = ('■ 日本語版Wikipedia「石田三成」(2026年11月8日に原文を確認)にもとづく整理です。『武将感状記』『霊牌日鑑』の原本は読めていません。\n'
         '・逸話：近江国のある寺院に、鷹狩りの帰りにのどの渇きを覚えた秀吉が立ち寄り、寺小姓が、大きめの茶碗にぬるめの茶、次にやや小さい茶碗にやや熱めの茶、最後に小振りの茶碗に熱い茶を出した。その心遣いに感服した秀吉が家臣にした、それがのちの石田三成、という逸話(同)。寺は伊吹山の観音寺とする説と、古橋村の法華寺三珠院もしくは飯福寺とする説がある(同)。\n'
         '・史料：「この逸話が載せられている史料が江戸時代のもの(正徳6年(1716年)成立の『武将感状記』など)であること、また三成の息子が記した寿聖院『霊牌日鑑』では三成が秀吉に仕えたのは18歳の時に姫路においてと記されていることなどから、後世の創作であるとする説がある」(同)。\n'
         '・三成は永禄3年(1560年)、近江国坂田郡石田村に生まれた(同)。\n'
         '・未確認：『武将感状記』『霊牌日鑑』の原文。三献茶より古い出典の有無。\n'
         '・動画内の図(年表)は自作です。背景の映像は FreeVideo(MiniMax H3)によるAI生成で、イメージです。実際の風景・史実の再現ではありません。\n')
o = dict(title='石田三成の「三献茶」は、本当にあった？', head='「三献茶」は本当？', pron=f'data/{slug}_pron.json', art='assets/tohoku/bg_one.png',
         hook=scenes[0]['text'], notes=notes, answer='後世の創作とする説がある',
         credit='・背景映像：FreeVideo(MiniMax H3)によるAI生成映像。イメージです。実際の風景・史実の再現ではありません\n・図・表：自作',
         suffix='確かめる', hook_card=False, cta=False, nolong=True, nolink=True, long_id=IDS['43_bukka']['video_id'], long_title='43_bukka', scenes=sc)
(R / 'data' / f'short_solo_{slug}.json').write_text(json.dumps(o, ensure_ascii=False, indent=1), encoding='utf8')
print('ok')
