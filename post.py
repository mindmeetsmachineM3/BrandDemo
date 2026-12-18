"""leads.solution.in  -  '30 Days 30 Reels' series: ONE Reel a day at a fixed time (LEADS_TIME, default 19:00 IST), Day 0 (intro) first, then Day 1..30.
Every Reel gets its own cover image, caption, hashtags and first comment.
python post.py                post today's Reel when it is due (catch-up if the schedule was late)
python post.py --now          post the next day's Reel right now
python post.py --day 7        build / post a specific day (add --dry-run to only build)
python post.py --dry-run      build only (output/): MP4 + cover JPG + caption TXT
python post.py --diagnose     check Instagram
python post.py --fake         silent preview (no TTS)
python post.py --restart      start the series again from Day 0"""
import json, os, sys, traceback
from datetime import datetime, timedelta, timezone
from pathlib import Path

import series, slots

ROOT = Path(__file__).parent
STATE, OUT = ROOT / "state.json", ROOT / "output"
IST = timezone(timedelta(hours=5, minutes=30))
LAST_DAY = 30


def load():
    try:
        return json.loads(STATE.read_text(encoding="utf-8"))
    except Exception:
        return {}


def save(st):
    STATE.write_text(json.dumps(st, ensure_ascii=False, indent=1), encoding="utf-8")


def make_and_post(day, dry, fake):
    OUT.mkdir(exist_ok=True)
    stem = f"day{day:02d}"
    mp4, cov = OUT / f"{stem}.mp4", OUT / f"{stem}_cover.jpg"
    series.cover(day, cov, seed=f"cover{day}")
    info = series.render(day, mp4, f"series{day}", fake=fake, tmp=ROOT / "tmp")
    cap, fc = series.caption(day), series.first_comment(day)
    (OUT / f"{stem}_caption.txt").write_text(cap + "\n\n--- first comment ---\n" + fc, encoding="utf-8")
    print(f"built {mp4.name} voice={info['voice']} {info['total']:.1f}s")
    if dry:
        return
    import ig
    mid = ig.reel(str(mp4), cap, cover=str(cov))
    ig.comment(mid, fc)
    print("POSTED day", day, mid)


def main():
    a = sys.argv[1:]
    if "--diagnose" in a:
        import ig
        return ig.diagnose()
    dry, fake = "--dry-run" in a, "--fake" in a
    now = datetime.now(IST)
    today, hm = now.strftime("%Y-%m-%d"), now.strftime("%H:%M")
    st = load()
    if "--restart" in a:
        st["next_day"] = 0
        save(st)
        print("series restarted: next is Day 0")
        return
    nxt = int(st.get("next_day", 0))
    forced = None
    if "--day" in a:
        forced = int(a[a.index("--day") + 1])
    if st.get("day") != today:
        st["day"], st["done"] = today, []
    st.setdefault("done", [])
    if forced is None and "--now" not in a:
        if nxt > LAST_DAY:
            print("series complete (Day 30 is posted). Use --restart or add a new series.")
            return
        if 0 in st["done"] or slots.times(today)[0] > hm:
            print("nothing due. plan today:", slots.times(today), "| next day:", nxt)
            return
    day = forced if forced is not None else nxt
    if day > LAST_DAY:
        print("series complete.")
        return
    try:
        make_and_post(day, dry, fake)
        if not dry:
            if forced is None:
                st["next_day"] = day + 1
                st["done"].append(0)
            save(st)
    except Exception as ex:
        traceback.print_exc()
        print("FAILED day", day, str(ex)[:300])
        sys.exit(1)


if __name__ == "__main__":
    main()
