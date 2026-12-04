"""jyoya_108 の比較カード（フリップ用）を作る。寺院ごとの除夜の鐘の数え方を一覧にする。

カードは 1080x1280 で中央配置（表示 y=320〜1600）されるが、字幕ボックスが y=1326〜1540 に
重なるため、内容は画像上部〜y=1000 に収め、下部は背景色のままにする（字幕に潜ってよい領域）。

usage: python scripts/make_joya_compare.py
出力: assets/jyoya_108/compare.png（1080x1280、flip_panel 用）
"""
from pathlib import Path

from PIL import Image, ImageDraw, ImageFont

ROOT = Path(__file__).resolve().parents[1]
OUT = ROOT / 'assets' / 'jyoya_108' / 'compare.png'
W, H = 1080, 1280
FONT = 'C:/Windows/Fonts/NotoSansJP-VF.ttf'

BG = (8, 22, 34)
PANEL = (14, 34, 50)
GOLD = (214, 164, 60)
GOLD_HI = (240, 196, 92)
WHITE = (235, 240, 244)
DIM = (150, 170, 182)
AKA = (216, 72, 54)


def main():
    im = Image.new('RGB', (W, H), BG)
    d = ImageDraw.Draw(im)
    f_title = ImageFont.truetype(FONT, 52)
    f_head = ImageFont.truetype(FONT, 38)
    f_big = ImageFont.truetype(FONT, 58)
    f_mid = ImageFont.truetype(FONT, 32)
    f_small = ImageFont.truetype(FONT, 26)

    d.text((W / 2, 80), '除夜の鐘の数え方', font=f_title, fill=GOLD_HI, anchor='mm')
    d.text((W / 2, 140), '寺によって違う', font=f_mid, fill=DIM, anchor='mm')

    rows = [
        ('浅草寺', '108回 ＋ 捨て鐘3回', '合わせて計111回の鐘が鳴る', GOLD),
        ('知恩院', '108回', '僧侶17人が掛け声で撞く', GOLD),
        ('浄土真宗の寺院', '回数に決まりなし', '「煩悩の数は計り知れない」とする寺も', AKA),
    ]
    y = 200
    for name, num, note, accent in rows:
        d.rounded_rectangle((60, y, W - 60, y + 240), 20, fill=PANEL,
                            outline=accent, width=5)
        d.rectangle((60, y, 60 + 14, y + 240), fill=accent)
        d.text((115, y + 58), name, font=f_head, fill=WHITE, anchor='lm')
        d.text((115, y + 128), num, font=f_big, fill=GOLD_HI, anchor='lm')
        d.text((115, y + 198), note, font=f_mid, fill=DIM, anchor='lm')
        y += 255

    d.text((W / 2, 955), '出典: 浅草寺・知恩院・浄土真宗本願寺派鹿児島別院 公式サイト／模式図',
           font=f_small, fill=DIM, anchor='mm')

    im.save(OUT)
    print('saved', OUT)


if __name__ == '__main__':
    main()
