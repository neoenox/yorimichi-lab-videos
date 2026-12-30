"""cuba_doctors（キューバの医師密度）のフリップ画像6枚と spec JSON を生成する。

usage: python scripts/make_flip_cuba_doctors.py
出力:
    assets/cuba_doctors/flip_s1.png 〜 flip_s6.png
    data/short_cuba_doctors.json
"""
import json
import sys
from pathlib import Path

sys.path.insert(0, str(Path(__file__).resolve().parent))
from flip_template import (
    make_bars_flip,
    make_hook_flip,
    make_note_flip,
    make_ranking_flip,
)

ROOT = Path(__file__).resolve().parents[1]
ASSETS = ROOT / 'assets' / 'cuba_doctors'
SRC_LINE = '出典: WHO Global Health Observatory（HWF_0001・2022年値）'
SRC_SMALL = '出典: WHO Global Health Observatory（2022年値）'


def build_flips():
    make_hook_flip(
        ASSETS / 'flip_s1.png',
        label='WHO 2022年 医師密度（人口1万人あたり）',
        big_number='85.05',
        unit_or_sub='キューバ（人口1万人あたり医師数）',
        caption_line='1万人あたりの医師数で比べます',
        source_line='出典: WHO Global Health Observatory（2022年値）',
    )
    make_ranking_flip(
        ASSETS / 'flip_s2.png',
        label='人口1万人あたり医師数 国別順位',
        subtitle='WHO 2022年値・2022年の値がある138カ国中',
        rows=[
            ('1位', 'キューバ', '85.05人', '日本の約3.2倍', 'red'),
            ('2位', 'ギリシャ', '65.76人', '1位との差 19.29人', None),
            ('3位', 'ポルトガル', '58.70人', '1位との差 26.35人', None),
        ],
        footer_note='※ 2022年の値がある138カ国の中での順位（各国の自己申告値）',
        source_line=SRC_LINE,
    )
    make_bars_flip(
        ASSETS / 'flip_s3.png',
        label='上位3カ国の医師密度',
        subtitle='人口1万人あたり医師数（WHO 2022年値）',
        bars=[
            ('1位 キューバ', 85.05, '85.05人', True),
            ('2位 ギリシャ', 65.76, '65.76人', False),
            ('3位 ポルトガル', 58.70, '58.70人', False),
        ],
        footer_note='1位と2位の差は 19.29人（約20人）',
        source_line=SRC_LINE,
    )
    make_bars_flip(
        ASSETS / 'flip_s4.png',
        label='日本との比較',
        subtitle='人口1万人あたり医師数（WHO 2022年値）',
        bars=[
            ('キューバ（1位）', 85.05, '85.05人', True),
            ('日本（61位）', 26.49, '26.49人', False),
        ],
        footer_note='キューバは日本の約3.2倍（85.05 ÷ 26.49）',
        source_line=SRC_LINE,
    )
    make_note_flip(
        ASSETS / 'flip_s5.png',
        label='キューバの医師数と人口',
        headline='医師9万4,066人・人口約1,098万人',
        bullets=[
            '医師数：9万4,066人（WHO 2022年値）',
            '人口：10,979,783人（世界銀行 2024年）',
            '参考：WHOの医師密度は85.05人（2022年値）',
        ],
        source_line='出典: WHO HWF_0002（2022年）／世界銀行 SP.POP.TOTL（2024年）',
        highlight_box=True,
    )
    make_note_flip(
        ASSETS / 'flip_s6.png',
        label='2022年 医師密度のまとめ',
        headline='1位はキューバ 85.05人',
        bullets=[
            '人口1万人あたり医師85.05人（WHO 2022年）',
            '2022年値あり138カ国中1位（2位ギリシャ 65.76人）',
            '日本は26.49人で61位・キューバは約3.2倍',
        ],
        source_line=SRC_SMALL,
        highlight_box=True,
    )


def build_spec():
    result = json.loads((ROOT / 'shorts' / 'cuba_doctors' / 'result.json').read_text(encoding='utf-8'))
    notes = (
        '・WHO Global Health Observatory（HWF_0001「Medical doctors (per 10,000)」、NHWA data portal、2025年12月更新）の2022年値より。キューバは人口1万人あたり医師85.05人で、2022年の値がある138カ国中1位です。\n'
        '・2位はギリシャ65.76人、3位はポルトガル58.70人、4位はジョージア55.38人、5位はオーストリア54.32人。\n'
        '・日本は26.49人で61位。キューバは日本の約3.2倍（85.05 ÷ 26.49 = 3.21）です。\n'
        '・キューバの医師数は94,066人（WHO HWF_0002、2022年値）、人口は10,979,783人（世界銀行、2024年）。\n'
        '・順位は2022年の値がある138カ国の中での順位です。医師数は各国の自己申告統計に基づく人数（headcount）で、定義・調査年・報告精度の差がありうるため、参考値としてご覧ください。'
    )
    refs = [
        f"{c['statement']} — {c['source_url']}"
        for c in result['claims']
    ]
    scenes = []
    for idx, sc in enumerate(result['scenes'], start=1):
        scenes.append({
            'text': sc['narration'],
            'big': '',
            'sub': '',
            'art': f'assets/cuba_doctors/flip_s{idx}.png',
            'flip': True,
            'src_small': SRC_SMALL if idx in (1, 2, 3, 4, 6) else '出典: WHO HWF_0002（2022年）／世界銀行（2024年）',
            'claim_ids': sc['claim_ids'],
        })
    spec = {
        'title': result['title'],
        'hook': result['hook'],
        'notes': notes,
        'refs': refs,
        'art': 'assets/cuba_doctors/flip_s1.png',
        'pron': 'shorts/cuba_doctors/pron.json',
        'scenes': scenes,
        'cta': False,
        'status': 'ready',
        'claims': result['claims'],
        'needs_research': [],
        'hook_card': False,
        'bgm': 'none',
        'credit': '・図表：当チャンネル作成の資料フリップ（WHO Global Health Observatoryおよび世界銀行の公表データをもとにした自作。画像生成AIは未使用）',
    }
    out = ROOT / 'data' / 'short_cuba_doctors.json'
    out.write_text(json.dumps(spec, ensure_ascii=False, indent=2) + '\n', encoding='utf-8')
    print('wrote', out.relative_to(ROOT))


if __name__ == '__main__':
    build_flips()
    build_spec()
