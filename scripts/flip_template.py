"""全シーン資料フリップ用の共通テンプレート（冒頭2秒「大数字＋赤枠ハイライト」対応）。

配置の制約（make_short2 の flip_panel は 1080x1400 を y=260 から中央配置する）:
    表示時の上部ヘッダー帯（y<330）と下部字幕帯（y>1300）に掛けないため、
    画像内の要素はすべて y=80〜1035（表示 y=340〜1295）に収める。

冒頭0〜3秒ルール（shorts-standard/PROMPT.md / 20261225_ask_studio_strategy.md）:
    - 「結論：〇〇」の文字カード（hook_card=true）は使わない。
    - 代わりに、一次資料の「大数字＋赤枠ハイライト」を視覚フックとして提示する。
"""
from pathlib import Path

from PIL import Image, ImageDraw, ImageFont

FONT = 'C:/Windows/Fonts/NotoSansJP-VF.ttf'
W, H = 1080, 1400
NAVY = (7, 24, 36)
CARD_BG = (10, 29, 45)
ROW_BG = (15, 36, 54)
GOLD = (239, 201, 118)
WHITE = (245, 243, 232)
DIM = (190, 205, 208)
RED_ACCENT = (235, 78, 82)
RED_TINT = (48, 20, 28)

CARD = (20, 80, W - 20, 1035)


def load_font(size, weight=500):
    """NotoSansJP-VF を指定サイズ・ウェイトで読み込む。"""
    f = ImageFont.truetype(FONT, size)
    try:
        f.set_variation_by_axes([weight])
    except Exception:
        pass
    return f


def _base_card(label):
    im = Image.new('RGB', (W, H), NAVY)
    d = ImageDraw.Draw(im, 'RGBA')
    d.rounded_rectangle(CARD, 24, fill=CARD_BG, outline=GOLD + (225,), width=4)
    d.text((W // 2, 132), label, font=load_font(38, 700), fill=GOLD + (245,), anchor='mm')
    d.line((70, 174, W - 70, 174), fill=(120, 145, 160, 120), width=2)
    return im, d


def _save(im, out_path):
    p = Path(out_path)
    p.parent.mkdir(parents=True, exist_ok=True)
    im.save(p, optimize=True)
    return p


def make_hook_flip(
    out_path,
    label,
    big_number,
    unit_or_sub,
    caption_line,
    source_line,
    *,
    badge=None,
):
    """冒頭2秒テンプレ: 赤枠ハイライト＋大数字＋一次資料出典のフリップを生成する。"""
    im, d = _base_card(label)

    # 赤枠ハイライトボックス（視覚フック）
    box = (64, 230, W - 64, 700)
    d.rounded_rectangle(box, 28, fill=RED_TINT, outline=RED_ACCENT, width=6)

    if badge:
        bw = min(560, max(240, len(badge) * 34 + 60))
        bx0 = (W - bw) // 2
        d.rounded_rectangle((bx0, 204, bx0 + bw, 258), 16, fill=RED_ACCENT)
        d.text((W // 2, 231), badge, font=load_font(30, 700), fill=WHITE, anchor='mm')

    # 大数字（文字数に応じてサイズ自動調整）
    num_size = 164 if len(big_number) <= 6 else (126 if len(big_number) <= 9 else 96)
    d.text((W // 2, 435), big_number, font=load_font(num_size, 800), fill=WHITE, anchor='mm')
    d.text((W // 2, 595), unit_or_sub, font=load_font(44, 700), fill=GOLD, anchor='mm')

    # 補足1行（下部字幕と重複させない短い文脈）
    d.text((W // 2, 805), caption_line, font=load_font(40, 600), fill=WHITE, anchor='mm')

    # 出典
    d.text((W // 2, 985), source_line, font=load_font(28, 500), fill=DIM, anchor='mm')
    return _save(im, out_path)


def make_ranking_flip(out_path, label, subtitle, rows, footer_note, source_line):
    """順位表フリップ。rows は (rank, title, value, sub_detail, highlight_mode) の配列。

    highlight_mode: 'red' | 'gold' | None
    """
    im, d = _base_card(label)
    d.text((W // 2, 215), subtitle, font=load_font(34, 600), fill=WHITE, anchor='mm')

    y = 268
    n = max(1, len(rows))
    row_h = min(195, (590 - (n - 1) * 20) // n)
    for rank, title, val, sub_detail, mode in rows:
        if mode == 'red':
            fill, outline, w = RED_TINT, RED_ACCENT, 5
            rcol = RED_ACCENT
        elif mode == 'gold':
            fill, outline, w = (18, 42, 62), GOLD, 4
            rcol = GOLD
        else:
            fill, outline, w = ROW_BG, (95, 118, 130), 2
            rcol = DIM

        d.rounded_rectangle((56, y, W - 56, y + row_h), 18, fill=fill, outline=outline, width=w)
        d.text((95, y + row_h * 0.34), rank, font=load_font(44, 700), fill=rcol, anchor='lm')
        d.text((95, y + row_h * 0.72), title, font=load_font(40, 600), fill=WHITE, anchor='lm')
        d.text((W - 95, y + row_h * 0.36), val, font=load_font(64, 800), fill=GOLD if mode else WHITE, anchor='rm')
        if sub_detail:
            d.text((W - 95, y + row_h * 0.75), sub_detail, font=load_font(30, 500), fill=DIM, anchor='rm')
        y += row_h + 20

    if footer_note:
        d.text((W // 2, 915), footer_note, font=load_font(30, 500), fill=DIM, anchor='mm')
    d.text((W // 2, 985), source_line, font=load_font(28, 500), fill=DIM, anchor='mm')
    return _save(im, out_path)


def make_bars_flip(out_path, label, subtitle, bars, footer_note, source_line):
    """横棒グラフフリップ。bars は (name, pct_float, value_text, highlight_bool) の配列。"""
    im, d = _base_card(label)
    d.text((W // 2, 215), subtitle, font=load_font(34, 600), fill=WHITE, anchor='mm')

    max_pct = max((b[1] for b in bars), default=1.0) or 1.0
    y = 285
    step = min(175, 580 // max(1, len(bars)))
    bar_x0, bar_x1 = 76, W - 76
    bar_w = bar_x1 - bar_x0
    for name, pct, val_text, hi in bars:
        d.text((bar_x0, y), name, font=load_font(38, 700 if hi else 500), fill=WHITE, anchor='lt')
        d.text((bar_x1, y), val_text, font=load_font(38, 700), fill=GOLD if hi else WHITE, anchor='rt')
        track_y0, track_y1 = y + 54, y + 104
        d.rounded_rectangle((bar_x0, track_y0, bar_x1, track_y1), 12, fill=(22, 46, 66))
        fill_w = max(24, int(bar_w * (pct / max_pct)))
        bar_col = RED_ACCENT if hi else (88, 152, 190)
        d.rounded_rectangle((bar_x0, track_y0, bar_x0 + fill_w, track_y1), 12, fill=bar_col)
        y += step

    if footer_note:
        d.text((W // 2, 915), footer_note, font=load_font(30, 500), fill=DIM, anchor='mm')
    d.text((W // 2, 985), source_line, font=load_font(28, 500), fill=DIM, anchor='mm')
    return _save(im, out_path)


def make_note_flip(out_path, label, headline, bullets, source_line, *, highlight_box=False):
    """一次資料の要点・定義・まとめ用フリップ。"""
    im, d = _base_card(label)
    if highlight_box:
        d.rounded_rectangle((60, 225, W - 60, 385), 20, fill=RED_TINT, outline=RED_ACCENT, width=5)
    else:
        d.rounded_rectangle((60, 225, W - 60, 385), 20, fill=ROW_BG, outline=GOLD, width=3)
    d.text((W // 2, 305), headline, font=load_font(48, 700), fill=GOLD if not highlight_box else WHITE, anchor='mm')

    y = 445
    for b in bullets:
        d.rounded_rectangle((70, y, W - 70, y + 115), 14, fill=ROW_BG, outline=(85, 108, 122), width=2)
        d.text((102, y + 57), b, font=load_font(34, 500), fill=WHITE, anchor='lm')
        y += 138

    d.text((W // 2, 985), source_line, font=load_font(28, 500), fill=DIM, anchor='mm')
    return _save(im, out_path)
