"""vp.py の純粋関数（フォント・画像なしで動く部分）の回帰テスト。

vp.py は60日で最多変更のホットスポットだが pytest 対象のテストが無かった。
ここでは描画に依存しない関数だけを固定する。numpy/PIL 等が無い環境では skip。
"""
import sys
from pathlib import Path

import pytest

SCRIPTS = Path(__file__).resolve().parents[1] / 'scripts'
sys.path.insert(0, str(SCRIPTS))
vp = pytest.importorskip('vp')


def test_ease_bounds_and_midpoint():
    assert vp.ease(0) == 0
    assert vp.ease(1) == 1
    assert vp.ease(-0.5) == 0
    assert vp.ease(1.5) == 1
    assert vp.ease(0.5) == pytest.approx(0.5)


def test_split_clauses_short_text_untouched():
    assert vp.split_clauses('短い文', maxc=42) == ['短い文']


def test_split_clauses_splits_on_commas_within_limit():
    txt = 'あ' * 20 + '、' + 'い' * 20 + '、' + 'う' * 20
    parts = vp.split_clauses(txt, maxc=42)
    assert len(parts) > 1
    for p in parts:
        assert len(p) <= 42
    # 読点は各断片の末尾に残る（表示用）
    assert all(p.endswith('、') for p in parts[:-1])


def test_sentences_strips_and_restores_period():
    sc = {'narration': '一つ目。二つ目!  三つ目。'}
    assert vp.sentences(sc) == ['一つ目。', '二つ目!  三つ目。']


def test_conv_display_only_touches_text_keys():
    spec = {'title': 'hello', 'meta': '一二三', 'nested': {'title': 'world', 'x': 1}}
    out = vp._conv_display(spec)
    assert out['title'] == 'hello'
    assert out['meta'] == '一二三'
    assert out['nested']['title'] == 'world'
    assert out['nested']['x'] == 1
