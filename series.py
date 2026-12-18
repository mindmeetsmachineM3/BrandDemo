"""'30 Days 30 Reels' renderer: ivory + purple look, DAY title card, concept / compare / steps / myth / chat / funnel / stat scenes, TODAY'S TASK, tomorrow teaser, plus a cover image for every day."""
import math, os, random, subprocess, sys
from pathlib import Path
import numpy as np
from PIL import Image, ImageDraw, ImageFilter

import curriculum, reel, topics, voice, viz, presenter
from reel import W, H, FPS, F, panel, text, wrap, ease, back, load_chars, SKIP, encode, sfx
from ff import FFMPEG

BG, BG2 = (6, 8, 34), (30, 14, 72)
P, P2, PL, PD = viz.P, viz.P2, viz.PL, viz.PD
INK, SOFT, WHITE, AMB, RED, GRN = viz.INK, viz.SOFT, viz.WHITE, viz.AMB, viz.RED, viz.GRN
DK, CARD, ACCT = viz.DK, viz.CARD, viz.ACCT
TEAL_, PINK_ = viz.TEAL, viz.PINK
HANDLE = topics.HANDLE
MOODS = {"question": ["stressed", "confused", "thinking", "frustrated", "anxious", "hesitant"], "daycard": ["excited", "happy", "inspired"],
         "concept": ["curious", "focused", "inspired", "thinking"], "compare": ["thinking", "curious", "focused"], "steps": ["determined", "focused", "inspired"],
         "myth": ["skeptical", "suspicious", "confused"], "truth": ["proud", "inspired", "relieved", "happy"], "chat": ["happy", "amused", "curious"],
         "funnel": ["focused", "thinking", "curious"], "stat": ["surprised", "focused", "curious"], "task": ["determined", "happy", "proud"], "teaser": ["excited", "happy", "proud"]}


def post_time_words():
    hh, mm = (os.getenv("LEADS_TIME") or "19:00").split(":")
    h = int(hh)
    h12 = h % 12 or 12
    part = "subah" if h < 12 else ("dopahar" if h < 16 else "shaam" if h < 20 else "raat")
    return f"{part} {h12}:{mm}" if mm != "00" else f"{part} {h12} baje", f"{h12}:{mm} {'AM' if h < 12 else 'PM'}"


def build(day_no):
    d = next(x for x in curriculum.DAYS if x["day"] == day_no)
    n = day_no
    when, _ = post_time_words()
    nxt = next((x for x in curriculum.DAYS if x["day"] == n + 1), None)
    import re
    first = re.split(r"(?<=[?.!])\s", d["hook"])[0]
    pl = viz.PLAN[day_no]
    sc = [{"type": "question", "say": d["hook"], "data": {"text": first}, "var": pl[0]}]
    sc.append({"type": "daycard", "say": ("Yeh hai series ka introduction. Tees din, tees reels, ek skill, lead generation." if n == 0 else
                                           f"Aaj hai Day {n}. Is series mein hum roz ek chhota step seekh rahe hain. Aaj ka topic hai: {d['title'].rstrip('?.!')}."), "data": {"day": n, "title": d["title"]}, "var": pl[1]})
    sc += [dict(x, var=pl[2 + i]) for i, x in enumerate(d["scenes"])]
    sc.append({"type": "task", "say": "Aaj ka task. " + d["task"], "data": {"task": d["task"]}, "var": pl[-2]})
    if nxt:
        sc.append({"type": "teaser", "say": (f"Kal Day {n + 1} mein hum seekhenge: {nxt['title'].rstrip('?.!')}. Follow karo, aur comment mein DAY {n + 1} likho, taaki aap miss na karein." if n else
                                              f"Day 1 kal {when}. Follow karo, aur comment mein START likho, taaki pehla lesson miss na ho."), "data": {"day": n + 1, "title": nxt["title"], "when": when}, "var": pl[-1]})
    else:
        sc.append({"type": "teaser", "say": "Yeh series yahin khatam hoti hai. Follow karo, naye topics aate rahenge. Business enquiry ke liye DM karo.", "data": {"day": None, "title": "Naye topics jald", "when": ""}, "var": pl[-1]})
    return d, sc


def caption(day_no):
    d = next(x for x in curriculum.DAYS if x["day"] == day_no)
    nxt = next((x for x in curriculum.DAYS if x["day"] == day_no + 1), None)
    when, clock = post_time_words()
    points = []
    for s in d["scenes"]:
        dt = s["data"]
        if s["type"] == "steps":
            points += dt["items"][:3]
        elif s["type"] == "concept":
            points.append(f"{dt['word'].title()}: {dt['sub']}")
        elif s["type"] == "myth":
            points.append(f"Myth: {dt['myth']} | Sach: {dt['truth']}")
        elif s["type"] == "compare":
            points.append(f"{dt['left'].title()} vs {dt['right'].title()}")
        elif s["type"] == "funnel":
            points.append(" → ".join(dt["steps"]))
        elif s["type"] == "chat":
            points.append("Real DM example")
        elif s["type"] == "stat":
            points.append("Simple example math")
    head = (f"{curriculum.SERIES} | {curriculum.TOPIC}!" if day_no == 0 else f"Day {day_no} of 30 Days. {curriculum.SERIES} | {curriculum.TOPIC}!")
    body = f"{head}\n\n{d['hook'].upper()}\n\n" + ("In this reel we will understand:\n" if day_no else "In this series we will learn:\n") + "\n".join(f"→ {p}" for p in points[:6])
    body += ("\n\nRemember, every reel has ONE concept, ONE practical example and ONE actionable task. No fake promises. No overnight success stories. Just practical learning.\n\n" if day_no == 0 else
             "\n\nRemember, lead generation is a skill. It grows with practice, not with shortcuts.\n\n")
    body += f"TODAY'S TASK: {d['task']}\n\n"
    if nxt:
        body += f"DAY {day_no + 1} – Tomorrow at {clock}. Follow @{HANDLE} and continue this 30-day learning journey. Comment {'START' if day_no == 0 else 'DAY ' + str(day_no + 1)} if you are learning with me! Save this reel and share it with a friend who needs it.\n\n"
    else:
        body += f"This 30-day series ends here. Follow @{HANDLE} for new topics. For business enquiries, DM us.\n\n"
    body += "SEO Keywords: " + curriculum.KEYWORDS + ".\n\n" + " ".join(curriculum.HANDLE_TAGS)
    return body[:2150]


def first_comment(day_no):
    nxt = day_no + 1
    return (f"Day {day_no} done! ✅ Aaj ka task karke comment mein DONE likho. Kal Day {nxt} mein milte hain. 📩 Business enquiry ke liye DM karo." if day_no < 30 else
            "30 days complete! 🎉 Aapko kaunsa din sabse useful laga? Comment karo. 📩 Business enquiry ke liye DM karo.")


class Light:
    def __init__(self, seed):
        self.rg = random.Random(seed)
        yy = np.linspace(0, 1, H)[:, None, None]
        self.base = Image.fromarray(np.repeat(np.array(BG) * (1 - yy) + np.array(BG2) * yy, W, axis=1).astype(np.uint8)).convert("RGBA")

        def blob(c, s):
            b = Image.new("RGBA", (s, s), (0, 0, 0, 0))
            ImageDraw.Draw(b).ellipse((s * .27, s * .27, s * .73, s * .73), fill=c + (95,))
            return b.filter(ImageFilter.GaussianBlur(s * .09))
        self.b1, self.b2 = blob((110, 60, 220), 900), blob((40, 110, 230), 760)
        self.pts = np.random.RandomState(seed % 10 ** 6).rand(24, 4)

    def frame(self, t):
        img = self.base.copy()
        img.alpha_composite(self.b1, (int(-300 + 150 * math.sin(t * .3)), int(250 + 180 * math.cos(t * .26))))
        img.alpha_composite(self.b2, (int(560 + 120 * math.cos(t * .33)), int(1050 + 150 * math.sin(t * .24))))
        d = ImageDraw.Draw(img)
        for x in range(60, W, 90):
            for y in range(60, H, 90):
                d.ellipse((x - 2, y - 2, x + 2, y + 2), fill=P2 + (26,))
        for x, y, s, z in self.pts:
            yy = (y - t * (.015 + s * .03)) % 1
            r = 3 + z * 5
            d.ellipse((x * W - r, yy * H - r, x * W + r, yy * H + r), fill=(200, 190, 255, int(60 + 60 * math.sin(t + x * 7))))
        return img


class Series:
    def __init__(self, day_no, seed):
        self.day = day_no
        self.rg = random.Random(seed)
        self.bg = Light(abs(hash(seed)) % 10 ** 6)
        self.chars = presenter.load()
        self._cc, self.moodmap, self.mood = {}, {}, "happy"
        lg = Path(__file__).parent / "assets" / "logo.png"
        self.logo = Image.open(lg).convert("RGBA").resize((88, 88), Image.LANCZOS) if lg.exists() else None

    # ---------- shared pieces
    def pick(self, mood):
        if not self.chars:
            return None
        return self.chars.get(mood) or self.chars[self.rg.choice(list(self.chars))]

    def char(self, img, t, cx, base, h, mood, pop=1.0):
        """presenter photo in a glowing circle (diameter ~ 0.92 h), emotion by mood"""
        im = self.pick(mood)
        if im is None:
            return
        dia = int(h * .92 * (.88 + .12 * min(pop, 1)))
        cy = int(base - h * .5 + 7 * math.sin(t * 2))
        key = (id(im), dia)
        if key not in self._cc:
            c = im.resize((dia, dia), Image.LANCZOS).convert("RGBA")
            m = Image.new("L", (dia * 3, dia * 3), 0)
            ImageDraw.Draw(m).ellipse((0, 0, dia * 3 - 1, dia * 3 - 1), fill=255)
            c.putalpha(m.resize((dia, dia), Image.LANCZOS))
            self._cc[key] = c
        c = self._cc[key]
        viz.glow(img, cx, cy, int(dia * .62), P2, 110)
        d = ImageDraw.Draw(img)
        d.ellipse((cx - dia // 2 - 12, cy - dia // 2 - 12, cx + dia // 2 + 12, cy + dia // 2 + 12), fill=P + (255,))
        d.ellipse((cx - dia // 2 - 5, cy - dia // 2 - 5, cx + dia // 2 + 5, cy + dia // 2 + 5), fill=AMB + (255,))
        img.alpha_composite(c, (cx - dia // 2, cy - dia // 2))

    def chrome(self, img, t, total):
        d = ImageDraw.Draw(img)
        d.ellipse((40, 52, 148, 160), fill=P + (255,), outline=WHITE + (255,), width=3)
        if self.logo:
            img.alpha_composite(self.logo, (50, 62))
        else:
            text(img, (94, 106), "LS", F(46), WHITE, "mm", shadow=False)
        text(img, (166, 84), "@" + HANDLE, F(34), INK, "lm", shadow=False)
        tag = "30 DAYS • 30 REELS"
        tw = d.textlength(tag, font=F(24)) + 40
        panel(img, 166, 114, tw, 44, 22, fill=PL + (255,))
        text(img, (186, 136), tag, F(24), ACCT, "lm", shadow=False)
        lab = "INTRO" if self.day == 0 else f"DAY {self.day:02d}"
        lw = d.textlength(lab, font=F(40)) + 56
        panel(img, W - 40 - lw, 70, lw, 76, 38, fill=P + (255,))
        text(img, (W - 40 - lw / 2, 108), lab, F(40), WHITE, "mm", shadow=False)
        d.rectangle((0, 0, W, 8), fill=(40, 34, 100, 255))
        d.rectangle((0, 0, int(W * t / total), 8), fill=P + (255,))
        text(img, (W // 2, 1842), curriculum.TOPIC.upper(), F(26, False), SOFT, "mm", shadow=False)

    def caption(self, img, line, u, dur):
        f = F(58)
        d = ImageDraw.Draw(img)
        words = line.split()
        lines, cur = [], []
        for w in words:
            if d.textlength(" ".join(cur + [w]), font=f) + 14 * len(cur) <= 900 or not cur:
                cur.append(w)
            else:
                lines.append(cur); cur = [w]
        lines.append(cur)
        lines = lines[-4:]
        wts = [len(w) + 2 for w in words]
        el = min(max((u * dur - .1) / max(dur - .5, .5), 0), 1) * sum(wts)
        idx, acc = 0, 0
        for i, w in enumerate(wts):
            if el >= acc:
                idx = i
            acc += w
        lh = 84
        y0 = 1745 - lh * len(lines)
        panel(img, 50, y0 - 22, W - 100, lh * len(lines) + 38, 36, fill=(10, 8, 40, 215), outline=(80, 70, 170, 255), ow=3)
        n = 0
        for ln in lines:
            tw = d.textlength(" ".join(ln), font=f) + 14 * (len(ln) - 1)
            x = (W - tw) / 2
            for w in ln:
                ww = d.textlength(w, font=f)
                if n == idx:
                    panel(img, x - 9, y0 + 2, ww + 18, 72, 20, fill=AMB + (255,))
                    d.text((x, y0 + 7), w, font=f, fill=DK + (255,))
                else:
                    d.text((x, y0 + 7), w, font=f, fill=WHITE + (255,) if n < idx else (140, 140, 200, 255))
                x += ww + d.textlength(" ", font=f) + 14
                n += 1
            y0 += lh

    def card(self, img, x, y, w, h, r=40, fill=CARD, outline=(78, 68, 170), ow=4, shade=True):
        if shade:
            s = Image.new("RGBA", img.size, (0, 0, 0, 0))
            ImageDraw.Draw(s).rounded_rectangle((x + 4, y + 14, x + w + 4, y + h + 14), r, fill=P + (55,))
            img.alpha_composite(s.filter(ImageFilter.GaussianBlur(18)))
        panel(img, x, y, w, h, r, fill=fill + (255,), outline=outline + (255,), ow=ow)

    # ---------- scenes
    def s_question(self, img, u, t, d):
        lines = wrap(d["text"], F(76), 940)[:4]
        for i, ln in enumerate(lines):
            p = back((u * 9 - i * 1.1) / 1.4)
            if p <= 0:
                continue
            f = F(int(76 * (.5 + .5 * min(p, 1.05))))
            text(img, (W // 2, 300 + i * 104), ln, f, INK, "mm", shadow=False, alpha=int(255 * min(1, p * 1.6)))
        r = 60 + 8 * math.sin(t * 5)
        ImageDraw.Draw(img).ellipse((W // 2 - r, 780 - r, W // 2 + r, 780 + r), fill=P + (255,))
        text(img, (W // 2, 782), "?", F(84), WHITE, "mm", shadow=False)
        self.char(img, t, W // 2, 1440, 560, self.mood, ease(u * 5))

    def s_daycard(self, img, u, t, d):
        n = d["day"]
        for k in range(3):
            r = 250 + ((t * 90 + k * 110) % 330)
            ImageDraw.Draw(img).ellipse((W // 2 - r, 560 - r, W // 2 + r, 560 + r), outline=P2 + (int(150 * (1 - (r - 250) / 330)),), width=5)
        p = back(u * 4)
        lab = "SERIES" if n == 0 else "DAY"
        text(img, (W // 2, 300), lab, F(56), P, "mm", shadow=False)
        big = "30" if n == 0 else f"{n:02d}"
        f = F(int(330 * min(max(p, .3), 1.04)))
        text(img, (W // 2 + 6, 520), big, f, PL, "mm", shadow=False)
        text(img, (W // 2, 514), big, f, P, "mm", shadow=False)
        text(img, (W // 2, 720), "of 30" if n else "DAYS • 30 REELS", F(48, False), INK, "mm", shadow=False)
        ls = wrap(d["title"], F(66), 940)[:2]
        for i, ln in enumerate(ls):
            text(img, (W // 2, 840 + i * 84), ln, F(66), INK, "mm", shadow=False, alpha=int(255 * ease(u * 4)))
        self.char(img, t, W // 2, 1400, 330, self.mood, ease(u * 5))

    def s_concept(self, img, u, t, d):
        w = d["word"]
        f = F(150)
        while ImageDraw.Draw(img).textlength(w, font=f) > 940:
            f = F(f.size - 10)
        tw = ImageDraw.Draw(img).textlength(w, font=f)
        wp = ease(u * 4)
        panel(img, W // 2 - tw / 2 - 20, 400, (tw + 40) * wp, f.size + 40, 30, fill=P + (255,))
        text(img, (W // 2, 400 + f.size // 2 + 24), w, f, WHITE, "mm", shadow=False, alpha=int(255 * min(1, wp * 2)))
        self.card(img, 80, 400 + f.size + 110, 920, 250, 40)
        ls = wrap(d["sub"], F(54, False), 820)[:2]
        for i, ln in enumerate(ls):
            text(img, (W // 2, 400 + f.size + 235 + (i - (len(ls) - 1) / 2) * 68), ln, F(54, False), INK, "mm", shadow=False, alpha=int(255 * ease((u - .2) * 4)))
        for k in range(5):
            a = t * .7 + k * 1.26
            x, y = W // 2 + 430 * math.cos(a), 290 + 60 * math.sin(a * 1.3)
            ImageDraw.Draw(img).ellipse((x - 14, y - 14, x + 14, y + 14), fill=(P2, AMB)[k % 2] + (200,))

    def s_compare(self, img, u, t, d):
        for side, (title, items, good) in enumerate(((d["left"], d["left_items"], False), (d["right"], d["right_items"], True))):
            p = ease(u * 4 - side * .5)
            if p <= 0:
                continue
            x = 60 + side * 490
            y = 260 + int((1 - p) * 120)
            self.card(img, x, y, 470, 700, 40, fill=(P if good else CARD), outline=(PD if good else (78, 68, 170)))
            fg = WHITE if good else INK
            text(img, (x + 235, y + 70), title, F(42), fg, "mm", shadow=False)
            ImageDraw.Draw(img).line((x + 40, y + 120, x + 430, y + 120), fill=(P2 if good else PL) + (255,), width=4)
            for i, it in enumerate(items[:2]):
                if u * 4 - side * .5 - .5 - i * .4 < 0:
                    continue
                yy = y + 180 + i * 250
                cx, cy = x + 235, yy
                if good:
                    ImageDraw.Draw(img).ellipse((cx - 38, cy - 38, cx + 38, cy + 38), fill=WHITE + (255,))
                    ImageDraw.Draw(img).line((cx - 18, cy, cx - 4, cy + 16), fill=P + (255,), width=9)
                    ImageDraw.Draw(img).line((cx - 4, cy + 16, cx + 22, cy - 16), fill=P + (255,), width=9)
                else:
                    ImageDraw.Draw(img).ellipse((cx - 38, cy - 38, cx + 38, cy + 38), fill=RED + (255,))
                    ImageDraw.Draw(img).line((cx - 16, cy - 16, cx + 16, cy + 16), fill=WHITE + (255,), width=9)
                    ImageDraw.Draw(img).line((cx + 16, cy - 16, cx - 16, cy + 16), fill=WHITE + (255,), width=9)
                for k, ln in enumerate(wrap(it, F(36), 410)[:3]):
                    text(img, (x + 235, yy + 70 + k * 46), ln, F(36), fg, "mm", shadow=False)

    def s_steps(self, img, u, t, d):
        panel(img, 60, 240, 960, 100, 50, fill=P + (255,))
        text(img, (W // 2, 290), d["title"], F(42), WHITE, "mm", shadow=False)
        for i, it in enumerate(d["items"][:3]):
            p = ease(u * 3.4 - i * .8)
            if p <= 0:
                continue
            x, y = 60 + int((1 - p) * 700), 380 + i * 215
            self.card(img, x, y, 960, 190, 44)
            ImageDraw.Draw(img).ellipse((x + 36, y + 35, x + 156, y + 155), fill=P + (255,))
            text(img, (x + 96, y + 95), str(i + 1), F(70), WHITE, "mm", shadow=False)
            ls = wrap(it, F(46), 650)[:2]
            for k, l in enumerate(ls):
                text(img, (x + 190, y + 95 + (k - (len(ls) - 1) / 2) * 60), l, F(46), INK, "lm", shadow=False)
            if p > .95:
                dd = ImageDraw.Draw(img)
                dd.line((x + 872, y + 95, x + 896, y + 122), fill=GRN + (255,), width=10)
                dd.line((x + 896, y + 122, x + 934, y + 70), fill=GRN + (255,), width=10)

    def s_myth(self, img, u, t, d):
        self.card(img, 60, 250, 960, 330, 44, fill=(70, 24, 56), outline=RED)
        panel(img, 100, 284, 170, 54, 27, fill=RED + (255,))
        text(img, (185, 311), "MYTH", F(30), WHITE, "mm", shadow=False)
        ls = wrap(d["myth"], F(60), 860)[:3]
        for k, l in enumerate(ls):
            text(img, (W // 2, 425 + k * 74 - (len(ls) - 1) * 20), l, F(60), INK, "mm", shadow=False)
        s = ease((u - .15) * 4)
        if s > 0:
            ImageDraw.Draw(img).line((110, 435, 110 + 860 * s, 415), fill=RED + (255,), width=12)
        p = ease((u - .38) * 3.5)
        if p > 0:
            y = 630 + int((1 - p) * 300)
            self.card(img, 60, y, 960, 330, 44, fill=P, outline=PD)
            panel(img, 100, y + 34, 190, 54, 27, fill=WHITE + (255,))
            text(img, (195, y + 61), "SACH", F(30), P, "mm", shadow=False)
            ls = wrap(d["truth"], F(60), 860)[:3]
            for k, l in enumerate(ls):
                text(img, (W // 2, y + 195 + k * 74 - (len(ls) - 1) * 20), l, F(60), WHITE, "mm", shadow=False)

    def s_chat(self, img, u, t, d):
        self.card(img, 110, 220, 860, 800, 52)
        panel(img, 110, 220, 860, 120, 52, fill=PL + (255,))
        ImageDraw.Draw(img).ellipse((140, 244, 212, 316), fill=P + (255,))
        im = self.pick(self.mood)
        if im is not None:
            av = im.crop((0, 0, im.width, int(im.height * .55))).resize((72, 72), Image.LANCZOS)
            m = Image.new("L", (72, 72), 0); ImageDraw.Draw(m).ellipse((0, 0, 71, 71), fill=255); av.putalpha(m)
            img.alpha_composite(av, (140, 244))
        text(img, (236, 262), "Customer", F(36), INK, "la", shadow=False)
        text(img, (236, 304), "online", F(24, False), GRN, "la", shadow=False)
        y, f = 380, F(38, False)
        for i, (who, m) in enumerate(d["msgs"][:3]):
            p = (u - i * .3) / .12
            if p <= 0:
                continue
            mine = who == "me"
            if p < 1:
                xx = 800 if mine else 150
                panel(img, xx, y, 130, 70, 35, fill=(P if mine else (62, 54, 138)) + (255,))
                for k in range(3):
                    r = 7 + 4 * max(0, math.sin(t * 9 - k))
                    ImageDraw.Draw(img).ellipse((xx + 34 + k * 30 - r, y + 35 - r, xx + 34 + k * 30 + r, y + 35 + r), fill=(WHITE if mine else SOFT) + (255,))
                continue
            ls = wrap(m, f, 560)
            bh = 36 + 56 * len(ls)
            bw = int(max(ImageDraw.Draw(img).textlength(l, font=f) for l in ls) + 56)
            x = 930 - bw if mine else 150
            panel(img, x, y, bw, bh, 34, fill=(P if mine else (62, 54, 138)) + (255,))
            for k, l in enumerate(ls):
                text(img, (x + 28, y + 20 + 56 * k), l, f, WHITE if mine else INK, "la", shadow=False)
            y += bh + 30

    def s_funnel(self, img, u, t, d):
        ws = [900, 740, 600]
        cols = [(98, 74, 192), P2, P]
        for i, s in enumerate(d["steps"][:3]):
            p = ease(u * 3.2 - i * .6)
            if p <= 0:
                continue
            w, y = ws[i] * p, 270 + i * 235
            self.card(img, W // 2 - w / 2, y, w, 170, 40, fill=cols[i], outline=cols[i])
            if p > .6:
                text(img, (W // 2, y + 85), s, F(44), WHITE, "mm", shadow=False)
            if i < 2 and p > .9:
                ImageDraw.Draw(img).polygon([(W // 2 - 24, y + 184), (W // 2 + 24, y + 184), (W // 2, y + 222)], fill=SOFT + (255,))
        if d.get("note") and u > .6:
            tw = ImageDraw.Draw(img).textlength(d["note"], font=F(32, False)) + 60
            panel(img, W // 2 - tw / 2, 960, tw, 70, 35, fill=(255, 241, 214, 255), outline=AMB + (255,), ow=2)
            text(img, (W // 2, 995), d["note"], F(32, False), (150, 90, 0), "mm", shadow=False)

    def s_stat(self, img, u, t, d):
        a, b = ease(u * 3), ease((u - .25) * 2.5)
        self.card(img, 60, 230, 450, 250, 34)
        text(img, (285, 285), d["label"], F(30, False), SOFT, "mm", shadow=False)
        text(img, (285, 375), f"{int(d['value'] * a)}{d['suffix']}", F(76), INK, "mm", shadow=False)
        self.card(img, 570, 230, 450, 250, 34, fill=P, outline=PD)
        text(img, (795, 285), d["result_label"], F(30, False), PL, "mm", shadow=False)
        text(img, (795, 375), f"{int(d['result'] * b)}{d.get('result_suffix', '')}", F(76), WHITE, "mm", shadow=False)
        ImageDraw.Draw(img).polygon([(526, 330), (556, 355), (526, 380)], fill=P + (255,))
        if u > .5:
            panel(img, 190, 560, 700, 130, 40, fill=(255, 241, 214, 255), outline=AMB + (255,), ow=3)
            text(img, (540, 625), "1000 ÷ 10 = 100 per lead", F(46), (150, 90, 0), "mm", shadow=False)

    def s_task(self, img, u, t, d):
        self.card(img, 70, 260, 940, 720, 50, fill=CARD, outline=P)
        panel(img, 70, 260, 940, 120, 50, fill=P + (255,))
        text(img, (W // 2, 320), "AAJ KA TASK", F(54), WHITE, "mm", shadow=False)
        box = 120
        ImageDraw.Draw(img).rounded_rectangle((120, 440, 120 + box, 440 + box), 26, outline=P + (255,), width=8, fill=PL + (255,))
        if u > .35:
            q = ease((u - .35) * 4)
            dd = ImageDraw.Draw(img)
            dd.line((148, 505, 148 + 28 * q, 505 + 30 * q), fill=GRN + (255,), width=16)
            if q > .6:
                dd.line((176, 535, 176 + 52 * (q - .6) / .4, 535 - 62 * (q - .6) / .4), fill=GRN + (255,), width=16)
        ls = wrap(d["task"], F(46), 640)[:6]
        for i, l in enumerate(ls):
            text(img, (280, 440 + i * 62), l, F(46), INK, "la", shadow=False, alpha=int(255 * ease(u * 4)))
        if u > .55:
            tw = ImageDraw.Draw(img).textlength("Karke comment karo: DONE", font=F(38)) + 70
            panel(img, W // 2 - tw / 2, 1010, tw, 84, 42, fill=AMB + (255,))
            text(img, (W // 2, 1052), "Karke comment karo: DONE", F(38), DK, "mm", shadow=False)

    def s_teaser(self, img, u, t, d):
        n = d["day"]
        self.card(img, 90, 250, 900, 620, 54, fill=CARD, outline=P)
        if n:
            text(img, (W // 2, 330), "AGLA LESSON", F(40), P, "mm", shadow=False)
            text(img, (W // 2, 480), f"DAY {n:02d}", F(170), P, "mm", shadow=False)
            for i, ln in enumerate(wrap(d["title"], F(58), 800)[:2]):
                text(img, (W // 2, 640 + i * 72), ln, F(58), INK, "mm", shadow=False)
            panel(img, 230, 770, 620, 70, 35, fill=PL + (255,))
            text(img, (W // 2, 805), "Kal " + d["when"], F(36), ACCT, "mm", shadow=False)
        else:
            text(img, (W // 2, 400), "30/30", F(190), P, "mm", shadow=False)
            text(img, (W // 2, 620), "Series complete!", F(62), INK, "mm", shadow=False)
        s = 1 + .05 * math.sin(t * 6)
        bw, bh = int(560 * s), int(112 * s)
        panel(img, W // 2 - bw // 2, 920, bw, bh, bh // 2, fill=P + (255,))
        text(img, (W // 2, 976), "FOLLOW", F(int(60 * s)), WHITE, "mm", shadow=False)
        text(img, (W // 2, 1090), f"Comment: {'DAY ' + str(n) if n else 'DONE'}", F(42), INK, "mm", shadow=False)
        self.char(img, t, W // 2, 1500, 400, self.mood, ease(u * 5))

    SC = {"question": s_question, "daycard": s_daycard, "concept": s_concept, "compare": s_compare, "steps": s_steps, "myth": s_myth, "chat": s_chat, "funnel": s_funnel,
          "stat": s_stat, "task": s_task, "teaser": s_teaser}

    def frame(self, t, scenes, total):
        img = self.bg.frame(t)
        acc = 0
        for i, (dur, sc) in enumerate(scenes):
            if t < acc + dur or i == len(scenes) - 1:
                u = min((t - acc) / dur, 1)
                kind = sc["type"]
                mood = (sc.get("mood") or "").lower()
                if kind == "myth":
                    mood = "skeptical" if u < .38 else "proud"
                if mood not in self.chars:
                    key = ("truth" if kind == "myth" else kind, i)
                    if key not in self.moodmap:
                        self.moodmap[key] = self.rg.choice([m for m in MOODS[key[0]] if m in self.chars] or list(self.chars or ["x"]))
                    mood = self.moodmap[key]
                self.mood = mood
                (self.SC2.get((kind, sc.get("var"))) or self.SC[kind])(self, img, u, t, sc["data"])
                if kind in ("concept", "compare", "steps", "myth", "chat", "funnel", "stat", "task"):
                    self.char(img, t, W // 2, 1385, 330 if kind != "task" else 300, mood, ease(u * 6))
                if t - acc < .18:
                    img.alpha_composite(Image.new("RGBA", (W, H), (255, 255, 255, int(120 * (1 - (t - acc) / .18)))))
                self.caption(img, sc["say"], u, dur)
                break
            acc += dur
        self.chrome(img, t, total)
        return img.convert("RGB")


viz.install(Series)


def _short(x, n=2):
    return " ".join(x.replace("?", "").split()[:n])


def cover_parts(d):
    cand, note = [], None
    for sc in d["scenes"]:
        dt = sc["data"]
        if sc["type"] == "compare":
            cand += [dt["left"], dt["right"]]
        elif sc["type"] == "concept":
            cand.append(dt["word"]); note = note or dt["word"].title()
        elif sc["type"] == "steps":
            cand += [x for x in dt["items"] if len(x) <= 16] + [dt["title"]]
        elif sc["type"] == "funnel":
            cand += [x for x in dt["steps"] if len(x) <= 16]
        elif sc["type"] == "myth":
            note = note or "Myth ya Sach?"
    seen, out = set(), []
    for x in cand:
        x = x.strip().rstrip("?.!")
        if len(x) > 20:
            x = " ".join(x.split()[:2])
        if x.lower() not in seen:
            seen.add(x.lower()); out.append(x)
    return out[:4], note or _short(d["title"], 3)


def _fade_photo(ph, W_=900, H_=1090):
    """crop the portrait, tint it to the navy/purple look and fade its edges into the background"""
    w, h = ph.size
    y0, y1 = int(h * .05), int(h * .80)
    ph = ph.crop((0, y0, w, y1)).resize((W_, int((y1 - y0) * W_ / w)), Image.LANCZOS)
    ph = ph.crop((0, 0, W_, min(ph.height, H_))).convert("RGBA")
    tint = Image.new("RGBA", ph.size, (60, 30, 140, 70))
    ph = Image.alpha_composite(ph, tint)
    a = np.ones((ph.height, ph.width), dtype=np.float32)
    yy, xx = np.mgrid[0:ph.height, 0:ph.width]
    a *= np.clip(yy / 160.0, 0, 1) * np.clip((ph.height - yy) / 300.0, 0, 1) * np.clip(xx / 130.0, 0, 1) * np.clip((ph.width - xx) / 130.0, 0, 1)
    ph.putalpha(Image.fromarray((a * 255).astype(np.uint8)))
    return ph


def cover(day_no, out, seed="cover"):
    """grid cover in the reference style: header, the client's photo, sticky note, DAY nn/30 chip, bold title, row of icon cards"""
    d = next(x for x in curriculum.DAYS if x["day"] == day_no)
    s = Series(day_no, seed)
    img = s.bg.frame(2.0)
    labels, note = cover_parts(d)
    viz.glow(img, 540, 800, 470, (110, 60, 230), 150)
    viz.glow(img, 200, 1100, 260, (40, 110, 230), 110)
    ph = presenter.cover_photo(day_no)
    if ph is not None:
        fp = _fade_photo(ph)
        img.alpha_composite(fp, (18, 330))
    # header (on top of the photo)
    text(img, (540, 215), "Lead Generation", F(108), WHITE, "mm", shadow=True)
    rib = Image.new("RGBA", (700, 120), (0, 0, 0, 0))
    ImageDraw.Draw(rib).rounded_rectangle((0, 10, 700, 100), 20, fill=AMB + (255,), outline=DK + (255,), width=4)
    ImageDraw.Draw(rib).text((350, 56), "BUSINESS GROWTH", font=F(60), fill=DK + (255,), anchor="mm")
    rib = rib.rotate(2, resample=Image.BICUBIC, expand=True)
    img.alpha_composite(rib, (540 - rib.width // 2, 285))
    # side graphics
    k = day_no % 4
    viz.phone(img, 40, 620, 250, 440, ["feed", "video", "chat", "ad"][k], 0, day_no, icon=viz.pick_icon(d["title"], day_no), tilt=7)
    viz.chip(img, 165, 585, "LEADS", P, WHITE, 30, 24, icon="magnet") if k % 2 else viz.chip(img, 165, 585, "WHATSAPP", GRN, WHITE, 28, 22, icon="chat")
    lay = Image.new("RGBA", (330, 300), (0, 0, 0, 0))
    ld = ImageDraw.Draw(lay)
    ld.rectangle((14, 20, 320, 290), fill=(0, 0, 0, 90)); ld.rectangle((4, 10, 308, 276), fill=(255, 238, 150, 255)); ld.ellipse((140, 0, 176, 36), fill=RED + (255,))
    f = F(54)
    ls = wrap(note.upper(), f, 270)[:3]
    for i, ln in enumerate(ls):
        ld.text((156, 150 + (i - (len(ls) - 1) / 2) * 62), ln, font=f, fill=DK + (255,), anchor="mm")
    lay = lay.rotate(-6, resample=Image.BICUBIC, expand=True)
    img.alpha_composite(lay, (710, 600))
    # day chip + title
    chp = Image.new("RGBA", (560, 130), (0, 0, 0, 0))
    ImageDraw.Draw(chp).rounded_rectangle((0, 8, 560, 118), 40, fill=viz.YEL + (255,), outline=DK + (255,), width=5)
    ImageDraw.Draw(chp).text((280, 62), "INTRO" if day_no == 0 else f"DAY {day_no:02d} / 30", font=F(80), fill=DK + (255,), anchor="mm")
    chp = chp.rotate(2.5, resample=Image.BICUBIC, expand=True)
    img.alpha_composite(chp, (540 - chp.width // 2, 1160))
    ls = wrap(d["title"].upper(), F(84), 960)[:2]
    for i, ln in enumerate(ls):
        text(img, (540, 1340 + i * 100), ln, F(84), viz.YEL if i == len(ls) - 1 and len(ls) > 1 else WHITE, "mm", shadow=True)
    n = max(len(labels), 1)
    cw = int(min(230, (960 - 20 * (n - 1)) / n))
    x0 = 540 - (n * cw + 20 * (n - 1)) / 2
    for i, lb in enumerate(labels):
        x = x0 + i * (cw + 20)
        c = viz.ACC[(day_no + i) % 6]
        s.card(img, x, 1520, cw, 200, 34, fill=CARD, outline=c)
        img.alpha_composite(viz.ic(viz.pick_icon(lb, i + day_no), 80, c, CARD), (int(x + cw / 2 - 40), 1534))
        wl = wrap(lb, F(28), cw - 16)[:2]
        for k2, l in enumerate(wl):
            text(img, (x + cw / 2, 1645 + k2 * 34 - (len(wl) - 1) * 14), l, F(28), WHITE, "mm", shadow=False)
    panel(img, 290, 1755, 500, 66, 33, fill=(60, 48, 140, 255))
    text(img, (540, 1788), "@" + HANDLE, F(34), WHITE, "mm", shadow=False)
    img.convert("RGB").save(out, quality=92)
    return out


def render(day_no, out, seed, fake=False, tmp="tmp"):
    tmp = Path(tmp); tmp.mkdir(parents=True, exist_ok=True)
    d, sc = build(day_no)
    durs, vwav, vname = voice.build([s["say"] for s in sc], tmp, fake=fake)
    scenes = list(zip(durs, sc))
    total = sum(durs)
    r = Series(day_no, seed)
    fx = sfx(scenes, total, tmp / "sfx.wav")
    mix = tmp / "mix.m4a"
    subprocess.run([FFMPEG, "-v", "error", "-y", "-i", str(vwav), "-i", str(fx), "-filter_complex",
                    "[0:a][1:a]amix=inputs=2:duration=first:normalize=0:weights=1 0.5,loudnorm=I=-15:TP=-1.5,aformat=sample_rates=44100:channel_layouts=stereo",
                    "-c:a", "aac", "-b:a", "160k", str(mix)], check=True)
    encode(lambda t: r.frame(t, scenes, total), total, mix, out)
    return {"total": total, "voice": vname}


if __name__ == "__main__":
    n = int(sys.argv[1]) if len(sys.argv) > 1 else 1
    cover(n, f"cover_day{n}.jpg")
    print(render(n, f"day{n}.mp4", f"s{n}", fake="--fake" in sys.argv))
