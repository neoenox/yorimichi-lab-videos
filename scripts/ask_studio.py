"""YouTube Studio の Ask Studio に質問する（CDP + Playwright）。

前提:
    自動化プロファイルの Chrome を CDP で起動し、寄り道ラボにログイン済みであること。
    既定の接続先は http://127.0.0.1:9333 （STUDIO_CDP_PORT で変更可）。
    Chrome 158 以降は connect_over_cdp が失敗するため、その場合は
    C:\\Users\\neoen\\.chrome-automation を Playwright が直接起動する
    （STUDIO_PROFILE で変更可。CDP 用の Chrome は閉じておくこと）。

usage:
    python scripts/ask_studio.py "チャンネルの調子を教えて" --slug growth
    python scripts/ask_studio.py --question-file docs/question.md --slug growth
    python scripts/ask_studio.py "質問" --slug growth --force

返答は out/ask_studio_<slug>.md に保存される。既存ファイルは --force なしでは上書きしない。
安全装置: チャンネルIDが CHANNEL_ID と一致しなければ質問しない。
"""
import argparse
import os
import sys
from datetime import datetime, timedelta, timezone
from pathlib import Path

ROOT = Path(__file__).resolve().parents[1]
os.environ.setdefault('PYTHONIOENCODING', 'utf8')

CHANNEL_ID = 'UCN_do9fcssctmkrNsRWOO9A'  # 寄り道ラボ
STUDIO_URL = ('https://studio.youtube.com/channel/%s/'
              'analytics/hub_overview') % CHANNEL_ID
INPUT_SELECTOR = 'div[contenteditable="true"][aria-label="質問する"]'
DISCLAIMER = 'AI は不正確な情報を表示'


def safe_eval(page, expression, arg=None):
    """Studio occasionally reloads while a CDP client is attached."""
    for _ in range(6):
        try:
            return page.evaluate(expression, arg)
        except Exception as e:
            if 'Execution context was destroyed' not in str(e) and 'Navigation' not in str(e):
                raise
            page.wait_for_timeout(2000)
    raise RuntimeError('Studio page kept reloading')

def connect():
    """CDP の Chrome につなぐ。Chrome 158 + Playwright 1.65 では
    `connect_over_cdp` が `Browser.setDownloadBehavior` で失敗するので、
    その場合は同じプロファイルを直接起動する（CDP 用 Chrome は閉じておくこと）。
    """
    from playwright.sync_api import sync_playwright
    port = os.environ.get('STUDIO_CDP_PORT', '9333')
    profile = os.environ.get('STUDIO_PROFILE', r'C:\Users\neoen\.chrome-automation')
    pw = sync_playwright().start()
    try:
        browser = pw.chromium.connect_over_cdp('http://127.0.0.1:%s' % port)
        ctx = browser.contexts[0]
    except Exception as e:
        msg = str(e)
        # CDP がそもそも起動していない（ECONNREFUSED）場合も、同じプロファイルの直接起動で代替する。
        if not any(k in msg for k in ('setDownloadBehavior', 'Browser context', 'ECONNREFUSED', 'connect_over_cdp')):
            raise
        print('[info] connect_over_cdp が使えないため、プロファイルを直接起動します', file=sys.stderr)
        ctx = pw.chromium.launch_persistent_context(
            profile, headless=False, channel='chrome',
            args=['--no-first-run', '--no-default-browser-check'])
    page = next((p for p in ctx.pages if CHANNEL_ID in p.url), None)
    if page is None:
        page = ctx.new_page()
        page.goto(STUDIO_URL, wait_until='domcontentloaded')
    return pw, page


def check_channel(page):
    """Channel ID in the URL is the guard; never ask on a different channel."""
    if CHANNEL_ID not in page.url:
        if 'studio.youtube.com' in page.url:
            raise RuntimeError('wrong channel: %s' % page.url)
        page.goto(STUDIO_URL, wait_until='domcontentloaded')
    safe_eval(page, "() => document.body.textContent.includes('寄り道ラボ')")


def norm(s):
    """Studio collapses newlines in the message bubble; compare on whitespace-normalized text."""
    return ' '.join((s or '').split())


def ask(page, question):
    # Ask Studio のパネルは開いてから入力欄が出るまで数秒かかる（10〜20秒かかることもある）。
    for i in range(30):
        if page.locator(INPUT_SELECTOR).count():
            break
        if i % 5 == 0:
            try:
                page.get_by_role('button', name='Ask Studio').first.click(timeout=15000)
            except Exception:
                pass  # すでに開いている場合はボタンが無い
        page.wait_for_timeout(1000)
    box = page.locator(INPUT_SELECTOR)
    box.first.wait_for(state='visible', timeout=30000)
    # パネル開閉のアニメーション中は祖先に inert が付き、fill が "element is inert" で落ちる。
    for _ in range(20):
        inert = page.evaluate(
            "s => { const e = document.querySelector(s); return !e || e.closest('[inert]') !== null; }",
            INPUT_SELECTOR)
        if not inert:
            break
        page.wait_for_timeout(500)
    # fill が "element is inert" で落ちる場合があるので、クリックしてからキーボードで入力する
    try:
        box.first.click(timeout=15000)
        page.wait_for_timeout(500)
        page.keyboard.insert_text(question)
    except Exception:
        box.first.fill(question)
    page.wait_for_timeout(500)
    box.first.press('Enter')
    q = norm(question)
    for _ in range(2):
        try:
            page.wait_for_function(
                """q => { const t = (document.body.innerText || '').replace(/\\s+/g, ' ').trim();
                           const i = t.lastIndexOf(q);
                           return i >= 0 && t.slice(i + q.length).length > 600; }""",
                arg=q, timeout=90000)
            break
        except Exception as e:
            if 'Execution context was destroyed' not in str(e) and 'Navigation' not in str(e):
                raise
    text = norm(safe_eval(page, 'document.body.innerText'))
    i = text.rfind(q)
    if i < 0:
        raise RuntimeError('question not found in page text (answer not captured)')
    answer = text[i + len(q):].split(norm(DISCLAIMER))[0].strip()
    return answer


def main(argv=None):
    ap = argparse.ArgumentParser(description='Ask Studio に質問する')
    ap.add_argument('question', nargs='?', help='質問文')
    ap.add_argument('--question-file', help='質問文のファイル')
    ap.add_argument('--slug', required=True, help='出力名（out/ask_studio_<slug>.md）')
    ap.add_argument('--out-dir', default=str(ROOT / 'out'))
    ap.add_argument('--force', action='store_true', help='既存の返答を上書きする')
    a = ap.parse_args(argv)

    if bool(a.question) == bool(a.question_file):
        ap.error('質問は位置引数か --question-file のどちらか1つを指定')
    question = (Path(a.question_file).read_text(encoding='utf8')
                if a.question_file else a.question).strip()
    out = Path(a.out_dir) / ('ask_studio_%s.md' % a.slug)
    if out.exists() and not a.force:
        ap.error('%s があります。--force を付けてください' % out)

    pw, page = connect()
    try:
        check_channel(page)
        answer = ask(page, question)
    finally:
        pw.stop()

    now = datetime.now(timezone(timedelta(hours=9))).strftime('%Y-%m-%d %H:%M JST')
    header = ('# Ask Studio 返答: %s\n\n'
              '- 取得日: %s\n'
              '- チャンネル: 寄り道ラボ (%s)\n'
              '- 質問: %s\n'
              '- 画面: %s\n\n') % (a.slug, now, CHANNEL_ID, question, STUDIO_URL)
    out.parent.mkdir(parents=True, exist_ok=True)
    out.write_text(header + answer + '\n', encoding='utf8')
    print('saved %s (%d chars)' % (out, len(answer)))
    return 0


if __name__ == '__main__':
    sys.exit(main())
