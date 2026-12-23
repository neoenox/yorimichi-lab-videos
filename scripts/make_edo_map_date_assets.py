"""edo_map_date の資料フリップを作る。実資料（NDL・PDM）を使い、シーンごとに見せ場を変える。

原本: 国立国会図書館デジタルコレクション「武州豊嶋郡江戸〔庄〕図」（PID 1286168, PDM）
      assets/edo_map_date/src_map.jpg に IIIF 画像を取得済み（git 管理外）

標準 v1.2 の前景フリップ（flip: true）用に、シーンごとの 1080x1400 画像を作る。
カード見出しは下部字幕と重複しない「手がかり①／部分拡大」等の分類ラベルにし、
台本の caption は spec 側の big ではなく下部字幕と上部見出しで見せる（big は空）。
flip_panel() は中央に配置するため、表示上の内容を y=340〜1295 に収め、
上部ヘッダー帯（y<330）と下部字幕帯（y>1300）に掛からないようにする。

usage: python scripts/make_edo_map_date_assets.py
出力: assets/edo_map_date/flip_s1.png 〜 flip_s7.png（1080x1400）
"""
import sys
from pathlib import Path

from PIL import Image, ImageDraw, ImageEnhance, ImageFont

sys.path.insert(0, str(Path(__file__).resolve().parent))
from make_short import display

ROOT = Path(__file__).resolve().parents[1]
SRC = ROOT / 'assets' / 'edo_map_date' / 'src_map.jpg'
OUT = ROOT / 'assets' / 'edo_map_date'
W, H = 1080, 1400
FONT = 'C:/Windows/Fonts/NotoSansJP-VF.ttf'
GOLD = (239, 201, 118)
DIM = (190, 205, 208)
WHITE = (245, 243, 232)
NAVY = (7, 24, 36)

# 原図のどこを見せるか（元画像の比率で指定）。デジタル化の色票・物差しは除く。
CROPS = {
    'full': (0.070, 0.082, 0.978, 0.872),   # 全体
    'text': (0.085, 0.605, 0.345, 0.865),   # 左下の詞書（文字ブロック。やや寄り）
    'names': (0.440, 0.330, 0.690, 0.570),  # 短冊状の屋敷名が並ぶ領域（やや寄り）
    'wide': (0.115, 0.120, 0.940, 0.815),   # やや引き（全体より少し寄る）
}
LABEL = {
    'full': '原図（全体）',
    'text': '部分拡大：詞書',
    'names': '部分拡大：屋敷名',
    'wide': '原図（やや寄り）',
}
# シーン順の見せ場と、カード上部の分類ラベル（result.json の scenes と1対1）
SCENE_CROPS = ['full', 'wide', 'text', 'names', 'full', 'full', 'wide']
SCENE_LABELS = [
    '資料：原図（全体）',
    '手がかり①：公式解説',
    '部分拡大：詞書',
    '手がかり②：屋敷名',
    '手がかり③：版の作り',
    '手がかりを整理',
    '原図（やや寄り）',
]

# フリップ内の配置（1080x1400 ローカル座標）。
# 表示時は +260px されるので、カード下端 1035 は表示 y=1295（字幕帯の上）。
CARD = (20, 80, W - 20, 1035)
LABEL_Y = 122
MAP_BOX = (55, 170, W - 55, 955)
NOTE_Y = 998


def font(size, weight=500):
    f = ImageFont.truetype(FONT, size)
    try:
        f.set_variation_by_axes([weight])
    except Exception:
        pass
    return f


def place_contain(src, box):
    """原図の切り出しを box に縦横比を保って収める。"""
    bw, bh = box[2] - box[0], box[3] - box[1]
    s = min(bw / src.width, bh / src.height)
    r = src.resize((max(1, round(src.width * s)), max(1, round(src.height * s))), Image.LANCZOS)
    x = box[0] + (bw - r.width) // 2
    y = box[1] + (bh - r.height) // 2
    return r, (x, y)


def build(idx, key, label, src):
    im = Image.new('RGB', (W, H), NAVY)
    d = ImageDraw.Draw(im, 'RGBA')

    # カード（フリップの外枠）
    d.rounded_rectangle(CARD, 22, fill=(10, 29, 45), outline=GOLD + (220,), width=4)

    # 分類ラベル（下部字幕・上部見出しと重複させない）
    d.text((W // 2, LABEL_Y), display(label), font=font(34, 600), fill=GOLD + (245,), anchor='mm')

    x0, y0, x1, y1 = CROPS[key]
    crop = src.crop((int(src.width * x0), int(src.height * y0),
                     int(src.width * x1), int(src.height * y1)))
    panel, (px, py) = place_contain(crop, MAP_BOX)
    # 文字が乗るので少し沈める（原図の色は残す）
    panel = ImageEnhance.Brightness(panel).enhance(0.84)
    im.paste(panel, (px, py))
    d.rectangle((px - 2, py - 2, px + panel.width + 2, py + panel.height + 2),
                outline=(120, 142, 150, 180), width=2)

    # 加工の明示（字幕帯に掛からない位置）
    d.text((W // 2, NOTE_Y), '原図の一部を暗く加工しています。史実の再現図ではありません。',
           font=font(22, 500), fill=DIM + (215,), anchor='mm')

    path = OUT / f'flip_s{idx}.png'
    im.save(path, optimize=True)
    print('wrote', path.name, path.stat().st_size, 'bytes')


def ensure_src():
    """原本が無ければ NDL の IIIF から取得する（PDM）。"""
    if SRC.exists():
        return
    import requests
    url = 'https://dl.ndl.go.jp/api/iiif/1286168/R0000001/full/1600,/0/default.jpg'
    r = requests.get(url, timeout=120)
    r.raise_for_status()
    SRC.parent.mkdir(parents=True, exist_ok=True)
    SRC.write_bytes(r.content)
    print('downloaded', SRC, SRC.stat().st_size, 'bytes')


def main():
    ensure_src()
    src = Image.open(SRC).convert('RGB')
    print('src', src.size)
    if len(SCENE_CROPS) != len(SCENE_LABELS):
        raise SystemExit('SCENE_CROPS と SCENE_LABELS の長さが一致しません')
    for i, (key, label) in enumerate(zip(SCENE_CROPS, SCENE_LABELS), 1):
        build(i, key, label, src)


if __name__ == '__main__':
    main()
