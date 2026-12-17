"""Daily topic for leads.solution.in: educational sales / lead-generation tips in Hinglish (Roman letters), honest: NO income promises, NO guarantees, NO invented stats.
Gemini writes a new topic every day (same JSON shape as LIBRARY); if Gemini is down or the text fails the checks, the next unused LIBRARY topic is used.
Scene types: hook, stat, funnel, chat, steps, myth, cta."""
import json, os, random, re, sys
import requests

HANDLE = os.getenv("LEADS_HANDLE") or "leads.solution.in"
BRAND_LINE = "Connect • Grow • Succeed"
API = "https://generativelanguage.googleapis.com/v1beta"
MODELS = ["gemini-3.6-flash", "gemini-3.5-flash", "gemini-3.7-flash"]

CTA_LINES = ["Agar aapko apne business ke liye proper lead plan chahiye, toh DM karo. Aur follow karo, roz ek naya sales tip milega.",
             "Apni lead list ya follow-up system par help chahiye? DM karo. Follow karo, taaki agla tip miss na ho.",
             "Is topic par aur seekhna hai? Follow karo. Aur business enquiry ke liye seedha DM karo."]

LIBRARY = [
 {"id": "math", "title": "30-din ka simple math", "scenes": [
  {"type": "hook", "say": "Affiliate aur network marketing mein sirf luck kaam nahi karta. Numbers aur consistency kaam karte hain.", "data": {"tag": "30-DAY MATH", "lines": ["Luck nahi.", "Numbers + consistency."]}},
  {"type": "stat", "say": "Maan lo aap roz sirf bees naye logon se baat karte ho. Yeh tees din mein chhe sau conversations ban jaati hain.", "data": {"label": "Roz ki baatcheet", "value": 20, "suffix": " / din", "result_label": "30 din mein", "result": 600, "result_suffix": " chats"}},
  {"type": "funnel", "say": "Inme se kuch reply karenge, kuch follow-up maangenge, aur kuch hi aage badhenge. Yeh aapke message aur follow-up par depend karta hai.", "data": {"steps": ["600 conversations", "Kuch replies", "Serious follow-ups"], "note": "Example math, koi guarantee nahi"}},
  {"type": "chat", "say": "Isliye har message simple rakho. Pehle sawaal poochho, phir apna offer batao. Jaldi pitch mat karo.", "data": {"msgs": [["them", "Bhai, ye kya hai?"], ["me", "Pehle aapka goal bata do, phir sahi option bataunga."], ["them", "Theek hai, batata hoon."]]}},
  {"type": "cta", "say": CTA_LINES[0], "data": {}}],
  "tags": ["#leadgenerationtips", "#networkmarketingtips", "#affiliatemarketingindia"], "points": ["Roz 20 naye logon se baat = 30 din mein 600 conversations", "Result aapke message aur follow-up par depend karta hai"]},
 {"id": "camera", "title": "Camera shy beginners", "scenes": [
  {"type": "hook", "say": "Camera shy ho? Followers kam hain? Fir bhi aap sales conversation shuru kar sakte ho.", "data": {"tag": "BEGINNER MYTH", "lines": ["Camera nahi?", "Koi baat nahi."]}},
  {"type": "myth", "say": "Log sochte hain ki pehle viral hona padega. Sach yeh hai ki shuruat mein sahi logon tak pahunchna zyada zaroori hai.", "data": {"myth": "Pehle viral hona padega", "truth": "Pehle sahi logon se baat karo"}},
  {"type": "steps", "say": "Teen simple step. Pehle profile saaf rakho. Phir daily WhatsApp status daalo. Aur interested logon ko direct message karo.", "data": {"title": "3-STEP SYSTEM", "items": ["Clean bio + highlights", "Daily WhatsApp status", "Interested logon ko direct DM"]}},
  {"type": "chat", "say": "Message aisa ho jaise dost se baat kar rahe ho. Zabardasti ka pitch nahi.", "data": {"msgs": [["me", "Hi! Aapne kal status dekha tha, kuch poochna tha?"], ["them", "Haan, details chahiye the."], ["me", "Zaroor, pehle bataiye aapka goal kya hai?"]]}},
  {"type": "cta", "say": CTA_LINES[1], "data": {}}],
  "tags": ["#salesforbeginners", "#whatsappmarketing", "#networkmarketingindia"], "points": ["Clean bio + highlights", "Daily WhatsApp status", "Interested logon ko direct DM"]},
 {"id": "followup", "title": "Follow-up ka sahi tareeka", "scenes": [
  {"type": "hook", "say": "Zyadatar sales ek message mein nahi hoti. Follow-up mein hoti hai. Par follow-up ka bhi ek tareeka hota hai.", "data": {"tag": "FOLLOW-UP", "lines": ["Ek message", "kaafi nahi."]}},
  {"type": "steps", "say": "Pehla message simple rakho. Doosre din ek useful baat bhejo. Teesre din seedha poochho ki aage badhna hai ya nahi.", "data": {"title": "3-DAY FOLLOW-UP", "items": ["Day 1: simple intro", "Day 2: useful baat", "Day 3: seedha sawaal"]}},
  {"type": "myth", "say": "Baar baar wahi message bhejna spam lagta hai. Har message mein kuch naya ya kaam ki baat honi chahiye.", "data": {"myth": "Roz same message bhejo", "truth": "Har message mein kuch naya do"}},
  {"type": "cta", "say": CTA_LINES[2], "data": {}}],
  "tags": ["#followuptips", "#salesskills", "#leadconversion"], "points": ["Day 1: simple intro", "Day 2: useful baat", "Day 3: seedha sawaal"]},
 {"id": "objection", "title": "Mehnga hai bole toh?", "scenes": [
  {"type": "hook", "say": "Agar prospect bole ki yeh mehnga hai, toh turant discount mat do. Pehle samjho ki asli problem kya hai.", "data": {"tag": "OBJECTION", "lines": ["\"Mehnga hai\"", "Ab kya bolein?"]}},
  {"type": "chat", "say": "Pehle sawaal poochho. Kabhi problem price nahi hoti, trust ya clarity hoti hai.", "data": {"msgs": [["them", "Thoda mehnga lag raha hai."], ["me", "Samajh sakta hoon. Kisse compare kar rahe ho?"], ["them", "Bas pata nahi, value samajh nahi aayi."]]}},
  {"type": "steps", "say": "Teen kaam karo. Dhyaan se suno. Value saaf samjhao. Aur phir ek chhota next step do.", "data": {"title": "OBJECTION PLAYBOOK", "items": ["Dhyaan se suno", "Value saaf samjhao", "Chhota next step do"]}},
  {"type": "cta", "say": CTA_LINES[0], "data": {}}],
  "tags": ["#salesobjections", "#salestips", "#closingskills"], "points": ["Dhyaan se suno", "Value saaf samjhao", "Chhota next step do"]},
 {"id": "quality", "title": "Lead quality vs quantity", "scenes": [
  {"type": "hook", "say": "Zyada leads ka matlab zyada sales nahi hota. Sahi leads par kaam karna zyada kaam aata hai.", "data": {"tag": "LEAD QUALITY", "lines": ["Zyada leads", "≠ zyada sales."]}},
  {"type": "funnel", "say": "Ek chhoti, interested list par poora dhyaan do. Wahi aapke time aur energy ka sahi use hai.", "data": {"steps": ["Badi list", "Interested log", "Serious buyers"], "note": "Focus = sahi logon par time"}},
  {"type": "steps", "say": "Lead ko teen cheezein dekh kar parkho. Kya unhe zaroorat hai? Kya wo reply karte hain? Aur kya unke paas time hai?", "data": {"title": "LEAD CHECK", "items": ["Zaroorat hai?", "Reply karte hain?", "Time aur interest hai?"]}},
  {"type": "cta", "say": CTA_LINES[1], "data": {}}],
  "tags": ["#leadquality", "#leadgenerationindia", "#salesstrategy"], "points": ["Zaroorat hai?", "Reply karte hain?", "Time aur interest hai?"]},
 {"id": "status", "title": "WhatsApp status ideas", "scenes": [
  {"type": "hook", "say": "WhatsApp status sirf photo daalne ke liye nahi hai. Yeh roz ka free marketing channel ban sakta hai.", "data": {"tag": "WHATSAPP STATUS", "lines": ["Status = free", "marketing channel."]}},
  {"type": "steps", "say": "Roz teen tarah ka status daalo. Ek useful tip. Ek chhoti kahani. Aur ek simple call to action.", "data": {"title": "DAILY STATUS MIX", "items": ["Ek useful tip", "Ek chhoti kahani", "Ek simple CTA"]}},
  {"type": "myth", "say": "Roz sirf offer daalna logon ko door karta hai. Pehle value do, phir offer.", "data": {"myth": "Roz sirf offer daalo", "truth": "Pehle value, phir offer"}},
  {"type": "cta", "say": CTA_LINES[2], "data": {}}],
  "tags": ["#whatsappstatus", "#digitalmarketingtips", "#smallbusinessindia"], "points": ["Ek useful tip", "Ek chhoti kahani", "Ek simple CTA"]},
]

SCENE_TYPES = {"hook", "stat", "funnel", "chat", "steps", "myth", "cta"}
BAD = re.compile(r"guarantee|100\s*%|lakh|crore|₹\s*\d|rs\.?\s*\d|earn|kamai|paisa kamao|income|rich|millionaire|scam|genuine|fake|instant|daily\s*\d+\s*leads|sure shot|jackpot", re.I)
ALLOWED_PHRASES = re.compile(r"koi guarantee nahi|guarantee nahi", re.I)


def check(t):
    """-> error text or None"""
    try:
        sc = t["scenes"]
        if not (4 <= len(sc) <= 6) or sc[0]["type"] != "hook" or sc[-1]["type"] != "cta":
            return "scene order"
        for s in sc:
            if s["type"] not in SCENE_TYPES or not (6 <= len(s["say"].split()) <= 34):
                return "scene shape"
            blob = json.dumps(s, ensure_ascii=False)
            if BAD.search(ALLOWED_PHRASES.sub("", blob)):
                return "claim words: " + BAD.search(ALLOWED_PHRASES.sub("", blob)).group(0)
            if re.search(r"[\u0900-\u097F]", s["say"]):
                return "must be Roman letters"
        if not t.get("title"):
            return "title"
    except Exception as ex:
        return "shape " + str(ex)[:60]
    return None


def _gen(used, today):
    key = os.getenv("GEMINI_API_KEY")
    if not key:
        return None
    prompt = f"""You write a 30-35 second Instagram Reel script for the page @{HANDLE} (business lead-generation help for affiliate marketers, network marketers and small businesses in India).
Language: natural Hinglish in ROMAN letters only (no Devanagari). Educational, practical, calm, honest.
HARD RULES: no income promises, no guarantees, no invented statistics, no claim like "X leads a day" results, no words like earn/income/rich/lakh/crore/guarantee/100%, no rupee amounts. Plain arithmetic examples are allowed only if labelled as an example.
Topic must be NEW. Already used titles: {json.dumps(used[-20:])}. Date: {today}.
Return JSON: {{"title": "...", "scenes": [5 scenes], "tags": ["#a","#b","#c"], "points": ["short bullet", "short bullet", "short bullet"]}}
Scenes in this order: hook, then 2-3 from [stat, funnel, chat, steps, myth], then cta. Each scene: {{"type":..., "say":"spoken Hinglish line, 12-28 words", "data":{{...}}}}
data shapes: hook {{"tag":"ALL CAPS 2-3 words","lines":["line1 (max 3 words)","line2 (max 4 words)"]}}; stat {{"label":"...","value":N,"suffix":" / din","result_label":"...","result":M,"result_suffix":" chats"}} (M = value*30 only);
funnel {{"steps":["3 short labels"],"note":"short honest note e.g. Example math"}}; chat {{"msgs":[["them","text"],["me","text"],["them","text"]]}} (max 3 msgs, each under 12 words); steps {{"title":"ALL CAPS","items":["3 short items under 5 words"]}};
myth {{"myth":"under 6 words","truth":"under 7 words"}}; cta {{"say" only, data {{}}}} and the cta say must invite to DM for business enquiry and follow for the next tip.
Tags: 3 niche hashtags with # (lowercase, no spaces)."""
    for m in MODELS:
        try:
            r = requests.post(f"{API}/models/{m}:generateContent", headers={"x-goog-api-key": key}, timeout=90,
                              json={"contents": [{"parts": [{"text": prompt}]}], "generationConfig": {"temperature": 1.0, "responseMimeType": "application/json"}})
            if r.ok:
                t = json.loads(re.sub(r"^```\w*|```$", "", r.json()["candidates"][0]["content"]["parts"][0]["text"].strip()))
                if isinstance(t, list):
                    t = t[0]
                err = check(t)
                if err:
                    print("topic rejected:", err, file=sys.stderr)
                    continue
                t["id"] = "ai-" + today
                return t
        except Exception as ex:
            print("topic gen failed:", m, str(ex)[:100], file=sys.stderr)
    return None


def next_topic(st, today, allow_ai=True):
    used = st.get("topics", [])
    t = _gen(used, today) if allow_ai else None
    if t:
        return t
    left = [x for x in LIBRARY if x["title"] not in used] or LIBRARY
    return left[len(used) % len(left)]


BASE_TAGS = ["#leadgeneration", "#salestips", "#digitalmarketingindia", "#businessgrowth", "#networkmarketing", "#affiliatemarketing", "#salesconversation", "#leadsolutionin"]


def caption(t):
    pts = t.get("points") or []
    body = "\n".join(f"✅ {p}" for p in pts[:3])
    tags = list(dict.fromkeys((t.get("tags") or []) + BASE_TAGS))[:12]
    return (f"{t['title']} 👇\n\n{body}\n\n💾 Save kar lo, agli baar kaam aayega.\n📩 Business enquiry ke liye DM karo.\n"
            f"👉 Roz ek naya sales tip ke liye follow karo @{HANDLE}\n\n" + " ".join(tags))


def first_comment(t):
    q = random.Random(t.get("id", "x")).choice(["Aap apne prospects ko sabse pehla message kya bhejte ho? Neeche likho 👇",
                                                  "Is tip mein se kaunsa aap aaj hi try karoge? Comment karo 👇",
                                                  "Aapka sabse bada sales challenge kya hai? Comment mein batao 👇"])
    return q + "\nBusiness enquiry ke liye DM karo. 📩"
