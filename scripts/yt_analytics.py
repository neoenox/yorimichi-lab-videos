"""YouTube Analytics API（視聴維持率・平均視聴率）を読む。

usage:
    python scripts/yt_analytics.py auth                    # ブラウザで認可（kaenozu@gmail.com）
    python scripts/yt_analytics.py whoami                  # 認可済みか確認
    python scripts/yt_analytics.py retention <video_id> --days 2
    python scripts/yt_analytics.py backfill [--apply]     # 台帳の api_avg_view_48h を未記入ぶんだけ埋める

前提:
    secrets/client_secret.json（OAuth クライアント）と secrets/token_analytics.json。
    スコープは yt-analytics.readonly のみ。

注意:
    - OAuth クライアントが「テスト」状態だと refresh token が7日で失効する（invalid_grant）。
      恒久化するには Google Cloud の OAuth 同意画面を「本番環境」に公開する。
    - **「視聴を継続（Stayed to watch）」は Analytics API に無い**（Studio の画面だけ）。
      ここで取れるのは平均視聴率 averageViewPercentage（Studio の「平均視聴率」に相当）。
      そのため台帳の retention_48h と avg_view_48h は人が Studio で入れる。このスクリプトは api_avg_view_48h（公開日〜翌日の API 値。日付粒度の都合で厳密な48時間にはならない）を埋める。
    - データは1〜2日遅れる。公開から48時間を過ぎていない動画は値が返らない。
"""
import sys
from pathlib import Path

R = Path(__file__).resolve().parents[1]
SEC = R / 'secrets'
CLIENT = SEC / 'client_secret.json'
TOKEN = SEC / 'token_analytics.json'
SCOPES = ['https://www.googleapis.com/auth/yt-analytics.readonly']
MIN_VIEWS = 100  # backfill が値を書く最低再生数（ノイズ除外）


def creds():
    from google.auth.transport.requests import Request
    from google.oauth2.credentials import Credentials
    c = Credentials.from_authorized_user_file(str(TOKEN), SCOPES) if TOKEN.exists() else None
    if c and c.expired and c.refresh_token:
        try:
            c.refresh(Request())
        except Exception as e:  # invalid_grant: OAuth クライアントが「テスト」状態だと7日で切れる
            sys.exit(f'Analytics の認証が失効しています（{type(e).__name__}）。\n'
                     '再認証: python scripts/yt_analytics.py auth  （kaenozu@gmail.com で承認）')
        TOKEN.write_text(c.to_json(), encoding='utf8')
    if not c or not c.valid:
        sys.exit('未認証です。先に: python scripts/yt_analytics.py auth')
    return c


def svc():
    from googleapiclient.discovery import build
    return build('youtubeAnalytics', 'v2', credentials=creds())


def q(metrics, start_date, end_date, dimensions='video', filters=None, max_results=200, sort=None):
    """Analytics クエリの薄いラッパ。戻りは rows（list of list）。"""
    kw = {'ids': 'channel==MINE', 'metrics': metrics, 'startDate': start_date,
          'endDate': end_date, 'maxResults': max_results}
    if dimensions:
        kw['dimensions'] = dimensions
    if filters:
        kw['filters'] = filters
    if sort:
        kw['sort'] = sort
    r = svc().reports().query(**kw).execute()
    return r.get('columnHeaders', []), r.get('rows', [])


def cmd_auth():
    from google_auth_oauthlib.flow import InstalledAppFlow
    if not CLIENT.exists():
        sys.exit(f'{CLIENT} がありません（Google Cloud の OAuth クライアントJSONを置く）')
    flow = InstalledAppFlow.from_client_secrets_file(str(CLIENT), SCOPES)
    c = flow.run_local_server(port=0, prompt='consent',
                              authorization_prompt_message='ブラウザで kaenozu@gmail.com を選んで承認してください')
    TOKEN.write_text(c.to_json(), encoding='utf8')
    print('saved', TOKEN)
    cmd_whoami()


def cmd_whoami():
    start, end = _recent_days(28)
    headers, rows = q('views', start, end, dimensions=None)
    print('認可OK: 直近28日の視聴回数 =', rows[0][0] if rows else 0)


def _recent_days(n):
    import datetime
    today = datetime.date.today()
    return (today - datetime.timedelta(days=n)).isoformat(), (today - datetime.timedelta(days=2)).isoformat()


def _published_jst(pub_at):
    """'2026-12-12T03:00:00Z' → ('2026-12-12', '2026-12-13') 日本時間の公開日と翌日。"""
    import datetime
    dt = datetime.datetime.strptime(pub_at, '%Y-%m-%dT%H:%M:%SZ') + datetime.timedelta(hours=9)
    d0 = dt.date()
    return d0.isoformat(), (d0 + datetime.timedelta(days=1)).isoformat()


def cmd_retention(video_id, days=2):
    """動画1本の平均視聴率・視聴回数（公開日からの days 日ぶん）。"""
    start, end = _recent_days(400)
    _, rows = q('views,averageViewPercentage,averageViewDuration',
                start, end, filters=f'video=={video_id}', dimensions=None)
    print(video_id, rows[0] if rows else 'データなし（公開から48時間未満か、指標の対象外）')


def cmd_backfill(apply=False, limit=30):
    """台帳の private/public のうち、公開から48時間を過ぎていて avg_view_48h が空の動画を埋める。

    書き込むのは avg_view_48h（平均視聴率）だけ。retention_48h（視聴を継続）は API に無いので触らない。
    """
    import csv
    import datetime
    path = R / 'data' / 'short_ledger.csv'
    with path.open(encoding='utf-8-sig', newline='') as f:
        rows = list(csv.DictReader(f))
        fields = list(rows[0].keys())
    now = datetime.datetime.now(datetime.UTC).replace(tzinfo=None)
    targets = []
    for r in rows:
        if r.get('api_avg_view_48h') or not r.get('video_id'):
            continue
        if r.get('privacy') != 'public':  # 予約待ち・非公開は 0% が返るので触らない
            continue
        try:
            dt = datetime.datetime.strptime(r['published_jst'], '%Y-%m-%d %H:%M')
        except ValueError:
            continue
        if now - dt < datetime.timedelta(hours=50):
            continue
        targets.append(r)
    targets = targets[:limit]
    print('対象', len(targets), '本（api_avg_view_48h が空・公開から50時間以上）')
    filled = 0
    for r in targets:
        start = r['published_jst'][:10]
        end = (datetime.date.fromisoformat(start) + datetime.timedelta(days=1)).isoformat()
        try:
            _, rws = q('views,averageViewPercentage', start, end,
                       filters=f'video=={r["video_id"]}', dimensions=None)
        except Exception as e:
            print('  失敗', r['video_id'], type(e).__name__, str(e)[:80])
            continue
        if not rws or rws[0][1] is None:
            print('  値なし', r['video_id'])
            continue
        if (rws[0][0] or 0) < MIN_VIEWS:  # 再生が極端に少ないと平均視聴率が暴れる
            print(f'  少なすぎ（views={rws[0][0]}）', r['video_id'])
            continue
        pct = rws[0][1]
        print(f'  {r["video_id"]} {pct:.2f}% (views={rws[0][0]})')
        r['api_avg_view_48h'] = f'{pct:.2f}'
        r['measured_at'] = datetime.datetime.now().strftime('%Y-%m-%d %H:%M')
        filled += 1
    if apply and filled:
        if 'api_avg_view_48h' not in fields:
            fields.insert(fields.index('avg_view_48h') + 1 if 'avg_view_48h' in fields else len(fields) - 1,
                          'api_avg_view_48h')
        with path.open('w', encoding='utf-8-sig', newline='') as f:
            w = csv.DictWriter(f, fieldnames=fields)
            w.writeheader()
            w.writerows(rows)
        print('書き込み', filled, '件')
    elif filled:
        print('dry-run:', filled, '件を書き込める（--apply で保存）')


def main():
    a = sys.argv[1:]
    if not a or a[0] in ('-h', '--help'):
        sys.exit(__doc__)
    cmd = a[0]
    if cmd == 'auth':
        cmd_auth()
    elif cmd == 'whoami':
        cmd_whoami()
    elif cmd == 'retention':
        cmd_retention(a[1], int(a[a.index('--days') + 1]) if '--days' in a else 2)
    elif cmd == 'backfill':
        cmd_backfill(apply='--apply' in a,
                     limit=int(a[a.index('--limit') + 1]) if '--limit' in a else 30)
    else:
        sys.exit(__doc__)


if __name__ == '__main__':
    main()
