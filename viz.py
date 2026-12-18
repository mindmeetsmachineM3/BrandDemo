"""Explainer graphics library (original, ivory + purple): icons, phone mockups, coin stacks, flow/stack/orbit/target/dashboard/gauge diagrams, flip boards ...
install(Series) adds scene VARIANTS; PLAN assigns different variants to every day so no two days look alike."""
import math, random
from PIL import Image, ImageDraw, ImageFilter
import curriculum
from reel import W, H, F, panel, text, wrap, ease, back

P, P2, PL, PD = (128, 84, 226), (168, 134, 246), (60, 52, 136), (80, 44, 170)
INK, SOFT, WHITE, AMB, RED, GRN = (240, 238, 255), (150, 150, 205), (255, 255, 255), (245, 166, 35), (240, 84, 110), (40, 190, 125)
DK, CARD, ACCT = (22, 14, 62), (26, 22, 74), (196, 170, 255)
TEAL, PINK, BLUE, ORG, YEL = (40, 190, 175), (240, 98, 146), (84, 130, 245), (255, 150, 80), (250, 205, 60)
ACC = [ORG, PINK, TEAL, BLUE, YEL, P2]

# ------------------------------------------------------------------ icons
_IC = {}


def _draw_icon(kind, f, g):
    S = 4
    s = lambda *v: [x * S for x in v]
    img = Image.new("RGBA", (400, 400), (0, 0, 0, 0))
    d = ImageDraw.Draw(img)
    rr = lambda b, r, **k: d.rounded_rectangle(s(*b), r * S, **k)
    el = lambda b, **k: d.ellipse(s(*b), **k)
    ln = lambda pts, w, **k: d.line(s(*pts), width=w * S, joint="curve", **k)
    if kind == "person":
        el((33, 12, 67, 46), fill=f); d.pieslice(s(18, 54, 82, 118), 180, 360, fill=f)
    elif kind == "people":
        for cx, sc, c in ((26, .7, g), (74, .7, g), (50, 1, f)):
            el((cx - 15 * sc, 26 - 4 * sc + (10 if sc < 1 else 0), cx + 15 * sc, 26 + 26 * sc + (10 if sc < 1 else 0)), fill=c)
            d.pieslice(s(cx - 26 * sc, 58 + (6 if sc < 1 else 0), cx + 26 * sc, 58 + 52 * sc + (6 if sc < 1 else 0)), 180, 360, fill=c)
    elif kind == "chat":
        rr((10, 14, 90, 68), 16, fill=f); d.polygon(s(28, 62, 26, 88, 52, 64), fill=f)
        for x in (32, 50, 68):
            el((x - 5, 36, x + 5, 46), fill=g)
    elif kind == "phone":
        rr((26, 6, 74, 94), 10, fill=f); rr((32, 16, 68, 76), 3, fill=g); el((46, 82, 54, 90), fill=g)
    elif kind == "coin":
        el((10, 10, 90, 90), fill=AMB); el((20, 20, 80, 80), outline=(200, 120, 0), width=4 * S)
        ln((42, 34, 62, 34), 6, fill=(150, 90, 0)); ln((42, 46, 62, 46), 6, fill=(150, 90, 0)); ln((44, 34, 60, 62), 6, fill=(150, 90, 0))
    elif kind == "rupee":
        el((8, 8, 92, 92), fill=f)
        ln((32, 30, 68, 30), 7, fill=g); ln((32, 44, 68, 44), 7, fill=g); ln((34, 30, 34, 30), 7, fill=g); ln((36, 30, 62, 70), 7, fill=g)
        d.arc(s(30, 28, 66, 56), 270, 90, fill=g, width=7 * S)
    elif kind == "cart":
        ln((8, 22, 22, 22, 34, 64, 80, 64, 90, 30, 26, 30), 7, fill=f); el((34, 74, 50, 90), fill=f); el((64, 74, 80, 90), fill=f)
    elif kind == "target":
        el((6, 6, 94, 94), fill=f); el((22, 22, 78, 78), fill=g); el((36, 36, 64, 64), fill=f); el((46, 46, 54, 54), fill=g)
    elif kind == "heart":
        el((10, 14, 52, 56), fill=f); el((48, 14, 90, 56), fill=f); d.polygon(s(13, 46, 87, 46, 50, 90), fill=f)
    elif kind == "share":
        ln((24, 50, 74, 24), 6, fill=f); ln((24, 50, 74, 76), 6, fill=f)
        for c in ((14, 40, 34, 60), (64, 14, 84, 34), (64, 66, 84, 86)):
            el(c, fill=f)
    elif kind == "bell":
        d.pieslice(s(20, 12, 80, 72), 180, 360, fill=f); rr((20, 40, 80, 72), 4, fill=f); rr((12, 66, 88, 76), 5, fill=f); el((42, 78, 58, 94), fill=f)
    elif kind == "mega":
        d.polygon(s(14, 38, 38, 38, 80, 14, 80, 78, 38, 62, 14, 62), fill=f); rr((24, 62, 40, 90), 5, fill=f); ln((86, 34, 94, 30), 5, fill=g); ln((86, 46, 96, 46), 5, fill=g)
    elif kind == "clock":
        el((8, 8, 92, 92), fill=f); el((16, 16, 84, 84), fill=g); ln((50, 50, 50, 26), 6, fill=f); ln((50, 50, 68, 58), 6, fill=f)
    elif kind == "cal":
        rr((10, 16, 90, 90), 12, fill=f); d.rectangle(s(10, 34, 90, 40), fill=g); rr((14, 38, 86, 86), 8, fill=g)
        for i in range(3):
            for j in range(2):
                rr((22 + i * 22, 48 + j * 18, 34 + i * 22, 58 + j * 18), 3, fill=f)
        rr((26, 6, 34, 24), 4, fill=f); rr((66, 6, 74, 24), 4, fill=f)
    elif kind == "link":
        rr((6, 32, 56, 68), 18, outline=f, width=9 * S); rr((44, 32, 94, 68), 18, outline=f, width=9 * S); ln((36, 50, 64, 50), 9, fill=f)
    elif kind == "form":
        rr((16, 8, 84, 92), 9, fill=f)
        for y in (26, 44, 62):
            rr((26, y, 74, y + 9), 4, fill=g)
        rr((26, 76, 56, 84), 4, fill=AMB)
    elif kind == "doc":
        d.polygon(s(18, 6, 62, 6, 82, 26, 82, 94, 18, 94), fill=f); d.polygon(s(62, 6, 62, 26, 82, 26), fill=g)
        for y in (44, 58, 72):
            ln((28, y, 72, y), 5, fill=g)
    elif kind == "star":
        pts = []
        for i in range(10):
            r = 46 if i % 2 == 0 else 20
            a = -math.pi / 2 + i * math.pi / 5
            pts += [50 + r * math.cos(a), 54 + r * math.sin(a)]
        d.polygon(s(*pts), fill=f)
    elif kind == "magnet":
        d.arc(s(16, 12, 84, 80), 180, 360, fill=f, width=18 * S); rr((16, 40, 34, 84), 3, fill=f); rr((66, 40, 84, 84), 3, fill=f)
        rr((16, 70, 34, 84), 3, fill=g); rr((66, 70, 84, 84), 3, fill=g)
    elif kind == "funnel":
        d.polygon(s(8, 14, 92, 14, 60, 54, 60, 88, 40, 78, 40, 54), fill=f)
    elif kind == "shop":
        d.polygon(s(10, 14, 90, 14, 96, 38, 4, 38), fill=f)
        for x in (22, 46, 70):
            d.polygon(s(x, 14, x + 12, 14, x + 12, 38, x, 38), fill=g)
        rr((14, 42, 86, 90), 4, fill=f); rr((40, 56, 62, 90), 3, fill=g)
    elif kind == "bookmark":
        d.polygon(s(24, 6, 76, 6, 76, 94, 50, 70, 24, 94), fill=f)
    elif kind == "check":
        el((6, 6, 94, 94), fill=GRN); ln((28, 52, 44, 68, 74, 34), 10, fill=WHITE)
    elif kind == "cross":
        el((6, 6, 94, 94), fill=RED); ln((32, 32, 68, 68), 10, fill=WHITE); ln((68, 32, 32, 68), 10, fill=WHITE)
    elif kind == "chart":
        for i, hh in enumerate((30, 52, 74)):
            rr((12 + i * 28, 90 - hh, 32 + i * 28, 90), 4, fill=f)
        ln((10, 48, 36, 30, 56, 38, 88, 8), 6, fill=AMB)
    elif kind == "eye":
        d.pieslice(s(4, 20, 96, 100), 180, 360, fill=f); d.pieslice(s(4, 0, 96, 80), 0, 180, fill=f); el((34, 30, 66, 62), fill=g); el((44, 40, 56, 52), fill=f)
    elif kind == "mail":
        rr((6, 20, 94, 80), 10, fill=f); ln((10, 26, 50, 58, 90, 26), 6, fill=g)
    elif kind == "search":
        el((10, 10, 66, 66), outline=f, width=10 * S); ln((58, 58, 90, 90), 12, fill=f)
    elif kind == "bulb":
        el((20, 6, 80, 66), fill=AMB); rr((36, 64, 64, 80), 4, fill=f); rr((40, 80, 60, 92), 5, fill=f)
    elif kind == "lock":
        rr((20, 44, 80, 92), 10, fill=f); d.arc(s(30, 10, 70, 70), 180, 360, fill=f, width=9 * S); el((44, 60, 56, 72), fill=g)
    elif kind == "gift":
        rr((12, 40, 88, 90), 6, fill=f); rr((8, 28, 92, 44), 5, fill=g); d.rectangle(s(44, 28, 56, 90), fill=AMB)
        el((22, 8, 50, 30), outline=AMB, width=6 * S); el((50, 8, 78, 30), outline=AMB, width=6 * S)
    elif kind == "play":
        el((6, 6, 94, 94), fill=f); d.polygon(s(38, 28, 38, 72, 74, 50), fill=g)
    elif kind == "question":
        d.text((50 * S, 54 * S), "?", font=F(330), fill=f, anchor="mm")
    elif kind == "gear":
        for i in range(8):
            a = i * math.pi / 4
            el((50 + 38 * math.cos(a) - 10, 50 + 38 * math.sin(a) - 10, 50 + 38 * math.cos(a) + 10, 50 + 38 * math.sin(a) + 10), fill=f)
        el((16, 16, 84, 84), fill=f); el((36, 36, 64, 64), fill=g)
    else:
        el((10, 10, 90, 90), fill=f)
    return img


def ic(kind, size, fg=P, bg=WHITE):
    k = (kind, size, fg, bg)
    if k not in _IC:
        _IC[k] = _draw_icon(kind, fg + (255,), bg + (255,)).resize((size, size), Image.LANCZOS)
    return _IC[k]


def put(img, kind, cx, cy, size, fg=P, bg=WHITE):
    im = ic(kind, int(size), fg, bg)
    img.alpha_composite(im, (int(cx - im.width / 2), int(cy - im.height / 2)))


KEYS = [("follow-up", "clock"), ("whatsapp", "chat"), ("dm", "chat"), ("message", "chat"), ("reply", "chat"), ("baat", "chat"), ("chat", "chat"), ("sawaal", "question"),
        ("hook", "question"), ("audience", "people"), ("customer", "people"), ("log", "people"), ("insaan", "people"), ("kaun", "people"), ("group", "people"),
        ("offer", "gift"), ("free", "gift"), ("profile", "person"), ("bio", "person"), ("photo", "person"), ("link", "link"), ("form", "form"), ("sheet", "form"),
        ("budget", "rupee"), ("paisa", "rupee"), ("kharch", "rupee"), ("cost", "rupee"), ("price", "rupee"), ("mehnga", "rupee"), ("ad ", "mega"), ("ads", "mega"), ("ad", "mega"),
        ("track", "chart"), ("number", "chart"), ("result", "chart"), ("review", "chart"), ("data", "chart"), ("count", "chart"), ("time", "clock"), ("din", "clock"), ("kal", "clock"),
        ("target", "target"), ("goal", "target"), ("niche", "target"), ("share", "share"), ("refer", "share"), ("bharosa", "heart"), ("trust", "heart"), ("proof", "heart"),
        ("save", "bookmark"), ("cta", "play"), ("action", "play"), ("click", "play"), ("magnet", "magnet"), ("lead", "magnet"), ("shop", "shop"), ("business", "shop"), ("dukaan", "shop"),
        ("tip", "bulb"), ("idea", "bulb"), ("sikha", "bulb"), ("source", "search"), ("kahan", "search"), ("dhund", "search"), ("dekh", "eye"), ("post", "doc"), ("likh", "doc")]
CYC = ["bulb", "target", "chat", "people", "chart", "gift", "clock", "star", "form", "eye"]


def pick_icon(s, i=0):
    s = s.lower()
    for k, v in KEYS:
        if k in s:
            return v
    return CYC[i % len(CYC)]


# ------------------------------------------------------------------ small drawing helpers
def chip(img, cx, cy, s, fill=P, fg=WHITE, fs=34, pad=30, alpha=255, icon=None):
    f = F(fs)
    tw = ImageDraw.Draw(img).textlength(s, font=f) + 2 * pad + (fs + 10 if icon else 0)
    panel(img, cx - tw / 2, cy - fs * .95, tw, fs * 1.9, fs * .95, fill=fill + (alpha,))
    if icon:
        put(img, icon, cx - tw / 2 + pad + fs * .5, cy, fs * 1.1, fg, fill)
    text(img, (cx + (fs + 10) / 2 * (1 if icon else 0), cy + 1), s, f, fg, "mm", shadow=False, alpha=alpha)
    return tw


def glow(img, cx, cy, r, col, a=90):
    g = Image.new("RGBA", img.size, (0, 0, 0, 0))
    ImageDraw.Draw(g).ellipse((cx - r, cy - r, cx + r, cy + r), fill=col + (a,))
    img.alpha_composite(g.filter(ImageFilter.GaussianBlur(r * .45)))


def avatar(img, cx, cy, r, col, ring=None):
    d = ImageDraw.Draw(img)
    if ring:
        d.ellipse((cx - r - 8, cy - r - 8, cx + r + 8, cy + r + 8), outline=ring + (255,), width=5)
    d.ellipse((cx - r, cy - r, cx + r, cy + r), fill=col + (255,))
    d.ellipse((cx - r * .32, cy - r * .62, cx + r * .32, cy + r * .02), fill=WHITE + (255,))
    d.pieslice((cx - r * .62, cy + r * .06, cx + r * .62, cy + r * 1.2), 180, 360, fill=WHITE + (255,))


def arrow(img, x1, y1, x2, y2, col=P, w=10, p=1.0):
    d = ImageDraw.Draw(img)
    x, y = x1 + (x2 - x1) * p, y1 + (y2 - y1) * p
    d.line((x1, y1, x, y), fill=col + (255,), width=w)
    if p > .9:
        a = math.atan2(y2 - y1, x2 - x1)
        d.polygon([(x2, y2), (x2 - 30 * math.cos(a - .5), y2 - 30 * math.sin(a - .5)), (x2 - 30 * math.cos(a + .5), y2 - 30 * math.sin(a + .5))], fill=col + (255,))


def phone(img, x, y, w, h, kind="feed", t=0, seed=0, dim=False, icon=None, tilt=0):
    r = random.Random(seed)
    lay = Image.new("RGBA", (int(w) + 40, int(h) + 40), (0, 0, 0, 0))
    ox = oy = 20
    d = ImageDraw.Draw(lay)
    d.rounded_rectangle((ox + 8, oy + 18, ox + w + 8, oy + h + 18), int(w * .13), fill=P + (60,))
    lay = lay.filter(ImageFilter.GaussianBlur(14))
    d = ImageDraw.Draw(lay)
    d.rounded_rectangle((ox, oy, ox + w, oy + h), int(w * .13), fill=DK + (255,), outline=(90, 80, 170, 255), width=3)
    sx, sy, sw, sh = ox + 12, oy + 14, w - 24, h - 28
    d.rounded_rectangle((sx, sy, sx + sw, sy + sh), int(w * .1), fill=(250, 248, 255, 255))
    d.rounded_rectangle((ox + w * .36, oy + 6, ox + w * .64, oy + 12), 3, fill=(90, 80, 130, 255))
    cols = [ACC[(seed + i) % len(ACC)] for i in range(4)]
    if kind in ("feed", "ad", "video"):
        d.ellipse((sx + 14, sy + 24, sx + 14 + sw * .1, sy + 24 + sw * .1), fill=P2 + (255,))
        d.rounded_rectangle((sx + sw * .24, sy + 30, sx + sw * .6, sy + 40), 5, fill=PL + (255,))
        by = sy + 24 + sw * .16
        bh = sh * (.46 if kind != "feed" else .3)
        d.rounded_rectangle((sx + 12, by, sx + sw - 12, by + bh), 16, fill=cols[0] + (255,))
        lay_i = lay
        if kind == "video":
            d.ellipse((sx + sw / 2 - sw * .13, by + bh / 2 - sw * .13, sx + sw / 2 + sw * .13, by + bh / 2 + sw * .13), fill=WHITE + (255,))
            d.polygon([(sx + sw / 2 - sw * .04, by + bh / 2 - sw * .06), (sx + sw / 2 - sw * .04, by + bh / 2 + sw * .06), (sx + sw / 2 + sw * .07, by + bh / 2)], fill=cols[0] + (255,))
        elif icon:
            li = ic(icon, int(sw * .3), WHITE, cols[0])
            lay.alpha_composite(li, (int(sx + sw / 2 - li.width / 2), int(by + bh / 2 - li.height / 2)))
        yy = by + bh + 14
        for k in range(3):
            d.rounded_rectangle((sx + 12, yy + k * 20, sx + sw - 12 - (k % 2) * sw * .25, yy + 10 + k * 20), 5, fill=PL + (255,))
        if kind == "ad":
            d.rounded_rectangle((sx + sw - 12 - sw * .34, yy + 66, sx + sw - 12, yy + 66 + 30), 14, fill=P + (255,))
        yy += 76
        if yy + 40 < sy + sh:
            d.rounded_rectangle((sx + 12, yy, sx + sw - 12, min(yy + sh * .22, sy + sh - 12)), 16, fill=cols[1] + (255,))
    elif kind == "chat":
        yy = sy + 40
        for k in range(4):
            mine = k % 2
            bw = sw * (.5 + .1 * (k % 3))
            d.rounded_rectangle((sx + sw - 14 - bw if mine else sx + 14, yy, sx + sw - 14 if mine else sx + 14 + bw, yy + 44), 22, fill=(P if mine else (230, 226, 242)) + (255,))
            yy += 62
    elif kind == "form":
        yy = sy + 50
        for k in range(3):
            d.rounded_rectangle((sx + 16, yy, sx + sw - 16, yy + 40), 12, outline=P2 + (255,), width=3, fill=WHITE + (255,))
            yy += 62
        d.rounded_rectangle((sx + 16, yy + 6, sx + sw - 16, yy + 56), 22, fill=P + (255,))
    if dim:
        d.rounded_rectangle((ox, oy, ox + w, oy + h), int(w * .13), fill=(235, 232, 240, 150))
    if tilt:
        lay = lay.rotate(tilt, resample=Image.BICUBIC, expand=True)
    img.alpha_composite(lay, (int(x - 20 - (lay.width - w - 40) / 2), int(y - 20 - (lay.height - h - 40) / 2)))


def coins(img, cx, base, n, col_scale=1.0, p=1.0, w=190):
    d = ImageDraw.Draw(img)
    k = int(n * p + .999)
    for i in range(k):
        y = base - i * 22 * col_scale
        a = min(1, (n * p - i))
        d.ellipse((cx - w / 2, y - 22, cx + w / 2, y + 20), fill=(214, 140, 20, 255))
        d.ellipse((cx - w / 2, y - 34, cx + w / 2, y + 8), fill=AMB + (255,), outline=(190, 115, 10, 255), width=3)
        d.ellipse((cx - w * .3, y - 26, cx + w * .3, y), outline=(230, 150, 20, 255), width=3)


def slab(img, cx, y, w, hh, col, lab, fs=42, ic_k=None):
    d = ImageDraw.Draw(img)
    dx, dy = 60, 36
    top = [(cx - w / 2 + dx, y), (cx + w / 2 + dx, y), (cx + w / 2, y + dy), (cx - w / 2, y + dy)]
    lc = tuple(min(255, c + 40) for c in col)
    dc = tuple(int(c * .75) for c in col)
    d.polygon([(cx + w / 2, y + dy), (cx + w / 2 + dx, y), (cx + w / 2 + dx, y + hh), (cx + w / 2, y + dy + hh)], fill=dc + (255,))
    d.polygon(top, fill=lc + (255,))
    d.rectangle((cx - w / 2, y + dy, cx + w / 2, y + dy + hh), fill=col + (255,))
    mw = w - (190 if ic_k else 60)
    dr = ImageDraw.Draw(img)
    while dr.textlength(lab, font=F(fs)) > mw and fs > 22:
        fs -= 2
    text(img, (cx + (40 if ic_k else 0), y + dy + hh / 2), lab, F(fs), WHITE, "mm", shadow=False)
    if ic_k:
        put(img, ic_k, cx - w / 2 + 60, y + dy + hh / 2, 64, WHITE, col)


def tiles(img, s, cx, cy, tw, th, fs, col=YEL, fg=DK, p=1.0, gap=10):
    n = len(s)
    x0 = cx - (n * tw + (n - 1) * gap) / 2
    for i, ch in enumerate(s):
        if ch == " ":
            continue
        q = ease(p * 1.6 - i * .08)
        if q <= 0:
            continue
        x = x0 + i * (tw + gap)
        hh = th * min(1, abs(math.cos((1 - q) * 1.5)))
        panel(img, x, cy - hh / 2, tw, hh, 14, fill=col + (255,))
        if hh > th * .5:
            text(img, (x + tw / 2, cy), ch, F(fs), fg, "mm", shadow=False)
        ImageDraw.Draw(img).line((x, cy, x + tw, cy), fill=(0, 0, 0, 90), width=3)


def burst(img, cx, cy, r1, r2, n, fill, ang=0.0):
    pts = []
    for i in range(n * 2):
        r = r1 if i % 2 == 0 else r2
        a = ang + i * math.pi / n
        pts.append((cx + r * math.cos(a), cy + r * math.sin(a)))
    ImageDraw.Draw(img).polygon(pts, fill=fill + (255,), outline=DK + (255,))


def title_chip(img, s, y=290, u=1):
    chip(img, 540, y, s, P, WHITE, 40, 40, alpha=int(255 * ease(u * 5)))


def item_text(img, s, x, y, w, fs=40, col=INK, anchor="lm", lines=2, alpha=255):
    ls = wrap(s, F(fs), w)[:lines]
    for k, l in enumerate(ls):
        text(img, (x, y + (k - (len(ls) - 1) / 2) * (fs + 14)), l, F(fs), col, anchor, shadow=False, alpha=alpha)


# ------------------------------------------------------------------ scene variants
def install(S):
    card = lambda img, *a, **k: S.card(None, img, *a, **k)

    # ---------- steps
    def st_flow(s, img, u, t, d):
        title_chip(img, d["title"], 290, u)
        cx = [190, 540, 890]
        for i, it in enumerate(d["items"][:3]):
            p = back(u * 3.2 - i * .7)
            if p <= 0:
                continue
            sz = int(250 * min(p, 1.05))
            c = ACC[(s.day + i) % len(ACC)]
            card(img, cx[i] - sz // 2, 560 - sz // 2, sz, sz, 56, fill=c, outline=c)
            put(img, cx[i], 560, sz * .5, WHITE, c, ) if False else img.alpha_composite(ic(pick_icon(it, i + s.day), int(sz * .5), WHITE, c), (int(cx[i] - sz * .25), int(560 - sz * .25)))
            panel(img, cx[i] - 126 - 0, 410 - 4, 0, 0)
            ImageDraw.Draw(img).ellipse((cx[i] - 140, 420 - 50, cx[i] - 90, 420), fill=INK + (255,)) if False else None
            ImageDraw.Draw(img).ellipse((cx[i] + sz // 2 - 46, 560 - sz // 2 - 14, cx[i] + sz // 2 + 12, 560 - sz // 2 + 44), fill=P + (255,))
            text(img, (cx[i] + sz // 2 - 17, 560 - sz // 2 + 15), str(i + 1), F(34), WHITE, "mm", shadow=False)
            item_text(img, it, cx[i], 790 + 4, 290, 36, INK, "mm", 3, int(255 * min(1, p * 2)))
            if i < 2:
                arrow(img, cx[i] + 140, 560, cx[i + 1] - 140, 560, P, 10, ease(u * 3.2 - i * .7 - .5))

    def st_stack(s, img, u, t, d):
        title_chip(img, d["title"], 290, u)
        cols = [P, (150, 104, 236), (96, 72, 190)]
        its = d["items"][:3]
        for k in range(len(its)):
            i = len(its) - 1 - k           # bottom slab first
            p = ease(u * 3.4 - k * .75)
            if p <= 0:
                continue
            y = 440 + i * 190 - int((1 - p) * 420)
            slab(img, 480, y, 640, 120, cols[i], its[i], 40 if len(its[i]) < 22 else 32, pick_icon(its[i], i))

    def st_check(s, img, u, t, d):
        card(img, 110, 270, 860, 760, 44, fill=CARD, outline=P)
        panel(img, 110, 270, 860, 130, 44, fill=YEL + (255,))
        ImageDraw.Draw(img).rectangle((110, 340, 970, 400), fill=YEL + (255,))
        text(img, (540, 335), d["title"], F(44), DK, "mm", shadow=False)
        for i, it in enumerate(d["items"][:3]):
            y = 470 + i * 175
            p = ease(u * 3.4 - i * .8)
            ImageDraw.Draw(img).rounded_rectangle((150, y, 240, y + 90), 20, outline=P + (255,), width=7, fill=PL + (255,))
            if p > 0:
                dd = ImageDraw.Draw(img)
                dd.line((168, y + 48, 190, y + 70), fill=GRN + (255,), width=14)
                dd.line((190, y + 70, 224, y + 20), fill=GRN + (255,), width=14)
            item_text(img, it, 280, y + 45, 520, 42, INK if p > 0 else SOFT, "lm", 2)
            put(img, 900, y + 45, 70, P2, WHITE) if False else img.alpha_composite(ic(pick_icon(it, i), 64, P2, CARD), (868, y + 14))

    def st_orbit(s, img, u, t, d):
        title_chip(img, d["title"], 290, u)
        hub = (540, 640)
        its = d["items"][:3]
        pos = [(250, 470), (830, 470), (540, 940)]
        for i, it in enumerate(its):
            p = ease(u * 3.2 - i * .6)
            if p <= 0:
                continue
            x, y = pos[i]
            ImageDraw.Draw(img).line((x, y, hub[0], hub[1]), fill=P2 + (150,), width=6)
            q = (t * .6 + i * .33) % 1
            ImageDraw.Draw(img).ellipse((x + (hub[0] - x) * q - 13, y + (hub[1] - y) * q - 13, x + (hub[0] - x) * q + 13, y + (hub[1] - y) * q + 13), fill=AMB + (255,))
            c = ACC[(s.day + i) % len(ACC)]
            w = 400
            card(img, x - w / 2, y - 62, w, 124, 62, fill=CARD, outline=c)
            ImageDraw.Draw(img).ellipse((x - w / 2 + 10, y - 52, x - w / 2 + 114, y + 52), fill=c + (255,))
            img.alpha_composite(ic(pick_icon(it, i + s.day), 60, WHITE, c), (int(x - w / 2 + 32), int(y - 30)))
            item_text(img, it, x - w / 2 + 130, y, w - 150, 30, INK, "lm", 2)
        r = 120 + 8 * math.sin(t * 3)
        glow(img, *hub, 200, P2, 100)
        ImageDraw.Draw(img).ellipse((hub[0] - r, hub[1] - r, hub[0] + r, hub[1] + r), fill=P + (255,))
        img.alpha_composite(ic(pick_icon(d["title"], s.day), 130, WHITE, P), (hub[0] - 65, hub[1] - 65))

    def st_phone(s, img, u, t, d):
        p0 = ease(u * 4)
        phone(img, 70, 280 + (1 - p0) * 200, 380, 720, "feed", t, s.day, icon=pick_icon(d["title"], s.day))
        chip(img, 260, 250, d["title"][:18], P, WHITE, 28, 24) if False else None
        for i, it in enumerate(d["items"][:3]):
            p = ease(u * 3.4 - i * .8)
            if p <= 0:
                continue
            x, y = 500 + int((1 - p) * 500), 300 + i * 240
            ImageDraw.Draw(img).line((440, 400 + i * 100, x + 10, y + 85), fill=P2 + (120,), width=5)
            c = ACC[(s.day + i) % len(ACC)]
            card(img, x, y, 520, 170, 40, outline=c)
            ImageDraw.Draw(img).ellipse((x + 20, y + 30, x + 130, y + 140), fill=c + (255,))
            img.alpha_composite(ic(pick_icon(it, i + s.day), 66, WHITE, c), (x + 42, y + 52))
            item_text(img, it, x + 150, y + 85, 350, 34, INK, "lm", 3)

    def st_ladder(s, img, u, t, d):
        title_chip(img, d["title"], 290, u)
        ImageDraw.Draw(img).line((130, 400, 130, 400 + min(1, u * 1.5) * 620), fill=PL + (255,), width=10)
        for i, it in enumerate(d["items"][:3]):
            p = ease(u * 3.2 - i * .7)
            if p <= 0:
                continue
            y = 400 + i * 230
            ImageDraw.Draw(img).ellipse((100, y + 70, 160, y + 130), fill=P + (255,), outline=WHITE + (255,), width=6)
            c = ACC[(s.day + i + 2) % len(ACC)]
            x = 200 + int((1 - p) * 500)
            card(img, x, y, 830, 200, 44, outline=c)
            panel(img, x + 24, y + 28, 144, 144, 36, fill=c + (255,))
            img.alpha_composite(ic(pick_icon(it, i + s.day), 84, WHITE, c), (x + 54, y + 58))
            item_text(img, it, x + 196, y + 100, 600, 42, INK, "lm", 2)

    # ---------- compare
    def cm_phones(s, img, u, t, d):
        for side, (title, items, good) in enumerate(((d["left"], d["left_items"], False), (d["right"], d["right_items"], True))):
            p = ease(u * 3.4 - side * .5)
            if p <= 0:
                continue
            x = 130 + side * 500
            chip(img, x + 150, 290, title, P if good else (170, 160, 190), WHITE, 32, 26)
            phone(img, x, 340 + (1 - p) * 160, 300, 520, "video" if good else "feed", t, s.day + side * 2, dim=not good, icon=pick_icon(title, side))
            put(img, x + 150, 905, 70, WHITE, WHITE) if False else img.alpha_composite(ic("check" if good else "cross", 70), (x + 115, 880))
            item_text(img, items[0], x + 150, 1010, 440, 32, INK, "mm", 2)
        chip(img, 540, 600, "VS", AMB, DK, 40, 22)

    def cm_coins(s, img, u, t, d):
        pr = ease(u * 2.4)
        for side, (title, items, good) in enumerate(((d["left"], d["left_items"], False), (d["right"], d["right_items"], True))):
            cx = 290 + side * 500
            chip(img, cx, 290, title, P if good else (170, 160, 190), WHITE, 34, 28)
            n = 9 if good else 3
            card(img, cx - 220, 350, 440, 480, 40, fill=CARD, outline=AMB if good else (70, 62, 150))
            coins(img, cx, 760, n, 1.0, pr if good else min(1, pr * 1.4))
            img.alpha_composite(ic("chart" if good else "clock", 80, P2, CARD), (cx - 40, 380))
            item_text(img, items[0], cx, 900, 430, 32, INK, "mm", 2)
            item_text(img, items[1], cx, 985, 430, 32, SOFT if not good else P, "mm", 2)
        chip(img, 540, 590, "VS", AMB, DK, 36, 20)

    def cm_vs(s, img, u, t, d):
        for side, (title, items, good) in enumerate(((d["left"], d["left_items"], False), (d["right"], d["right_items"], True))):
            p = back(u * 3.2 - side * .5)
            if p <= 0:
                continue
            cx = 290 + side * 500
            r = int(130 * min(p, 1.05))
            c = GRN if good else RED
            glow(img, cx, 430, 200, c, 80)
            ImageDraw.Draw(img).ellipse((cx - r, 430 - r, cx + r, 430 + r), fill=c + (255,), outline=WHITE + (255,), width=8)
            img.alpha_composite(ic(pick_icon(title, side + s.day), int(r * 1.1), WHITE, c), (cx - int(r * .55), 430 - int(r * .55)))
            text(img, (cx, 620), title, F(40), ACCT if good else INK, "mm", shadow=False)
            for k, it in enumerate(items[:2]):
                y = 690 + k * 150
                card(img, cx - 230, y, 460, 124, 34, outline=c)
                item_text(img, it, cx, y + 62, 400, 32, INK, "mm", 2)
        chip(img, 540, 430, "VS", AMB, DK, 44, 24)

    def cm_gauge(s, img, u, t, d):
        cx, cy, R = 540, 640, 330
        dd = ImageDraw.Draw(img)
        for k, c in enumerate((RED, AMB, GRN)):
            dd.arc((cx - R, cy - R, cx + R, cy + R), 180 + k * 60, 240 + k * 60, fill=c + (255,), width=64)
        a = math.radians(180 + 180 * ease(u * 1.7))
        dd.line((cx, cy, cx + (R - 40) * math.cos(a), cy + (R - 40) * math.sin(a)), fill=WHITE + (255,), width=16)
        dd.ellipse((cx - 36, cy - 36, cx + 36, cy + 36), fill=WHITE + (255,))
        chip(img, 250, 800, d["left"], RED, WHITE, 32, 24); chip(img, 830, 800, d["right"], GRN, WHITE, 32, 24)
        item_text(img, d["left_items"][0], 250, 900, 420, 32, INK, "mm", 2)
        item_text(img, d["right_items"][0], 830, 900, 420, 32, INK, "mm", 2)
        item_text(img, d["left_items"][1], 250, 1000, 420, 30, SOFT, "mm", 2, alpha=int(255 * ease((u - .3) * 4)))
        item_text(img, d["right_items"][1], 830, 1000, 420, 30, P, "mm", 2, alpha=int(255 * ease((u - .3) * 4)))

    # ---------- concept
    def kc_dash(s, img, u, t, d):
        card(img, 80, 270, 920, 600, 44)
        panel(img, 80, 270, 920, 110, 44, fill=PL + (255,))
        text(img, (130, 325), d["word"][:20], F(44), P, "lm", shadow=False)
        ImageDraw.Draw(img).ellipse((870, 312, 892, 334), fill=(RED if int(t * 2) % 2 else (255, 150, 170)) + (255,)); text(img, (905, 323), "LIVE", F(26), RED, "lm", shadow=False)
        rg = random.Random(s.day)
        pts = [(140 + i * 90, 800 - (i * 38 + rg.randint(-28, 28))) for i in range(9)]
        k = max(2, int(len(pts) * ease(u * 1.6)))
        ImageDraw.Draw(img).line(pts[:k], fill=P + (255,), width=10, joint="curve")
        for x, y in pts[:k]:
            ImageDraw.Draw(img).ellipse((x - 11, y - 11, x + 11, y + 11), fill=AMB + (255,))
        for i, (ik, c) in enumerate((("people", TEAL), ("chat", PINK), ("rupee", ORG))):
            panel(img, 120 + i * 290, 420, 250, 80, 40, fill=c + (255,))
            img.alpha_composite(ic(ik, 48, WHITE, c), (140 + i * 290, 436))
            ImageDraw.Draw(img).rounded_rectangle((200 + i * 290, 452, 340 + i * 290, 468), 8, fill=WHITE + (200,))
        item_text(img, d["sub"], 540, 960, 880, 48, INK, "mm", 2, int(255 * ease((u - .15) * 4)))

    def kc_target(s, img, u, t, d):
        chip(img, 540, 290, d["word"], P, WHITE, 52, 44, alpha=int(255 * ease(u * 5)))
        cx, cy = 540, 640
        for k, r in enumerate((300, 210, 120)):
            rr = r * (1 + .02 * math.sin(t * 3 - k))
            ImageDraw.Draw(img).ellipse((cx - rr, cy - rr, cx + rr, cy + rr), outline=P2 + (255,), width=6, fill=(PL if k % 2 == 0 else CARD) + (255,))
        for i in range(7):
            a = i * 2 * math.pi / 7 + .5
            r = 255 if i % 2 else 170
            hit = i == 0
            x, y = cx + r * math.cos(a), cy + r * math.sin(a)
            if hit:
                q = ease((u - .3) * 2.2)
                x, y = x + (cx - x) * q * .8, y + (cy - y) * q * .8
            avatar(img, x, y, 36, AMB if hit else P2, RED if hit else None)
        put(img, cx, cy, 120, RED, WHITE) if False else img.alpha_composite(ic("target", 110, P, CARD), (cx - 55, cy - 55))
        item_text(img, d["sub"], 540, 1010, 880, 46, INK, "mm", 2, int(255 * ease((u - .15) * 4)))

    def kc_board(s, img, u, t, d):
        w = d["word"].upper()
        rows = [w]
        if len(w) > 9 and " " in w:
            ws = w.split()
            best = min(range(1, len(ws)), key=lambda i: abs(len(" ".join(ws[:i])) - len(" ".join(ws[i:]))))
            rows = [" ".join(ws[:best]), " ".join(ws[best:])]
        for ri, rw in enumerate(rows):
            n = max(len(rw), 1)
            tw = min(110, int(900 / n) - 10)
            tiles(img, rw, 540, 440 + ri * 200, tw, int(tw * 1.4), int(tw * .95), YEL, DK, u, 10)
        card(img, 80, 440 + (len(rows)) * 190, 920, 230, 40)
        item_text(img, d["sub"], 540, 440 + len(rows) * 190 + 115, 820, 50, INK, "mm", 2, int(255 * ease((u - .25) * 4)))
        put(img, 900, 330, 90, P2, WHITE) if False else img.alpha_composite(ic(pick_icon(d["word"], s.day), 90, P2, CARD), (860, 250))

    def kc_phone(s, img, u, t, d):
        text(img, (540, 320), d["word"], F(100 if len(d["word"]) < 11 else 70), ACCT, "mm", shadow=False, alpha=int(255 * ease(u * 5)))
        phone(img, 390, 410, 300, 540, "video", t, s.day + 3, icon=pick_icon(d["word"], s.day))
        for i in range(4):
            a = t * .8 + i * math.pi / 2
            x, y = 540 + 330 * math.cos(a), 690 + 160 * math.sin(a)
            c = ACC[(i + s.day) % len(ACC)]
            ImageDraw.Draw(img).ellipse((x - 54, y - 54, x + 54, y + 54), fill=c + (255,), outline=WHITE + (255,), width=5)
            img.alpha_composite(ic(CYC[(i + s.day) % len(CYC)], 60, WHITE, c), (int(x - 30), int(y - 30)))
        item_text(img, d["sub"], 540, 1010, 900, 44, INK, "mm", 2, int(255 * ease((u - .15) * 4)))

    def kc_sticky(s, img, u, t, d):
        lay = Image.new("RGBA", (760, 700), (0, 0, 0, 0))
        dd = ImageDraw.Draw(lay)
        dd.rectangle((50, 60, 730, 660), fill=P + (70,))
        dd.rectangle((30, 40, 700, 630), fill=(255, 236, 140, 255))
        dd.ellipse((330, 14, 390, 74), fill=RED + (255,))
        lay2 = ImageDraw.Draw(lay)
        f = F(120)
        w = d["word"]
        while lay2.textlength(w, font=f) > 600:
            f = F(f.size - 10)
        for i, ln in enumerate(wrap(w, f, 600)[:2]):
            lay2.text((365, 250 + i * (f.size + 10) - (0 if len(wrap(w, f, 600)) < 2 else f.size // 2)), ln, font=f, fill=DK + (255,), anchor="mm")
        lay2.line((120, 470, 620, 470), fill=AMB + (255,), width=8)
        for i, ln in enumerate(wrap(d["sub"], F(40, False), 560)[:3]):
            lay2.text((365, 520 + i * 52), ln, font=F(40, False), fill=DK + (255,), anchor="mm")
        lay = lay.rotate(-5 + 2 * math.sin(t * 1.5), resample=Image.BICUBIC)
        sc = back(u * 4)
        lay = lay.resize((int(760 * min(sc, 1.04)), int(700 * min(sc, 1.04))), Image.LANCZOS)
        img.alpha_composite(lay, (540 - lay.width // 2, 250))
        img.alpha_composite(ic(pick_icon(w, s.day), 150, P, CARD), (810, 190)) if False else None

    def kc_burst(s, img, u, t, d):
        r = int(380 * back(u * 3))
        burst(img, 540, 620, max(r, 10), max(int(r * .86), 8), 14, YEL, t * .3)
        w = d["word"]
        f = F(110)
        while ImageDraw.Draw(img).textlength(w, font=f) > 560 and f.size > 40:
            f = F(f.size - 8)
        ls = wrap(w, f, 560)[:2]
        for i, ln in enumerate(ls):
            text(img, (540, 620 + (i - (len(ls) - 1) / 2) * (f.size + 8)), ln, f, DK, "mm", shadow=False, alpha=int(255 * ease(u * 5)))
        for i in range(4):
            a = t + i * 1.57
            x, y = 540 + 460 * math.cos(a), 620 + 330 * math.sin(a)
            img.alpha_composite(ic(CYC[(i + s.day) % len(CYC)], 70, ACC[(i + s.day) % 6], CARD), (int(x - 35), int(y - 35)))
        item_text(img, d["sub"], 540, 1030, 900, 44, INK, "mm", 2, int(255 * ease((u - .2) * 4)))

    # ---------- myth
    def my_xword(s, img, u, t, d):
        card(img, 60, 260, 960, 470, 48, outline=PL)
        chip(img, 540, 310, "MYTH", RED, WHITE, 30, 28)
        ls = wrap(d["myth"], F(76), 860)[:3]
        for k, l in enumerate(ls):
            text(img, (540, 470 + (k - (len(ls) - 1) / 2) * 96), l, F(76), INK, "mm", shadow=False)
        q = ease((u - .12) * 3)
        dd = ImageDraw.Draw(img)
        if q > 0:
            dd.line((150, 380, 150 + 780 * q, 640), fill=RED + (255,), width=18)
            if q > .5:
                dd.line((930, 380, 930 - 780 * (q - .5) * 2, 640), fill=RED + (255,), width=18)
        p = ease((u - .4) * 3)
        if p > 0:
            panel(img, 60, 790 + (1 - p) * 200, 960, 200, 100, fill=YEL + (255,), outline=DK + (255,), ow=4)
            item_text(img, d["truth"], 540, 890 + (1 - p) * 200, 860, 56, DK, "mm", 2)

    def my_error(s, img, u, t, d):
        card(img, 70, 260, 940, 440, 36, fill=CARD, outline=RED)
        panel(img, 70, 260, 940, 80, 36, fill=(255, 226, 232, 255))
        for i, c in enumerate((RED, AMB, GRN)):
            ImageDraw.Draw(img).ellipse((106 + i * 44, 286, 130 + i * 44, 310), fill=c + (255,))
        j = int(6 * math.sin(t * 40)) if (u * 10) % 1 < .3 else 0
        text(img, (540 + j + 5, 420), "ERROR", F(110), TEAL, "mm", shadow=False, alpha=140)
        text(img, (540 - j, 420), "ERROR", F(110), RED, "mm", shadow=False)
        for k, l in enumerate(wrap(d["myth"], F(48), 840)[:2]):
            text(img, (540, 545 + k * 62), l, F(48), INK, "mm", shadow=False)
        p = ease((u - .4) * 3)
        if p > 0:
            y = 760 + (1 - p) * 250
            card(img, 120, y, 840, 250, 60, fill=GRN, outline=(20, 120, 80))
            img.alpha_composite(ic("check", 90), (150, int(y + 20)))
            text(img, (270, y + 55), "SACH", F(40), WHITE, "lm", shadow=False)
            item_text(img, d["truth"], 540, y + 165, 760, 46, WHITE, "mm", 2)

    # ---------- chat
    def ch_phone(s, img, u, t, d):
        phone(img, 250, 250, 580, 800, "none", t, s.day)
        dd = ImageDraw.Draw(img)
        panel(img, 262, 264, 556, 110, 50, fill=P + (255,))
        dd.ellipse((290, 284, 350, 344), fill=WHITE + (255,))
        img.alpha_composite(ic("person", 40, P, CARD), (300, 296))
        text(img, (370, 310), "Customer", F(34), WHITE, "lm", shadow=False)
        y, f = 410, F(34, False)
        for i, (who, m) in enumerate(d["msgs"][:3]):
            p = (u - i * .3) / .12
            if p <= 0:
                continue
            mine = who == "me"
            if p < 1:
                continue
            ls = wrap(m, f, 380)
            bh = 30 + 46 * len(ls)
            bw = int(max(dd.textlength(l, font=f) for l in ls) + 44)
            x = 800 - bw if mine else 284
            panel(img, x, y, bw, bh, 30, fill=(P if mine else (62, 54, 138)) + (255,))
            for k, l in enumerate(ls):
                text(img, (x + 22, y + 16 + 46 * k), l, f, WHITE, "la", shadow=False)
            y += bh + 24
        put(img, 900, 330, 100, P, WHITE) if False else None
        img.alpha_composite(ic("heart", 90, PINK, CARD), (870, 270 + int(10 * math.sin(t * 3))))

    # ---------- funnel
    def fn_layers(s, img, u, t, d):
        its = d["steps"][:3]
        cols = [(96, 72, 190), P2, P]
        for k in range(len(its)):
            i = len(its) - 1 - k
            p = ease(u * 3.2 - k * .7)
            if p <= 0:
                continue
            slab(img, 480, 380 + i * 190 - int((1 - p) * 380), 660 - i * 60, 120, cols[i], its[i], 42, pick_icon(its[i], i))
        if d.get("note") and u > .6:
            chip(img, 540, 990, d["note"], (255, 241, 214), (150, 90, 0), 30, 30)

    def fn_pipe(s, img, u, t, d):
        its = d["steps"][:3]
        dd = ImageDraw.Draw(img)
        top, bot = 280, 930
        for k in range(3):
            y0, y1 = top + k * 215, top + (k + 1) * 215 - 12
            w0, w1 = 800 - k * 220, 800 - (k + 1) * 220 + 30
            p = ease(u * 3.2 - k * .6)
            if p <= 0:
                continue
            c = [(96, 72, 190), P2, P][k]
            dd.polygon([(430 - w0 / 2, y0), (430 + w0 / 2, y0), (430 + w1 / 2, y1), (430 - w1 / 2, y1)], fill=c + (255,))
            text(img, (430, (y0 + y1) / 2), its[k], F(40), WHITE, "mm", shadow=False)
            img.alpha_composite(ic(pick_icon(its[k], k), 70, P if k == 0 else WHITE, c), (int(840 + 20), int((y0 + y1) / 2 - 35)))
        rg = random.Random(s.day)
        for i in range(14):
            q = (t * .3 + i / 14) % 1
            y = top + q * (bot - top)
            lvl = min(2, int((y - top) / 215))
            xr = 760 - lvl * 220
            if rg.random() < .0:
                continue
            x = 430 + (rg.random() - .5) * (xr - 140 * lvl) * .8
            if i % (lvl + 1) == 0:
                dd.ellipse((x - 14, y - 14, x + 14, y + 14), fill=(AMB if lvl == 2 else WHITE) + (255,))
        if d.get("note") and u > .6:
            chip(img, 540, 1010, d["note"], (255, 241, 214), (150, 90, 0), 30, 30)

    # ---------- stat
    def sa_coins(s, img, u, t, d):
        a = ease(u * 2.5)
        card(img, 60, 250, 430, 560, 40)
        text(img, (275, 310), d["label"], F(30, False), SOFT, "mm", shadow=False)
        coins(img, 275, 690, 9, 1.0, a, 200)
        text(img, (275, 745), f"{int(d['value'] * a)}{d['suffix']}", F(72), INK, "mm", shadow=False)
        card(img, 590, 250, 430, 560, 40, fill=P, outline=PD)
        text(img, (805, 310), d["result_label"], F(30, False), PL, "mm", shadow=False)
        b = ease((u - .25) * 2.5)
        n = max(1, int(d["result"] * b / 2))
        for i in range(min(10, n)):
            avatar(img, 660 + (i % 5) * 82, 420 + (i // 5) * 110, 32, AMB if i % 2 else (210, 190, 255))
        text(img, (805, 745), f"{int(d['result'] * b)}{d.get('result_suffix', '')}", F(72), WHITE, "mm", shadow=False)
        ImageDraw.Draw(img).polygon([(500, 500), (580, 530), (500, 560)], fill=AMB + (255,))
        if u > .5:
            chip(img, 540, 920, "1000 ÷ 10 = 100 per lead", (255, 241, 214), (150, 90, 0), 38, 36)

    # ---------- questions
    def q_common(s, img, u, t, d, n=3, y0=280, fs=74):
        for i, ln in enumerate(wrap(d["text"], F(fs), 940)[:n]):
            p = back((u * 9 - i * 1.1) / 1.4)
            if p <= 0:
                continue
            text(img, (540, y0 + i * (fs + 28)), ln, F(int(fs * (.5 + .5 * min(p, 1.05)))), INK, "mm", shadow=False, alpha=int(255 * min(1, p * 1.6)))

    def q_phone(s, img, u, t, d):
        q_common(s, img, u, t, d)
        phone(img, 610, 760, 320, 560, "ad", t, s.day, icon=pick_icon(d["text"], s.day), tilt=8 + 3 * math.sin(t * 2))
        for i, (x, y) in enumerate(((560, 780), (960, 1000))):
            r = 50 + 6 * math.sin(t * 4 + i)
            ImageDraw.Draw(img).ellipse((x - r, y - r, x + r, y + r), fill=AMB + (255,))
            text(img, (x, y + 2), "?", F(66), DK, "mm", shadow=False)
        s.char(img, t, 290, 1480, 660, s.mood, ease(u * 5))

    def q_scroll(s, img, u, t, d):
        q_common(s, img, u, t, d)
        off = (t * 160) % 340
        for i in range(-1, 4):
            y = 640 + i * 340 - off
            if y < 560 or y > 1300:
                continue
            c = ACC[(i + s.day) % len(ACC)]
            card(img, 120, y, 840, 280, 40, fill=CARD, outline=PL)
            panel(img, 150, y + 30, 340, 220, 28, fill=c + (255,))
            img.alpha_composite(ic(CYC[(i + s.day) % len(CYC)], 110, WHITE, c), (265, int(y + 85)))
            for k in range(3):
                ImageDraw.Draw(img).rounded_rectangle((520, y + 50 + k * 64, 920 - k * 90, y + 80 + k * 64), 15, fill=PL + (255,))
        chip(img, 880, 700, "STOP!", RED, WHITE, 40, 30)
        s.char(img, t, 540, 1480, 340, s.mood, ease(u * 5))

    def q_search(s, img, u, t, d):
        q_common(s, img, u, t, d)
        r = 150 + 10 * math.sin(t * 4)
        glow(img, 540, 840, 260, P2, 100)
        ImageDraw.Draw(img).ellipse((540 - r, 840 - r, 540 + r, 840 + r), outline=P + (255,), width=26, fill=(255, 255, 255, 220))
        ImageDraw.Draw(img).line((540 + r * .7, 840 + r * .7, 540 + r * 1.5, 840 + r * 1.5), fill=P + (255,), width=34)
        text(img, (540, 842), "?", F(190), AMB, "mm", shadow=False)
        for i in range(3):
            a = t * .9 + i * 2.1
            img.alpha_composite(ic(CYC[(i + s.day) % len(CYC)], 80, ACC[(i + s.day) % 6], CARD), (int(540 + 400 * math.cos(a) - 40), int(840 + 150 * math.sin(a) - 40)))
        s.char(img, t, 540, 1480, 340, s.mood, ease(u * 5))

    # ---------- day cards
    def dc_board(s, img, u, t, d):
        n = d["day"]
        tiles(img, "DAY" if n else "30", 540, 420, 150, 210, 150, YEL, DK, u * 1.3, 14)
        tiles(img, f"{n:02d}" if n else "DAYS", 540, 670, 190 if n else 110, 250 if n else 170, 190 if n else 110, P, WHITE, u * 1.3 - .2, 14)
        text(img, (540, 870), "of 30" if n else "30 REELS", F(46, False), INK, "mm", shadow=False)
        for i, ln in enumerate(wrap(d["title"], F(60), 940)[:2]):
            text(img, (540, 960 + i * 76), ln, F(60), P, "mm", shadow=False, alpha=int(255 * ease(u * 4)))
        s.char(img, t, 540, 1400, 330, s.mood, ease(u * 5))

    def dc_grid(s, img, u, t, d):
        n = d["day"]
        for k in range(30):
            x, y = 150 + (k % 6) * 156, 300 + (k // 6) * 130
            done = k < n - 1
            cur = k == n - 1
            on = ease(u * 3 - k * .02)
            c = P if done else (AMB if cur else PL)
            r = 48 * (1 + .12 * math.sin(t * 5) if cur else 1)
            ImageDraw.Draw(img).ellipse((x - r, y - r, x + r, y + r), fill=c + (255,))
            text(img, (x, y), str(k + 1), F(34), WHITE if (done or cur) else SOFT, "mm", shadow=False)
        text(img, (540, 1010), f"DAY {n:02d}" if n else "30 DAYS • 30 REELS", F(80), P, "mm", shadow=False)
        for i, ln in enumerate(wrap(d["title"], F(52), 940)[:1]):
            text(img, (540, 1090), ln, F(52), INK, "mm", shadow=False)
        s.char(img, t, 540, 1400, 330, s.mood, ease(u * 5))

    def dc_calendar(s, img, u, t, d):
        n = d["day"]
        p = back(u * 3)
        card(img, 190, 270, 700, 640, 50, outline=P)
        panel(img, 190, 270, 700, 150, 50, fill=P + (255,))
        ImageDraw.Draw(img).rectangle((190, 360, 890, 420), fill=P + (255,))
        for x in (300, 780):
            ImageDraw.Draw(img).rounded_rectangle((x - 14, 240, x + 14, 310), 12, fill=WHITE + (255,))
        text(img, (540, 345), "30 DAYS • 30 REELS" if not n else "LEAD MASTERCLASS", F(34), WHITE, "mm", shadow=False)
        f = F(int(300 * min(max(p, .3), 1.05)))
        text(img, (540, 640), f"{n:02d}" if n else "30", f, P, "mm", shadow=False)
        text(img, (540, 840), "DAY" if n else "REELS", F(70), AMB, "mm", shadow=False)
        for i, ln in enumerate(wrap(d["title"], F(60), 940)[:2]):
            text(img, (540, 990 + i * 74), ln, F(60), INK, "mm", shadow=False, alpha=int(255 * ease(u * 4)))
        s.char(img, t, 540, 1400, 330, s.mood, ease(u * 5))

    def dc_block(s, img, u, t, d):
        n = d["day"]
        big = f"DAY {n:02d}" if n else "INTRO"
        f = F(int(210 * min(1, .5 + back(u * 3) * .5)))
        for k in range(14, 0, -2):
            text(img, (540 + k, 470 + k), big, f, PD if k > 2 else P, "mm", shadow=False)
        text(img, (540, 470), big, f, WHITE, "mm", shadow=False)
        text(img, (540 + 3, 470 + 3), big, f, PD, "mm", shadow=False, alpha=0)
        chip(img, 540, 690, "LEARNING LEAD GENERATION", AMB, DK, 34, 34)
        for i, ln in enumerate(wrap(d["title"], F(72), 940)[:2]):
            text(img, (540, 840 + i * 92), ln, F(72), INK, "mm", shadow=False, alpha=int(255 * ease(u * 4)))
        img.alpha_composite(ic(pick_icon(d["title"], s.day), 150, P, CARD), (880, 270)) if False else None
        s.char(img, t, 540, 1400, 330, s.mood, ease(u * 5))

    # ---------- task
    def tk_notepad(s, img, u, t, d):
        card(img, 130, 260, 820, 780, 40, fill=CARD, outline=P)
        panel(img, 130, 260, 820, 130, 40, fill=YEL + (255,))
        ImageDraw.Draw(img).rectangle((130, 340, 950, 390), fill=YEL + (255,))
        text(img, (540, 325), "AAJ KA TASK", F(54), DK, "mm", shadow=False)
        for i in range(3):
            y = 460 + i * 150
            ImageDraw.Draw(img).rounded_rectangle((180, y, 250, y + 70), 14, outline=P + (255,), width=6)
            ImageDraw.Draw(img).rounded_rectangle((290, y + 8, 880 - i * 80, y + 28), 10, fill=PL + (255,))
            ImageDraw.Draw(img).rounded_rectangle((290, y + 42, 760 - i * 60, y + 58), 8, fill=PL + (255,))
        q = ease((u - .3) * 2)
        ImageDraw.Draw(img).rounded_rectangle((170, 880, 910, 880 + 4), 2, fill=PL + (255,))
        for i, l in enumerate(wrap(d["task"], F(40), 700)[:4]):
            text(img, (540, 930 - 0 + i * 0), "", F(10), INK, "mm") if False else None
        # checks drawn progressively
        for i in range(3):
            if q * 3 > i:
                y = 460 + i * 150
                ImageDraw.Draw(img).line((192, y + 36, 210, y + 54), fill=GRN + (255,), width=12)
                ImageDraw.Draw(img).line((210, y + 54, 238, y + 14), fill=GRN + (255,), width=12)
        ls = wrap(d["task"], F(38, False), 740)[:3]
        for i, l in enumerate(ls):
            text(img, (540, 1010 + (i - 1) * 0), "", F(10), INK) if False else None
        card(img, 80, 1060, 920, 40 + 50 * len(ls), 34, fill=CARD, outline=AMB)
        for i, l in enumerate(ls):
            text(img, (540, 1080 + 25 + i * 50), l, F(38, False), INK, "mm", shadow=False, alpha=int(255 * ease(u * 4)))

    def tk_comment(s, img, u, t, d):
        card(img, 80, 260, 920, 430, 44, outline=P)
        text(img, (540, 330), "AAJ KA TASK", F(46), ACCT, "mm", shadow=False)
        for i, l in enumerate(wrap(d["task"], F(40, False), 820)[:5]):
            text(img, (540, 410 + i * 54), l, F(40, False), INK, "mm", shadow=False, alpha=int(255 * ease(u * 4)))
        card(img, 100, 820, 880, 130, 65, fill=CARD, outline=P)
        img.alpha_composite(ic("person", 70, P2, CARD), (130, 850))
        typed = "DONE"[:int(ease((u - .4) * 2.5) * 4 + .5)]
        text(img, (240, 885), typed + ("|" if int(t * 2) % 2 else ""), F(60), INK, "lm", shadow=False)
        chip(img, 850, 885, "POST", P, WHITE, 30, 26)
        text(img, (540, 1010), "Comment karo: DONE", F(40), ACCT, "mm", shadow=False)

    def tk_save(s, img, u, t, d):
        card(img, 130, 260, 820, 600, 44, outline=P)
        text(img, (540, 330), "AAJ KA TASK", F(46), ACCT, "mm", shadow=False)
        for i, l in enumerate(wrap(d["task"], F(42, False), 720)[:5]):
            text(img, (540, 420 + i * 60), l, F(42, False), INK, "mm", shadow=False, alpha=int(255 * ease(u * 4)))
        q = back((u - .4) * 3)
        if q > 0:
            sz = int(220 * min(q, 1.1))
            img.alpha_composite(ic("bookmark", sz, AMB, CARD), (540 - sz // 2, 900))
        chip(img, 540, 1160, "SAVE THIS REEL", P, WHITE, 40, 40) if False else None
        text(img, (540, 1135), "Reel ko SAVE karo", F(46), ACCT, "mm", shadow=False)

    # ---------- teaser
    def te_clock(s, img, u, t, d):
        n = d["day"]
        cx, cy, R = 540, 560, 250
        dd = ImageDraw.Draw(img)
        glow(img, cx, cy, 330, AMB, 90)
        dd.ellipse((cx - R, cy - R, cx + R, cy + R), fill=WHITE + (255,), outline=P + (255,), width=14)
        for k in range(12):
            a = k * math.pi / 6
            dd.line((cx + (R - 30) * math.cos(a), cy + (R - 30) * math.sin(a), cx + (R - 8) * math.cos(a), cy + (R - 8) * math.sin(a)), fill=DK + (255,), width=8)
        a = t * 1.5
        dd.line((cx, cy, cx + 140 * math.cos(a), cy + 140 * math.sin(a)), fill=P + (255,), width=16)
        dd.line((cx, cy, cx + 90 * math.cos(a / 12), cy + 90 * math.sin(a / 12)), fill=AMB + (255,), width=20)
        dd.ellipse((cx - 16, cy - 16, cx + 16, cy + 16), fill=DK + (255,))
        text(img, (540, 900), (f"KAL: DAY {n:02d}" if n else "NAYE TOPICS JALD"), F(62), INK, "mm", shadow=False)
        if d.get("when"):
            chip(img, 540, 1000, d["when"], PL, ACCT, 40, 36)
        sc = 1 + .05 * math.sin(t * 6)
        chip(img, 540, 1130, "✓ FOLLOW KARO" if False else "FOLLOW KARO", P, WHITE, int(46 * sc), 44)
        text(img, (540, 1240), f"Comment: {'DAY ' + str(n) if n else 'DONE'}", F(40), INK, "mm", shadow=False)

    def te_share(s, img, u, t, d):
        n = d["day"]
        phone(img, 110, 330, 330, 600, "video", t, s.day + 1, icon="play")
        phone(img, 640, 330, 330, 600, "feed", t, s.day + 4, icon="people")
        text(img, (275, 600), f"DAY {n:02d}" if n else "30/30", F(46), WHITE, "mm", shadow=False)
        q = (t * .8) % 1
        arrow(img, 470, 630, 610, 630, P, 12, 1)
        ImageDraw.Draw(img).ellipse((470 + 140 * q - 16, 614, 470 + 140 * q + 16, 646), fill=AMB + (255,))
        img.alpha_composite(ic("share", 110, WHITE, P2), (485, 560)) if False else None
        chip(img, 540, 1010, "SHARE THIS REEL", P, WHITE, 44, 44, icon="share")
        text(img, (540, 1110), "Ek dost ko bhejo jise yeh chahiye", F(36, False), INK, "mm", shadow=False)
        text(img, (540, 1180), f"Comment: {'DAY ' + str(n) if n else 'DONE'}", F(40), ACCT, "mm", shadow=False)

    S.SC2 = {("steps", "flow"): st_flow, ("steps", "stack"): st_stack, ("steps", "check"): st_check, ("steps", "orbit"): st_orbit, ("steps", "phone"): st_phone, ("steps", "ladder"): st_ladder,
             ("compare", "phones"): cm_phones, ("compare", "coins"): cm_coins, ("compare", "vs"): cm_vs, ("compare", "gauge"): cm_gauge,
             ("concept", "dash"): kc_dash, ("concept", "target"): kc_target, ("concept", "board"): kc_board, ("concept", "phone"): kc_phone, ("concept", "sticky"): kc_sticky, ("concept", "burst"): kc_burst,
             ("myth", "xword"): my_xword, ("myth", "error"): my_error, ("chat", "phone"): ch_phone, ("funnel", "layers"): fn_layers, ("funnel", "pipe"): fn_pipe, ("stat", "coins"): sa_coins,
             ("question", "phone"): q_phone, ("question", "scroll"): q_scroll, ("question", "search"): q_search,
             ("daycard", "board"): dc_board, ("daycard", "grid"): dc_grid, ("daycard", "calendar"): dc_calendar, ("daycard", "block"): dc_block,
             ("task", "notepad"): tk_notepad, ("task", "comment"): tk_comment, ("task", "save"): tk_save, ("teaser", "clock"): te_clock, ("teaser", "share"): te_share}


# ------------------------------------------------------------------ plan: which variant each day gets
VARIANTS = {"steps": ["flow", "stack", "check", "orbit", "phone", "ladder", None], "compare": ["phones", "coins", "vs", "gauge", None],
            "concept": ["dash", "target", "board", "phone", "sticky", "burst", None], "myth": ["xword", "error", None], "chat": ["phone", None], "funnel": ["layers", "pipe", None], "stat": ["coins", None],
            "question": ["phone", "scroll", "search", None], "daycard": ["board", "grid", "calendar", "block", None], "task": ["notepad", "comment", "save", None], "teaser": ["clock", "share", None]}


def _plan():
    rg = random.Random(2026)
    pools = {k: [] for k in VARIANTS}
    last = {}
    plan = {}
    for day in curriculum.DAYS:
        kinds = ["question", "daycard"] + [s["type"] for s in day["scenes"]] + ["task", "teaser"]
        got = []
        for i, k in enumerate(kinds):
            if not pools[k]:
                pool = [v for v in VARIANTS[k] if v]
                rg.shuffle(pool)
                if pool and last.get(k) == pool[0] and len(pool) > 1:
                    pool.append(pool.pop(0))
                pools[k] = pool
            v = pools[k].pop(0) if pools[k] else None
            last[k] = v
            got.append(v)
        plan[day["day"]] = got
    return plan


PLAN = _plan()
