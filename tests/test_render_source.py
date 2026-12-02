"""Short の背景と BGM の選択。外部パッケージ(ytcore)との挙動差を出さないための回帰テスト。"""
import json
import sys
from pathlib import Path
import pytest

SCRIPTS = Path(__file__).resolve().parents[1] / 'scripts'
sys.path.insert(0, str(SCRIPTS))
import make_short as M
import make_short2 as ms2


@pytest.fixture
def called(monkeypatch):
    """vid_frame / bg を、ffmpeg を呼ばずに記録へ差し替える。"""
    calls = []
    blank = ms2.Image.new('RGB', (4, 4))
    monkeypatch.setattr(ms2, 'vid_frame', lambda path, dim, key, dur: calls.append(('vid', path, round(dur, 2))) or blank)
    monkeypatch.setattr(ms2, 'bg', lambda path, zoom, dim, fit: calls.append(('art', path)) or blank)
    return calls


def test_background_uses_video_clip_when_vid_is_set(called):
    spec = {'art': 'assets/x/art/bg.png', 'scenes': [{'vid': 'assets/x/fv/clip1.mp4'}]}
    im = ms2.background(spec, spec['scenes'][0], {'i': 0, 'start': 2.0, 'end': 5.0}, 0.0)
    assert im.mode == 'RGBA'
    assert called == [('vid', 'assets/x/fv/clip1.mp4', 3.55)]


def test_background_falls_back_to_art(called):
    spec = {'art': 'assets/x/art/bg.png', 'scenes': [{'art': 'assets/x/art/s1.png'}]}
    ms2.background(spec, spec['scenes'][0], {'i': 0, 'start': 0.0, 'end': 3.0}, 0.5)
    assert called == [('art', 'assets/x/art/s1.png')]


def test_bgm_default_comes_from_channel_toml():
    f, credit = M.bgm_of({})
    assert f.is_file() and f.name == 'maou_bgm_piano12.mp3'
    assert '魔王魂' in credit


def test_bgm_name_selects_the_track():
    f, credit = M.bgm_of({'bgm': 'piano12'})
    assert f.is_file()
    assert 'ピアノ12' in credit


def test_bgm_none_has_no_track():
    assert M.bgm_of({'bgm': 'none'}) == (None, '')


def test_bgm_unknown_name_stops():
    with pytest.raises(SystemExit):
        M.bgm_of({'bgm': 'piano999'})


@pytest.fixture
def spec_file(tmp_path):
    """レンダラ用 spec を一時ファイルに書く。"""
    def write(scenes):
        p = tmp_path / 'short_unit.json'
        p.write_text(json.dumps({'scenes': scenes}, ensure_ascii=False), encoding='utf-8')
        return p
    return write


def test_bg_check_accepts_video_background(spec_file):
    import shorts_standard as S
    issues = S.bg_check(spec_file([{'vid': 'assets/x/fv/clip1.mp4'}, {'end': True}]))
    assert [m for lv, m in issues if lv == 'ERROR'] == []


def test_bg_check_rejects_still_background(spec_file):
    import shorts_standard as S
    issues = S.bg_check(spec_file([{'art': 'assets/x/art/bg.png'}]))
    assert any('vid' in m for lv, m in issues if lv == 'ERROR')


def test_bg_check_allows_explanatory_flip(spec_file):
    import shorts_standard as S
    issues = S.bg_check(spec_file([{'art': 'assets/x/art/fig.png', 'flip': True}, {'end': True}]))
    assert [m for lv, m in issues if lv == 'ERROR'] == []


def test_background_draws_flip_as_panel_not_background(called, tmp_path):
    """flip: true の静止画は背景ではなく説明用フリップ（カード）として置く。"""
    art = tmp_path / 'fig.png'
    art.write_bytes(b'')  # 中身は使わない（Image.open を差し替える）
    img = ms2.Image.new('RGB', (400, 300), (200, 200, 200))
    monkeypatch = pytest.MonkeyPatch()
    try:
        monkeypatch.setattr(ms2.Image, 'open', lambda p: img)
        im = ms2.background({'art': 'unused'}, {'art': str(art), 'flip': True},
                            {'i': 0, 'start': 0.0, 'end': 3.0}, 0.5)
    finally:
        monkeypatch.undo()
    assert im.size == (1080, 1920)
    assert im.mode == 'RGBA'
    assert called == []          # bg() には渡っていない＝背景として敷いていない
    assert im.getpixel((5, 5))[:3] == (7, 24, 36)   # 下端は暗い下地のまま
