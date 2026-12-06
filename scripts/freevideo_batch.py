"""FreeVideoの背景クリップを、1本ずつ順番に生成する。メモリ不足などで失敗したら、自動で入れ直す(最大3回)。
  python scripts/freevideo_batch.py <prompts.json> <出力フォルダ> [clip2 clip5 ...]   # 名前を指定すると、その分だけ作る
prompts.json: [{"name":"clip1","sec":7,"text":"..."}, ...]。出力: <出力フォルダ>/<name>.mp4
全部できたら 'ALL OK'、できなかったものがあれば 'FAILED: ...' を最後に表示する。サーバー(8188番)が止まっていたら 'SERVER DOWN' で終わる。
完了ポーリング・成功判定・mp4 の回収は ytkit.freevideo に集約している。"""
import json
import shutil
import sys
import time
import uuid
from pathlib import Path

from ytkit import freevideo as F   # 共通部品（E:\yt-shorts-kit）

BASE = 'http://127.0.0.1:8188'
OUTROOT = Path('E:/FreeVideo/runtime/ComfyUI/output')


def alive():
    try:
        F.get('/queue', BASE, timeout=10)
        return True
    except Exception:
        return False


def add(text, sec=5.0):
    # 旧 freevideo_api.graph と同じプロファイル（two_pass 8+3・2倍）を保つ。
    graph = F.graph(text, 544, 960, sec, refine_steps=3)
    body = {'prompt': graph, 'client_id': str(uuid.uuid4())}
    return F.post('/prompt', body, BASE)['prompt_id']


def main():
    p = json.loads(Path(sys.argv[1]).read_text(encoding='utf8')); out = Path(sys.argv[2]); out.mkdir(parents=True, exist_ok=True)
    only = set(sys.argv[3:])
    failed = []
    for it in p:
        n = it['name']
        if only and n not in only:
            continue
        ok = False
        for attempt in range(1, 4):
            if not alive():
                print('SERVER DOWN'); sys.exit(2)
            pid = add(it['text'], it.get('sec', 5.0))
            try:
                src = F.wait_for_clip(pid, base=BASE, output_root=OUTROOT, limit=1800)
            except F.ClipFailed as exc:
                print(n, 'attempt', attempt, exc.status, flush=True)
                if exc.status == 'server_down':
                    print('SERVER DOWN'); sys.exit(2)
                time.sleep(20)   # メモリが戻るのを少し待つ
                continue
            shutil.copy2(src, out / f'{n}.mp4')
            print(n, 'attempt', attempt, 'success', flush=True)
            ok = True
            break
        if not ok:
            failed.append(n)
    print('ALL OK' if not failed else 'FAILED: ' + ' '.join(failed))


if __name__ == '__main__':
    main()
