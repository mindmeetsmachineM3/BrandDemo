"""Makes expression pictures from the client's photo with Gemini image editing.  Run via the 'Make expressions' workflow (needs GEMINI_API_KEY).
Output: assets/presenter/<expression>.png  (same framing, clothes and room as main.jpg)."""
import base64, io, json, os, sys, time
import requests
from PIL import Image
import presenter

API = "https://generativelanguage.googleapis.com/v1beta"
MODELS = [m for m in dict.fromkeys([os.getenv("GEMINI_IMAGE_MODEL") or "", "gemini-3.1-flash-image", "gemini-3-pro-image", "gemini-2.5-flash-image"]) if m]
PROMPT = ("Edit this photo of the same real person. Change ONLY the facial expression to: {e}. Keep the identical face, beard, glasses, hair, skin tone, clothes, pose, camera angle, framing, "
          "lighting and background exactly the same. Photorealistic, no text, no watermark, no extra people.")


def edit(photo, expr):
    buf = io.BytesIO(); photo.save(buf, "JPEG", quality=92)
    b64 = base64.b64encode(buf.getvalue()).decode()
    hdr = {"x-goog-api-key": os.environ["GEMINI_API_KEY"], "Content-Type": "application/json"}
    for model in MODELS:
        body = {"contents": [{"parts": [{"text": PROMPT.format(e=presenter.EXPR[expr])}, {"inline_data": {"mime_type": "image/jpeg", "data": b64}}]}],
                "generationConfig": {"responseModalities": ["IMAGE", "TEXT"]}}
        try:
            r = requests.post(f"{API}/models/{model}:generateContent", headers=hdr, json=body, timeout=180)
            if r.status_code != 200:
                print(model, r.status_code, r.text[:200]); continue
            for c in r.json().get("candidates", []):
                for p in c.get("content", {}).get("parts", []):
                    d = p.get("inlineData") or p.get("inline_data")
                    if d:
                        return Image.open(io.BytesIO(base64.b64decode(d["data"]))).convert("RGB")
        except Exception as e:
            print(model, "error", e)
    return None


if __name__ == "__main__":
    photo = presenter.main_photo()
    out = presenter.HERE / "assets" / "presenter"
    todo = sys.argv[1:] or list(presenter.EXPR)
    ok = 0
    for e in todo:
        if (out / f"{e}.png").exists() and "--force" not in sys.argv:
            ok += 1; continue
        im = edit(photo, e)
        if im is None:
            print("FAILED", e); continue
        im = im.resize(photo.size, Image.LANCZOS)
        im.save(out / f"{e}.png"); ok += 1; print("made", e); time.sleep(2)
    print(f"{ok}/{len(todo)} expressions ready")
    sys.exit(0 if ok else 1)
