"""FreeVideo の ComfyUI API で Z-Image-Turbo(Int8) のテキスト→画像を実行し、PNG を保存する。

usage:
  python scripts/gen_freevideo_images.py <prompts.json> <outdir>
prompts.json: [{"name":"bg_0","text":"...","w":832,"h":1472,"seed":123}, ...]
モデル（初回のみ）:
  models/vae/ae.safetensors
  models/text_encoders/qwen_3_4b_fp8_mixed.safetensors
  models/diffusion_models/z_image_turbo_int8_convrot.safetensors
サーバーは FreeVideo ランチャーから Launch FreeVideo して 127.0.0.1:8188 を待つ。
"""
import json, shutil, sys, time, urllib.request, uuid
from pathlib import Path

BASE = "http://127.0.0.1:8188"
OUTROOT = Path("E:/FreeVideo/runtime/ComfyUI/output")


def get(path):
    return json.load(urllib.request.urlopen(BASE + path, timeout=15))


def post(path, body):
    req = urllib.request.Request(
        BASE + path, data=json.dumps(body).encode(),
        headers={"Content-Type": "application/json"})
    return json.loads(urllib.request.urlopen(req, timeout=30).read())


def graph(text, w, h, seed):
    return {
        "1": {"class_type": "UNETLoader", "inputs": {
            "unet_name": "z_image_turbo_int8_convrot.safetensors", "weight_dtype": "default"}},
        "2": {"class_type": "ModelSamplingAuraFlow", "inputs": {"model": ["1", 0], "shift": 3}},
        "3": {"class_type": "CLIPLoader", "inputs": {
            "clip_name": "qwen_3_4b_fp8_mixed.safetensors", "type": "lumina2", "device": "default"}},
        "4": {"class_type": "CLIPTextEncode", "inputs": {"clip": ["3", 0], "text": text}},
        "5": {"class_type": "ConditioningZeroOut", "inputs": {"conditioning": ["4", 0]}},
        "6": {"class_type": "EmptySD3LatentImage", "inputs": {
            "width": w, "height": h, "batch_size": 1}},
        "7": {"class_type": "KSampler", "inputs": {
            "model": ["2", 0], "seed": int(seed), "steps": 8, "cfg": 1.0,
            "sampler_name": "res_multistep", "scheduler": "simple", "denoise": 1.0,
            "positive": ["4", 0], "negative": ["5", 0], "latent_image": ["6", 0]}},
        "8": {"class_type": "VAELoader", "inputs": {"vae_name": "ae.safetensors"}},
        "9": {"class_type": "VAEDecode", "inputs": {"samples": ["7", 0], "vae": ["8", 0]}},
        "10": {"class_type": "SaveImage", "inputs": {
            "images": ["9", 0], "filename_prefix": "fv_zimage"}},
    }


def image_of(entry):
    for n in entry.get("outputs", {}).values():
        for i in n.get("images", []):
            p = OUTROOT / i.get("subfolder", "") / i["filename"]
            if p.exists():
                return p
    return None


def wait(pid, limit=3600):
    t0 = time.time()
    while time.time() - t0 < limit:
        try:
            h = get("/history/" + pid)
        except Exception:
            h = {}
        if pid in h:
            return h[pid].get("status", {}).get("status_str")
        time.sleep(10)
    return "timeout"


def main():
    items = json.loads(Path(sys.argv[1]).read_text(encoding="utf8"))
    out = Path(sys.argv[2]); out.mkdir(parents=True, exist_ok=True)
    get("/queue")
    for it in items:
        pid = post("/prompt", {"prompt": graph(
            it["text"], it.get("w", 832), it.get("h", 1472), it.get("seed", 123456)),
            "client_id": str(uuid.uuid4())})["prompt_id"]
        st = wait(pid)
        print(it["name"], st, flush=True)
        if st != "success":
            continue
        src = image_of(get("/history/" + pid)[pid])
        if not src:
            print("  no image", flush=True); continue
        shutil.copy(src, out / (it["name"] + ".png"))
        print("  saved", out / (it["name"] + ".png"), flush=True)


if __name__ == "__main__":
    main()
