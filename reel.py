"""Reel renderer for leads.solution.in: 1080x1920 @30, animated scenes (counter+bars, funnel, chat, steps, myth, CTA), word-highlight captions, generated sfx.
Characters: put PNG/JPG files in assets/characters/ (transparent PNG = cut-out). Logo: assets/logo.png (optional)."""
import glob, math, os, random, subprocess, sys, wave
from pathlib import Path
import numpy as np
from PIL import Image, ImageDraw, ImageFont, ImageFilter

import topics, voice
from ff import FFMPEG

W, H, FPS = 1080, 1920, 30
HERE = Path(__file__).parent
WHITE, RED = (255, 255, 255), (255, 96, 96)
# name: (background, main accent, second accent, highlight, background style)
THEMES = {
    "emerald": ((5, 15, 14), (34, 214, 150), (20, 160, 140), (255, 190, 60), "grid"),
    "indigo": ((8, 10, 30), (122, 150, 255), (80, 96, 220), (255, 200, 90), "dots"),
    "sunset": ((24, 10, 10), (255, 128, 64), (210, 80, 56), (255, 215, 100), "diag"),
    "ocean": ((4, 18, 28), (40, 200, 255), (24, 130, 190), (255, 210, 80), "grid"),
    "violet": ((20, 8, 30), (205, 120, 255), (140, 70, 210), (255, 190, 90), "dots"),
    "gold": ((14, 12, 6), (255, 198, 64), (200, 150, 36), (90, 225, 180), "diag"),
}


def mix(a, b, k):
    return tuple(int(a[i] * (1 - k) + b[i] * k) for i in range(3))


def set_theme(name):
    global BG, EM, TEAL, AMB, MUTE, CARD, T1, T2, T3, T4, T5, INK, PANEL, BUB1, BUB2, OFF, STYLE, THEME
    THEME = name
    BG, EM, TEAL, AMB, STYLE = THEMES[name]
    CARD = mix(BG, EM, .08)
    MUTE = mix((150, 160, 165), EM, .18)
    T1, T2, T3, T4, T5 = mix(BG, EM, .45), mix(BG, EM, .65), mix(BG, EM, .33), mix(BG, EM, .27), mix(BG, EM, .2)
    INK = mix(BG, (0, 0, 0), .4)
    PANEL = mix(BG, EM, .06)
    BUB1, BUB2, OFF = mix(BG, (200, 210, 215), .16), mix(BG, EM, .58), mix(BG, EM, .16)


set_theme("emerald")


def F(sz, bold=True):
    return ImageFont.truetype(str(HERE / "fonts" / ("Poppins-Bold.ttf" if bold else "Poppins-Medium.ttf")), sz)


def ease(x):
    x = min(max(x, 0.0), 1.0)
    return x * x * (3 - 2 * x)


def back(x):
    x = min(max(x, 0.0), 1.0)
    c = 1.70158
    return 1 + (c + 1) * (x - 1) ** 3 + c * (x - 1) ** 2


def panel(img, x, y, w, h, r=36, fill=CARD + (235,), outline=None, ow=3):
    x, y, w, h = int(x), int(y), int(w), int(h)
    if w < 4 or h < 4:
        return
    o = Image.new("RGBA", (w, h), (0, 0, 0, 0))
    d = ImageDraw.Draw(o)
    d.rounded_rectangle((0, 0, w - 1, h - 1), r, fill=fill, outline=outline, width=ow if outline else 0)
    img.alpha_composite(o, (x, y))


def text(img, xy, s, font, fill=WHITE, anchor="la", shadow=True, alpha=255):
    d = ImageDraw.Draw(img)
    if shadow:
        d.text((xy[0] + 3, xy[1] + 4), s, font=font, fill=(0, 0, 0, min(alpha, 170)), anchor=anchor)
    d.text(xy, s, font=font, fill=tuple(fill[:3]) + (alpha,), anchor=anchor)


def wrap(s, font, maxw):
    d = ImageDraw.Draw(Image.new("RGB", (4, 4)))
    out, cur = [], ""
    for w in s.split():
        t = (cur + " " + w).strip()
        if d.textlength(t, font=font) <= maxw or not cur:
            cur = t
        else:
            out.append(cur); cur = w
    if cur:
        out.append(cur)
    return out


def glow(img, box, color, blur=40, a=120):
    g = Image.new("RGBA", img.size, (0, 0, 0, 0))
    ImageDraw.Draw(g).rounded_rectangle(box, 40, fill=color + (a,))
    img.alpha_composite(g.filter(ImageFilter.GaussianBlur(blur)))


# ---------- characters
def load_chars():
    """{expression: RGBA cut-out}. The baked-in label under each picture (e.g. THINKING) is removed: only the biggest block of the alpha channel is kept."""
    out = {}
    for f in sorted(sum((glob.glob(str(HERE / "assets" / "characters" / e)) for e in ("*.png", "*.webp")), [])):
        try:
            im = Image.open(f).convert("RGBA")
            al = np.array(im.getchannel("A")) > 40
            rows = al.sum(1) > 0
            runs, st = [], None
            for y, v in enumerate(rows):
                if v and st is None:
                    st = y
                if not v and st is not None:
                    runs.append((st, y)); st = None
            if st is not None:
                runs.append((st, len(rows)))
            y0, y1 = max(runs, key=lambda r: al[r[0]:r[1]].sum())
            im = im.crop((0, y0, im.width, y1))
            bb = im.getchannel("A").point(lambda v: 255 if v > 40 else 0).getbbox()
            if bb:
                im = im.crop(bb)
            name = Path(f).stem.split("_", 1)[-1].lower()
            if name in SKIP:                                   # pictures with a visible generator watermark
                continue
            out[name] = im
        except Exception as ex:
            print("character skipped", f, ex, file=sys.stderr)
    return out


SKIP = {"hopeful"}
MOODS = {"hook": ["stressed", "frustrated", "confused", "thinking", "anxious", "bored", "alarmed", "hesitant"],
         "stat": ["curious", "focused", "surprised", "thinking"], "funnel": ["thinking", "skeptical", "focused", "suspicious"],
         "chat": ["happy", "curious", "amused"], "steps": ["determined", "inspired", "excited", "happy"],
         "myth": ["skeptical", "suspicious", "confused"], "truth": ["proud", "inspired", "relieved", "happy"], "cta": ["excited", "proud", "happy", "relieved"]}


def fit_h(im, h):
    return im.resize((max(1, int(im.width * h / im.height)), h), Image.LANCZOS)


class Bg:
    def __init__(self, seed):
        self.style = STYLE
        rg = np.random.RandomState(seed)
        yy = np.linspace(0, 1, H)[:, None, None]
        self.base = Image.fromarray((np.repeat(np.array(BG) * (1 - yy) + np.array(mix(BG, EM, .06)) * yy, W, axis=1)).astype(np.uint8)).convert("RGBA")
        def blob(c, s):
            b = Image.new("RGBA", (s, s), (0, 0, 0, 0))
            ImageDraw.Draw(b).ellipse((s * .15, s * .15, s * .85, s * .85), fill=c + (70,))
            return b.filter(ImageFilter.GaussianBlur(s * .14))
        self.b1, self.b2 = blob(EM, 900), blob(TEAL, 800)
        self.pts = rg.rand(40, 4)

    def frame(self, t):
        img = self.base.copy()
        img.alpha_composite(self.b1, (int(-250 + 160 * math.sin(t * .35)), int(300 + 200 * math.cos(t * .28))))
        img.alpha_composite(self.b2, (int(500 + 150 * math.cos(t * .31)), int(1000 + 180 * math.sin(t * .25))))
        d = ImageDraw.Draw(img)
        gc = mix(BG, EM, .35) + (16,)
        if self.style == "grid":
            for x in range(0, W, 120):
                d.line((x, 0, x, H), fill=gc)
            for y in range(0, H, 120):
                d.line((0, y, W, y), fill=gc)
        elif self.style == "dots":
            for x in range(40, W, 80):
                for y in range(40, H, 80):
                    d.ellipse((x - 2, y - 2, x + 2, y + 2), fill=mix(BG, EM, .5) + (40,))
        elif self.style == "diag":
            off = int(t * 30) % 140
            for k in range(-H, W, 140):
                d.line((k + off, 0, k + off + H, H), fill=gc)
        for x, y, s, z in self.pts:
            yy = (y - t * (.02 + s * .04)) % 1
            a = int(40 + 60 * abs(math.sin(t * 1.3 + x * 9)))
            r = 2 + z * 3
            d.ellipse((x * W - r, yy * H - r, x * W + r, yy * H + r), fill=mix(EM, WHITE, .5) + (a,))
        return img


class Reel:
    def __init__(self, topic, seed):
        self.t, self.seed = topic, seed
        rg = random.Random(seed)
        set_theme(os.getenv("LEADS_THEME") or rg.choice(list(THEMES)))
        self.rg = rg
        self.bg = Bg(rg.randrange(10 ** 6))
        self.chars = load_chars()
        self.moodmap = {}
        self.mood = "happy"
        lg = HERE / "assets" / "logo.png"
        self.logo = Image.open(lg).convert("RGBA").resize((92, 92), Image.LANCZOS) if lg.exists() else None
        self._cc = {}

    # ----- chrome
    def chrome(self, img, tag, t, total):
        panel(img, 40, 52, 108, 108, 54, fill=T4 + (255,), outline=EM + (255,), ow=3)
        if self.logo:
            img.alpha_composite(self.logo, (48, 60))
        else:
            text(img, (94, 106), "LS", F(46), EM, "mm", shadow=False)
        text(img, (170, 84), "@" + topics.HANDLE, F(34), WHITE, "lm", shadow=False)
        d = ImageDraw.Draw(img)
        tw = d.textlength(tag, font=F(26)) + 56
        panel(img, 170, 112, tw, 48, 24, fill=T3 + (255,))
        d.ellipse((186, 130, 200, 144), fill=EM + (255,))
        text(img, (210, 136), tag, F(26), EM, "lm", shadow=False)
        d.rectangle((0, 0, W, 8), fill=(255, 255, 255, 25))
        d.rectangle((0, 0, int(W * t / total), 8), fill=EM + (255,))
        text(img, (W // 2, 1840), topics.BRAND_LINE, F(30, False), MUTE, "mm", shadow=False)

    # ----- captions with word highlight
    def caption(self, img, line, u, dur):
        words = line.split()
        f = F(60)
        d = ImageDraw.Draw(img)
        lines, cur = [], []
        for w in words:
            tt = " ".join(cur + [w])
            if d.textlength(tt, font=f) + 14 * len(cur) <= 900 or not cur:
                cur.append(w)
            else:
                lines.append(cur); cur = [w]
        lines.append(cur)
        lines = lines[-4:] if len(lines) > 4 else lines
        wts = [len(w) + 2 for w in words]
        tot = sum(wts)
        el = min(max((u * dur - .1) / max(dur - .5, .5), 0), 1) * tot
        acc, idx = 0, 0
        for i, w in enumerate(wts):
            if el >= acc:
                idx = i
            acc += w
        lh = 86
        y0 = 1735 - lh * len(lines)
        panel(img, 50, y0 - 24, W - 100, lh * len(lines) + 40, 38, fill=INK + (175,))
        n = 0
        for ln in lines:
            tw = d.textlength(" ".join(ln), font=f) + 14 * (len(ln) - 1)
            x = (W - tw) / 2
            for w in ln:
                ww = d.textlength(w, font=f)
                if n == idx:
                    panel(img, x - 9, y0 + 2, ww + 18, 74, 22, fill=EM + (255,))
                    d.text((x, y0 + 8), w, font=f, fill=INK + (255,))
                else:
                    d.text((x, y0 + 8), w, font=f, fill=WHITE + (255,) if n < idx else (125, 150, 146, 255))
                x += ww + d.textlength(" ", font=f) + 14
                n += 1
            y0 += lh

    # ----- scenes (content zone y 210..1350)
    def pick(self, mood):
        """character picture for a mood (falls back to any, avoids repeating the previous one)"""
        if not self.chars:
            return None
        names = list(self.chars)
        want = mood if mood in self.chars else self.rg.choice(names)
        return self.chars[want]

    def character(self, img, t, cx, base, h, mood="happy", pop=1.0):
        im = self.pick(mood)
        if im is None:
            return False
        key = (id(im), h)
        if key not in self._cc:
            c = im.resize((max(1, int(im.width * h / im.height)), h), Image.LANCZOS)
            self._cc[key] = c.filter(ImageFilter.UnsharpMask(radius=2, percent=70, threshold=2)) if h > im.height else c
        c = self._cc[key]
        if pop < 1:
            c = c.resize((max(1, int(c.width * (.85 + .15 * pop))), max(1, int(c.height * (.85 + .15 * pop)))), Image.LANCZOS)
        bob = int(8 * math.sin(t * 2))
        glow(img, (cx - c.width // 2 + 10, base - c.height + 40, cx + c.width // 2 - 10, base), EM, 70, 70)
        img.alpha_composite(c, (cx - c.width // 2, base - c.height + bob))
        return True

    def s_hook(self, img, u, t, d):
        L = d["lines"]
        for i, ln in enumerate(L[:2]):
            p = back((u * 8 - i * 1.2) / 1.6)
            if p <= 0:
                continue
            f = F(int(128 * (.4 + .6 * min(p, 1.05))))
            while ImageDraw.Draw(img).textlength(ln, font=f) > 960:
                f = F(f.size - 6)
            text(img, (W // 2, 330 + i * 190), ln, f, WHITE if i == 0 else EM, "mm", alpha=int(255 * min(1, p * 1.5)))
        if not self.character(img, t, W // 2, 1400, 800, self.mood, ease(u * 5)):
            cx, cy = W // 2, 960
            for k in range(4):
                r = 80 + ((t * 120 + k * 90) % 360)
                a = int(200 * (1 - (r - 80) / 360))
                ImageDraw.Draw(img).ellipse((cx - r, cy - r, cx + r, cy + r), outline=EM + (max(a, 0),), width=5)
            panel(img, cx - 70, cy - 70, 140, 140, 70, fill=EM + (255,))
            text(img, (cx, cy), "LEAD", F(34), INK, "mm", shadow=False)
            for k in range(6):
                a = t * .9 + k * 1.047
                x, y = cx + 300 * math.cos(a), cy + 300 * math.sin(a)
                ImageDraw.Draw(img).ellipse((x - 22, y - 22, x + 22, y + 22), fill=AMB + (230,))

    def s_stat(self, img, u, t, d):
        a, b = ease(u * 3), ease((u - .25) * 2.5)
        panel(img, 60, 230, 450, 250, 34, outline=TEAL + (255,))
        text(img, (285, 285), d["label"], F(30, False), MUTE, "mm", shadow=False)
        text(img, (285, 375), f"{int(d['value'] * a)}{d['suffix']}", F(70), WHITE, "mm")
        panel(img, 570, 230, 450, 250, 34, fill=T3 + (240,), outline=EM + (255,))
        text(img, (795, 285), d["result_label"], F(30, False), EM, "mm", shadow=False)
        text(img, (795, 375), f"{int(d['result'] * b)}{d.get('result_suffix', '')}", F(70), EM, "mm")
        ImageDraw.Draw(img).polygon([(526, 330), (556, 355), (526, 380)], fill=EM + (255,))
        n = int(30 * ease((u - .15) * 1.6))
        base = 960
        dd = ImageDraw.Draw(img)
        for i in range(30):
            x = 70 + i * 31
            hgt = 30 + 7 * i
            if i < n:
                col = EM if i < n - 1 else AMB
                dd.rounded_rectangle((x, base - hgt, x + 22, base), 8, fill=col + (255,))
            else:
                dd.rounded_rectangle((x, base - 16, x + 22, base), 8, fill=OFF + (255,))
        text(img, (W // 2, 1005), f"Day {max(n, 1)} / 30", F(34), MUTE, "mm", shadow=False)

    def s_funnel(self, img, u, t, d):
        steps = d["steps"][:3]
        ws = [900, 740, 600]
        cols = [T1, T2, EM]
        for i, s in enumerate(steps):
            p = ease((u * 3.2 - i * .6))
            if p <= 0:
                continue
            w = ws[i] * p
            y = 270 + i * 235
            glow(img, (W // 2 - w / 2, y, W // 2 + w / 2, y + 170), cols[i], 30, 80)
            panel(img, W // 2 - w / 2, y, w, 170, 40, fill=cols[i] + (255,))
            if p > .6:
                text(img, (W // 2, y + 85), s, F(44), WHITE if i < 2 else INK, "mm", shadow=i < 2)
            if i < 2 and p > .9:
                ImageDraw.Draw(img).polygon([(W // 2 - 24, y + 184), (W // 2 + 24, y + 184), (W // 2, y + 222)], fill=MUTE + (255,))
        if d.get("note") and u > .6:
            tw = ImageDraw.Draw(img).textlength(d["note"], font=F(32, False)) + 60
            panel(img, W // 2 - tw / 2, 960, tw, 70, 35, fill=mix(BG, AMB, .22) + (255,), outline=AMB + (255,), ow=2)
            text(img, (W // 2, 995), d["note"], F(32, False), AMB, "mm", shadow=False)

    def s_chat(self, img, u, t, d):
        panel(img, 110, 220, 860, 800, 52, fill=PANEL + (250,), outline=TEAL + (255,))
        panel(img, 110, 220, 860, 120, 52, fill=T5 + (255,))
        ImageDraw.Draw(img).ellipse((140, 244, 212, 316), fill=EM + (255,))
        im = self.pick(self.mood)
        if im is not None:
            av = im.crop((0, 0, im.width, int(im.height * .55))).resize((72, 72), Image.LANCZOS)
            m = Image.new("L", (72, 72), 0); ImageDraw.Draw(m).ellipse((0, 0, 71, 71), fill=255); av.putalpha(m)
            img.alpha_composite(av, (140, 244))
        else:
            text(img, (176, 280), "P", F(40), INK, "mm", shadow=False)
        text(img, (236, 262), "Prospect", F(36), WHITE, "la", shadow=False)
        text(img, (236, 304), "online", F(24, False), EM, "la", shadow=False)
        msgs = d["msgs"][:3]
        y = 380
        f = F(38, False)
        for i, (who, m) in enumerate(msgs):
            st = i * .3
            p = (u - st) / .12
            if p <= 0:
                continue
            if p < 1 and i > 0 or (p < 1):                                  # typing dots
                dd = ImageDraw.Draw(img)
                xx = 150 if who == "them" else 800
                panel(img, xx, y, 130, 70, 35, fill=BUB1 + (255,) if who == "them" else BUB2 + (255,))
                for k in range(3):
                    r = 7 + 4 * max(0, math.sin(t * 9 - k))
                    dd.ellipse((xx + 34 + k * 30 - r, y + 35 - r, xx + 34 + k * 30 + r, y + 35 + r), fill=WHITE + (230,))
                continue
            lines = wrap(m, f, 560)
            bh = 36 + 56 * len(lines)
            bw = int(max(ImageDraw.Draw(img).textlength(l, font=f) for l in lines) + 56)
            x = 150 if who == "them" else 930 - bw
            panel(img, x, y, bw, bh, 34, fill=BUB1 + (255,) if who == "them" else BUB2 + (255,))
            for k, l in enumerate(lines):
                text(img, (x + 28, y + 20 + 56 * k), l, f, WHITE, "la", shadow=False)
            y += bh + 30

    def s_steps(self, img, u, t, d):
        panel(img, 60, 240, 960, 100, 50, fill=T3 + (255,))
        text(img, (W // 2, 290), d["title"], F(44), EM, "mm", shadow=False)
        for i, it in enumerate(d["items"][:3]):
            p = ease((u * 3.4 - i * .8))
            if p <= 0:
                continue
            x = 60 + int((1 - p) * 700)
            y = 370 + i * 215
            glow(img, (x, y, x + 960, y + 190), EM, 30, 40)
            panel(img, x, y, 960, 190, 44, outline=EM + (255,))
            panel(img, x + 36, y + 35, 120, 120, 60, fill=EM + (255,))
            text(img, (x + 96, y + 95), str(i + 1), F(70), INK, "mm", shadow=False)
            ls = wrap(it, F(48), 700)[:2]
            for k, l in enumerate(ls):
                text(img, (x + 190, y + 95 + (k - (len(ls) - 1) / 2) * 62), l, F(48), WHITE, "lm")
            if p > .95:                                                         # check mark
                q = ease((u * 3.4 - i * .8 - .95) * 3)
                dd = ImageDraw.Draw(img)
                dd.line((x + 880, y + 95, x + 905, y + 123), fill=EM + (255,), width=10)
                if q > .5:
                    dd.line((x + 905, y + 123, x + 940, y + 69), fill=EM + (255,), width=10)

    def s_myth(self, img, u, t, d):
        a = ease(u * 4)
        panel(img, 60, 250, 960, 340, 44, fill=mix(BG, RED, .3) + (255,), outline=RED + (255,))
        panel(img, 100, 285, 170, 54, 27, fill=RED + (255,))
        text(img, (185, 312), "MYTH", F(30), WHITE, "mm", shadow=False)
        ls = wrap(d["myth"], F(62), 860)[:3]
        for k, l in enumerate(ls):
            text(img, (W // 2, 425 + k * 76 - (len(ls) - 1) * 20), l, F(62), WHITE, "mm")
        s = ease((u - .15) * 4)
        if s > 0:
            ImageDraw.Draw(img).line((110, 435, 110 + 860 * s, 415), fill=RED + (255,), width=12)
        p = ease((u - .38) * 3.5)
        if p > 0:
            y = 630 + int((1 - p) * 300)
            glow(img, (60, y, 1020, y + 340), EM, 40, 90)
            panel(img, 60, y, 960, 340, 44, fill=T3 + (255,), outline=EM + (255,))
            panel(img, 100, y + 35, 190, 54, 27, fill=EM + (255,))
            text(img, (195, y + 62), "TRUTH", F(30), INK, "mm", shadow=False)
            ls = wrap(d["truth"], F(62), 860)[:3]
            for k, l in enumerate(ls):
                text(img, (W // 2, y + 195 + k * 76 - (len(ls) - 1) * 20), l, F(62), WHITE, "mm")

    def s_cta(self, img, u, t, d):
        p = back(u * 4)
        text(img, (W // 2, 330), "DM karo", F(int(150 * min(max(p, .3), 1.05))), EM, "mm")
        text(img, (W // 2, 470), "business enquiry ke liye", F(46, False), WHITE, "mm")
        if not self.character(img, t, W // 2, 1430, 540, self.mood, ease(u * 5)):
            pass
        tw = ImageDraw.Draw(img).textlength("@" + topics.HANDLE, font=F(46)) + 80
        panel(img, W // 2 - tw / 2, 560, tw, 100, 50, fill=T3 + (255,), outline=EM + (255,))
        text(img, (W // 2, 610), "@" + topics.HANDLE, F(46), WHITE, "mm", shadow=False)
        s = 1 + .05 * math.sin(t * 6)
        bw, bh = int(560 * s), int(120 * s)
        panel(img, W // 2 - bw // 2, 720, bw, bh, bh // 2, fill=EM + (255,))
        text(img, (W // 2, 780), "FOLLOW", F(int(64 * s)), INK, "mm", shadow=False)
        if not self.chars:
            text(img, (W // 2, 960), "Roz ek naya sales tip", F(54), WHITE, "mm")
            text(img, (W // 2, 1040), "miss mat karo", F(54), AMB, "mm")

    SC = {"hook": s_hook, "stat": s_stat, "funnel": s_funnel, "chat": s_chat, "steps": s_steps, "myth": s_myth, "cta": s_cta}
    TAGS = {"hook": None, "stat": "THE NUMBERS", "funnel": "THE FUNNEL", "chat": "REAL CONVERSATION", "steps": "SYSTEM", "myth": "MYTH vs TRUTH", "cta": "NEXT STEP"}

    def frame(self, t, scenes, total):
        img = self.bg.frame(t)
        acc = 0
        tag = ""
        for i, (dur, sc) in enumerate(scenes):
            if t < acc + dur or i == len(scenes) - 1:
                u = min((t - acc) / dur, 1)
                tag = (sc["data"].get("tag") if sc["type"] == "hook" else self.TAGS[sc["type"]]) or "TIP"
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
                self.SC[kind](self, img, u, t, sc["data"])
                if kind in ("stat", "funnel", "steps", "myth", "chat"):
                    self.character(img, t, W // 2, 1385, 340, mood, ease(u * 6))
                if t - acc < .18:
                    img.alpha_composite(Image.new("RGBA", (W, H), (255, 255, 255, int(55 * (1 - (t - acc) / .18)))))
                self.caption(img, sc["say"], u, dur)
                break
            acc += dur
        self.chrome(img, tag, t, total)
        return img.convert("RGB")


def sfx(scenes, total, out):
    SR = 44100
    x = np.zeros(int((total + 1) * SR))
    acc = 0
    rg = np.random.RandomState(3)
    for dur, sc in scenes:
        n = int(.35 * SR); t = np.arange(n) / SR
        w = rg.randn(n) * np.exp(-t * 9) * np.sin(np.pi * np.minimum(t / .35, 1))        # soft whoosh
        k = int(acc * SR)
        x[k:k + n] += w * .18
        n2 = int(.18 * SR); t2 = np.arange(n2) / SR
        x[k + int(.12 * SR):k + int(.12 * SR) + n2] += np.sin(2 * np.pi * 740 * t2) * np.exp(-t2 * 22) * .16
        acc += dur
    with wave.open(str(out), "wb") as w:
        w.setnchannels(1); w.setsampwidth(2); w.setframerate(SR); w.writeframes((np.clip(x, -1, 1) * 32767).astype("<i2").tobytes())
    return out


def encode(fn, total, audio, out):
    cmd = [FFMPEG, "-v", "error", "-y", "-f", "rawvideo", "-pix_fmt", "rgb24", "-s", f"{W}x{H}", "-r", str(FPS), "-i", "-", "-i", str(audio),
           "-c:v", "libx264", "-preset", "veryfast", "-crf", "23", "-maxrate", "4500k", "-bufsize", "9000k", "-pix_fmt", "yuv420p", "-movflags", "+faststart",
           "-c:a", "aac", "-b:a", "160k", "-shortest", str(out)]
    p = subprocess.Popen(cmd, stdin=subprocess.PIPE)
    for i in range(int(total * FPS)):
        p.stdin.write(fn(i / FPS).tobytes())
    p.stdin.close()
    if p.wait():
        raise RuntimeError("ffmpeg failed")


def render(topic, out, seed, fake=False, tmp="tmp"):
    tmp = Path(tmp); tmp.mkdir(parents=True, exist_ok=True)
    lines = [s["say"] for s in topic["scenes"]]
    durs, vwav, vname = voice.build(lines, tmp, fake=fake)
    scenes = list(zip(durs, topic["scenes"]))
    total = sum(durs)
    r = Reel(topic, seed)
    fx = sfx(scenes, total, tmp / "sfx.wav")
    mix = tmp / "mix.m4a"
    subprocess.run([FFMPEG, "-v", "error", "-y", "-i", str(vwav), "-i", str(fx), "-filter_complex",
                    "[0:a][1:a]amix=inputs=2:duration=first:normalize=0:weights=1 0.6,loudnorm=I=-15:TP=-1.5,aformat=sample_rates=44100:channel_layouts=stereo",
                    "-c:a", "aac", "-b:a", "160k", str(mix)], check=True)
    encode(lambda t: r.frame(t, scenes, total), total, mix, out)
    return {"total": total, "voice": vname}


if __name__ == "__main__":
    idx = int(sys.argv[1]) if len(sys.argv) > 1 else 0
    t = topics.LIBRARY[idx]
    print(render(t, f"sample_{t['id']}.mp4", "demo" + t["id"], fake="--fake" in sys.argv))
