"""12/31枠「最深積雪ランキング」のフリップ画像を作る（assets/deepest_snow_ibukiyama/flip_ranking.png）。

値は気象庁「歴代全国ランキング」（2026-12-17確認）:
    1位 滋賀県・伊吹山 1182cm（1927年2月14日）
    2位 青森県・酸ヶ湯 566cm（2013年2月26日）

配置の制約（make_short2 の flip_panel は画像を 1080x1920 に中央配置する）:
    ヘッダー帯（y<330）に内容を入れない。字幕帯（y>1300）にも入れない。
    1080x1400 の画像は y=260 から置かれるので、内容は画像内 y=140〜1035 に収める。

usage: python scripts/make_flip_deepest_snow.py
"""
from pathlib import Path

from PIL import Image, ImageDraw, ImageFont

ROOT = Path(__file__).resolve().parents[1]
OUT = ROOT / 'assets' / 'deepest_snow_ibukiyama' / 'flip_ranking.png'
FONT = 'C:/Windows/Fonts/NotoSansJP-VF.ttf'

W, H = 1080, 1400
NAVY = (9, 22, 34)
GOLD = (239, 201, 118)
WHITE = (245, 243, 232)
DIM = (190, 205, 208)


def f(sz):
    return ImageFont.truetype(FONT, sz)


def main():
    OUT.parent.mkdir(parents=True, exist_ok=True)
    im = Image.new('RGB', (W, H), NAVY)
    d = ImageDraw.Draw(im)
    d.rounded_rectangle((20, 80, W - 20, 1035), 24, outline=GOLD, width=4)
    d.text((W // 2, 140), '最深積雪ランキング', font=f(68), fill=GOLD, anchor='mm')
    d.text((W // 2, 215), '気象庁「歴代全国ランキング」', font=f(38), fill=WHITE, anchor='mm')
    rows = [
        ('1位', '滋賀県・伊吹山', '1182cm', '1927年2月14日', True),
        ('2位', '青森県・酸ヶ湯', '566cm', '2013年2月26日', False),
    ]
    y = 300
    for rank, place, val, date, top in rows:
        h = 270 if top else 220
        d.rounded_rectangle((60, y, W - 60, y + h), 20,
                            fill=(17, 38, 56) if top else (14, 32, 48),
                            outline=GOLD if top else (90, 110, 120), width=3)
        d.text((110, y + 40), rank, font=f(52), fill=GOLD if top else DIM)
        d.text((110, y + 115), place, font=f(48), fill=WHITE)
        d.text((W - 110, y + 60), val, font=f(105 if top else 85), fill=GOLD if top else WHITE, anchor='rm')
        d.text((W - 110, y + (175 if top else 160)), date, font=f(34), fill=DIM, anchor='rm')
        y += h + 26
    d.text((W // 2, y + 45), '各地点の観測史上1位の値・上位20位まで', font=f(32), fill=DIM, anchor='mm')
    d.text((W // 2, y + 100), '伊吹山は現在観測を実施していません', font=f(32), fill=DIM, anchor='mm')
    d.text((W // 2, y + 165), '出典: 気象庁（2026年12月17日確認）', font=f(30), fill=DIM, anchor='mm')
    im.save(OUT)
    print('saved', OUT, im.size)


if __name__ == '__main__':
    main()
