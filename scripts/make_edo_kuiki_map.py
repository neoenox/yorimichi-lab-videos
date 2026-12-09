"""edo_kuiki の朱引模式図を作る。国土数値情報 N03 由来の23区ポリゴン（assets/edo_kuiki/tokyo23_wards.geojson）に、
朱引の範囲を模式図として重ねる。区界は実形状、朱引線は主要河川の近似ポリライン（模式図）。

usage: python scripts/make_edo_kuiki_map.py
出力: assets/edo_kuiki/map_shubiki.png（1080x1280、flip_panel 用）
"""
import json
import math
from pathlib import Path

from PIL import Image, ImageDraw, ImageFont

ROOT = Path(__file__).resolve().parents[1]
SRC = ROOT / 'assets' / 'edo_kuiki' / 'tokyo23_wards.geojson'
OUT = ROOT / 'assets' / 'edo_kuiki' / 'map_shubiki.png'
W, H = 1080, 1280
FONT = 'C:/Windows/Fonts/NotoSansJP-VF.ttf'

BG = (8, 22, 34)
SEA = (10, 30, 46)
LAND_OUT = (16, 38, 56)
LAND_EDGE = (38, 66, 92)
GOLD = (214, 164, 60)
GOLD_HI = (240, 196, 92)
GOLD_DIM = (120, 96, 40)
AKA = (216, 72, 54)
WHITE = (235, 240, 244)
DIM = (150, 170, 182)

# 朱引内（濃）と一部（淡）。ナレーションと概要欄に合わせる
SOLID = {'千代田区', '中央区', '港区', '文京区', '台東区', '墨田区', '江東区'}
PART = {'新宿区', '渋谷区', '豊島区', '北区', '板橋区', '練馬区', '荒川区', '品川区', '目黒区'}

# 朱引の模式図（lon, lat）。北=荒川・石神井川下流、東=中川、南=目黒川、西=神田上水。
# 実際の河川の正確な測量ではなく、主要な屈曲を拾った概略線。
BOUNDARY = [
    (139.612, 35.768),   # 石神井川×荒川 合流付近（北西端）
    (139.660, 35.772),
    (139.720, 35.772),
    (139.780, 35.768),
    (139.830, 35.752),
    (139.850, 35.720),   # 中川北端〜亀戸
    (139.838, 35.695),   # 亀戸〜砂町
    (139.818, 35.668),   # 門前仲町
    (139.792, 35.648),   # 佃〜晴海（中川河口）
    (139.762, 35.636),   # 海岸沿い
    (139.718, 35.616),   # 品川沖〜目黒川河口
    (139.676, 35.598),   # 目黒川河口
    (139.668, 35.614),   # 目黒川を遡上
    (139.690, 35.632),   # 目黒
    (139.710, 35.648),   # 目黒川源流域（世田谷・目黒境）
    (139.735, 35.668),   # 南西角（千駄ヶ谷・霞ヶ関付近の概略）
    (139.752, 35.682),   # 神田上水南端（神田橋・内堀）
    (139.735, 35.700),   # 飯田橋〜神田川筋
    (139.712, 35.716),   # 目白〜本郷
    (139.688, 35.732),   # 駒込〜西巣鴨
    (139.660, 35.750),   # 板橋区西部
    (139.628, 35.764),   # 石神井川下流筋
]

RIVER_LABELS = [
    ('中川', 139.826, 35.700),
    ('目黒川', 139.700, 35.618),
    ('神田上水', 139.700, 35.724),
    ('荒川', 139.742, 35.782),
    ('石神井川', 139.622, 35.772),
]


def merc(lon, lat):
    x = math.radians(lon)
    y = math.log(math.tan(math.pi / 4 + math.radians(lat) / 2))
    return x, y


def main():
    try:
        feats = json.loads(SRC.read_text(encoding='utf8'))['features']
    except (OSError, ValueError, KeyError) as e:
        raise SystemExit(f'区界データを読めません: {SRC}（{type(e).__name__}: {e}）') from e
    polys = []  # (name, [rings of [(x,y) mercator]])
    for f in feats:
        name = f['properties']['N03_004']
        geom = f['geometry']
        plist = geom['coordinates'] if geom['type'] == 'MultiPolygon' else [geom['coordinates']]
        rings = []
        for poly in plist:
            for ring in poly:
                rings.append([merc(lon, lat) for lon, lat in ring])
        polys.append((name, rings))

    # ビューポート: 全ポリゴンの外接 + 余白。画像比に合わせて広い方を拡張。
    xs = [p[0] for _, rings in polys for r in rings for p in r]
    ys = [p[1] for _, rings in polys for r in rings for p in r]
    x0, x1, y0, y1 = min(xs), max(xs), min(ys), max(ys)
    mx = (x1 - x0) * 0.10
    my = (y1 - y0) * 0.10
    x0, x1, y0, y1 = x0 - mx, x1 + mx, y0 - my, y1 + my
    aspect = W / H
    if (x1 - x0) / (y1 - y0) > aspect:  # 横長 → 縦を足す
        cy = (y0 + y1) / 2
        hy = (x1 - x0) / aspect / 2
        y0, y1 = cy - hy, cy + hy
    else:  # 縦長 → 横を足す
        cx = (x0 + x1) / 2
        hx = (y1 - y0) * aspect / 2
        x0, x1 = cx - hx, cx + hx

    def px(p):
        x, y = p
        return ((x - x0) / (x1 - x0) * W, (1 - (y - y0) / (y1 - y0)) * H)

    im = Image.new('RGB', (W, H), BG)
    d = ImageDraw.Draw(im)
    font_s = ImageFont.truetype(FONT, 26)
    font_m = ImageFont.truetype(FONT, 34)

    # 区ポリゴン
    for name, rings in polys:
        for r in rings:
            pts = [px(p) for p in r]
            if name in SOLID:
                d.polygon(pts, fill=(GOLD[0], GOLD[1], GOLD[2]))
                d.line(pts + [pts[0]], fill=GOLD_HI, width=3)
            elif name in PART:
                d.polygon(pts, fill=(GOLD[0] // 4, GOLD[1] // 3, GOLD[2] // 5))
                d.line(pts + [pts[0]], fill=GOLD_DIM, width=3)
            else:
                d.polygon(pts, fill=LAND_OUT)
                d.line(pts + [pts[0]], fill=LAND_EDGE, width=2)

    # 23区の主要ポリゴンに実質的な穴は無い。MultiPolygon の別島は上で個別処理済み。
    # （かつて no-op の for ループがここにあったが、何もしないので削除）

    # 朱引線（模式図）
    bpts = [px(merc(lon, lat)) for lon, lat in BOUNDARY]
    d.line(bpts + [bpts[0]], fill=AKA, width=9, joint='curve')
    d.line(bpts + [bpts[0]], fill=(255, 190, 160), width=3, joint='curve')

    # 河川ラベル
    for label, lon, lat in RIVER_LABELS:
        x, y = px(merc(lon, lat))
        d.text((x, y), label, font=font_s, fill=(255, 214, 190), anchor='mm',
               stroke_width=3, stroke_fill=(8, 22, 34))

    # 区名（朱引内のコアだけ小さく）
    for name, rings in polys:
        if name not in SOLID:
            continue
        cx = sum(p[0] for r in rings[:1] for p in r) / len(rings[0])
        cy = sum(p[1] for r in rings[:1] for p in r) / len(rings[0])
        x, y = px((cx, cy))
        d.text((x, y), name.replace('区', ''), font=font_m, fill=(30, 22, 6), anchor='mm')

    # 凡例
    lx, ly = 36, 36
    d.rounded_rectangle((lx - 16, ly - 14, lx + 560, ly + 210), 14, fill=(7, 24, 36, 215))
    d.rectangle((lx, ly, lx + 34, ly + 34), fill=GOLD)
    d.text((lx + 48, ly + 17), '朱引内（全域・ほぼ全域）', font=font_s, fill=WHITE, anchor='lm')
    d.rectangle((lx, ly + 52, lx + 34, ly + 86), fill=(GOLD[0] // 4, GOLD[1] // 3, GOLD[2] // 5), outline=GOLD_DIM)
    d.text((lx + 48, ly + 69), '一部を含む', font=font_s, fill=WHITE, anchor='lm')
    d.rectangle((lx, ly + 104, lx + 34, ly + 138), fill=LAND_OUT, outline=LAND_EDGE)
    d.text((lx + 48, ly + 121), '圏外', font=font_s, fill=WHITE, anchor='lm')
    d.line([(lx, ly + 168), (lx + 34, ly + 168)], fill=AKA, width=6)
    d.text((lx + 48, ly + 168), '朱引（1818年・模式図）', font=font_s, fill=(255, 214, 190), anchor='lm')

    d.text((W / 2, H - 40), '区界: 国土数値情報（行政区域）／朱引線は模式図', font=font_s,
           fill=DIM, anchor='mm')

    im.save(OUT)
    print('saved', OUT)


if __name__ == '__main__':
    main()
