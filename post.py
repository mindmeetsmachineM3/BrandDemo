"""leads.solution.in: ONE Reel a day (random time 18:30-20:30 IST). Topic by Gemini (honest, no income claims) or the built-in library; caption + hashtags + first comment.
python post.py            post if due (catch-up)      python post.py --now      post one Reel now
python post.py --dry-run  build only (output/)        python post.py --diagnose check Instagram
python post.py --fake     silent preview (no TTS)"""
import json, os, sys, traceback
from datetime import datetime, timedelta, timezone
from pathlib import Path

import reel, slots, topics

ROOT = Path(__file__).parent
STATE, OUT = ROOT / "state.json", ROOT / "output"
IST = timezone(timedelta(hours=5, minutes=30))


def load():
    try:
        return json.loads(STATE.read_text(encoding="utf-8"))
    except Exception:
        return {}


def save(st):
    STATE.write_text(json.dumps(st, ensure_ascii=False, indent=1), encoding="utf-8")


def make_and_post(st, today, tag, dry, fake):
    import random, time
    t = topics.next_topic(st, today, allow_ai=not fake)
    t["id"] = f"{t['id']}-{int(time.time()) % 100000}"                        # unique file names / seeds for several runs a day
    theme = random.choice([x for x in reel.THEMES if x != st.get("last_theme")])
    os.environ["LEADS_THEME"] = theme                                         # a different colour theme every time
    OUT.mkdir(exist_ok=True)
    stem = f"{today.replace('-', '')}_{tag}_{t['id']}"
    mp4 = OUT / f"{stem}.mp4"
    info = reel.render(t, mp4, today + tag + t["id"], fake=fake, tmp=ROOT / "tmp")
    cap, fc = topics.caption(t), topics.first_comment(t)
    (OUT / f"{stem}.txt").write_text(cap + "\n\n--- first comment ---\n" + fc, encoding="utf-8")
    print(f"built {mp4.name} theme={theme} voice={info['voice']} {info['total']:.1f}s")
    if dry:
        return
    import ig
    mid = ig.reel(str(mp4), cap)
    ig.comment(mid, fc)
    st.setdefault("topics", []).append(t["title"])
    st["last_theme"] = theme
    print("POSTED", t["title"], mid)


def main():
    a = sys.argv[1:]
    if "--diagnose" in a:
        import ig
        return ig.diagnose()
    dry, fake = "--dry-run" in a, "--fake" in a
    now = datetime.now(IST)
    today, hm = now.strftime("%Y-%m-%d"), now.strftime("%H:%M")
    st = load()
    if st.get("day") != today:
        st["day"], st["done"] = today, []
    st.setdefault("done", [])
    if "--now" in a:
        todo = [("m0", None)]
    else:
        todo = [(f"s{i}", i) for i, tm in enumerate(slots.times(today)) if i not in st["done"] and tm <= hm][:1]
    if not todo:
        print("nothing due. plan today:", slots.times(today))
        return
    for tag, idx in todo:
        try:
            make_and_post(st, today, tag, dry, fake)
            if idx is not None and not dry:
                st["done"].append(idx)
        except Exception as ex:
            traceback.print_exc()
            print("FAILED", tag, str(ex)[:300])
        if not dry:
            save(st)


if __name__ == "__main__":
    main()
