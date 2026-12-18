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
{"id": "firstmsg", "title": "Pehla message kaisa ho", "scenes": [
  {"type": "hook", "say": "Pehla message hi decide karta hai ki samne wala reply karega ya nahi. Isliye isse jaldi mein mat bhejo.", "data": {"tag": "FIRST MESSAGE", "lines": ["Pehla message", "sab kuch hai."]}},
  {"type": "myth", "say": "Log sochte hain ki lamba message zyada impress karta hai. Sach yeh hai ki chhota aur personal message zyada reply laata hai.", "data": {"myth": "Lamba message = impress", "truth": "Chhota message = reply"}},
  {"type": "steps", "say": "Teen rules yaad rakho. Message chhota rakho. Unka naam ya baat use karo. Aur end mein sirf ek sawaal poochho.", "data": {"title": "FIRST MESSAGE RULES", "items": ["Chhota rakho", "Personal touch do", "Ek hi sawaal poochho"]}},
  {"type": "cta", "say": CTA_LINES[0], "data": {}}],
  "tags": ["#firstmessage", "#salesoutreach", "#dmtips"], "points": ["Chhota rakho", "Personal touch do", "Ek hi sawaal poochho"]},
 {"id": "noreply", "title": "Reply nahi aaya toh?", "scenes": [
  {"type": "hook", "say": "Prospect ne reply nahi kiya? Pareshan mat ho. Zyadatar log busy hote hain, interested nahi hone ka matlab nahi hai.", "data": {"tag": "NO REPLY", "lines": ["Reply nahi aaya?", "Ab kya karein?"]}},
  {"type": "steps", "say": "Do din ka gap rakho. Phir naye angle se kuch useful bhejo. Aur aakhri message mein respect ke saath poochho.", "data": {"title": "WHEN THERE IS NO REPLY", "items": ["2 din ka gap", "Naya angle, useful baat", "Respect se aakhri sawaal"]}},
  {"type": "chat", "say": "Message aisa ho jo reply dena aasaan bana de. Bas haan ya na bhi chalega.", "data": {"msgs": [["me", "Hi! Kal ka message dekha? Bas haan ya na bata dijiye."], ["them", "Sorry, busy tha. Details bhej do."], ["me", "Zaroor, abhi bhejta hoon."]]}},
  {"type": "cta", "say": CTA_LINES[2], "data": {}}],
  "tags": ["#followup", "#salesfollowup", "#noreply"], "points": ["2 din ka gap", "Naya angle, useful baat", "Respect se aakhri sawaal"]},
 {"id": "trust", "title": "Profile trust kaise banaye", "scenes": [
  {"type": "hook", "say": "Aapko message karne se pehle log aapka profile dekhte hain. Agar profile confusing hai, toh reply nahi aata.", "data": {"tag": "PROFILE TRUST", "lines": ["Profile dekhte hain", "pehle log."]}},
  {"type": "myth", "say": "Log sochte hain ki fancy profile chahiye. Sach yeh hai ki clear profile zyada kaam karta hai.", "data": {"myth": "Fancy profile chahiye", "truth": "Clear profile chahiye"}},
  {"type": "steps", "say": "Teen cheezein theek karo. Saaf photo lagao. Bio mein bataao ki aap kis ki help karte ho. Aur apna process dikhao.", "data": {"title": "TRUST CHECKLIST", "items": ["Saaf photo", "Bio mein clear kaam", "Process dikhao"]}},
  {"type": "cta", "say": CTA_LINES[1], "data": {}}],
  "tags": ["#instagrambio", "#personalbranding", "#profiletips"], "points": ["Saaf photo", "Bio mein clear kaam", "Process dikhao"]},
 {"id": "routine", "title": "Roz ke 3 kaam", "scenes": [
  {"type": "hook", "say": "Lead generation mein roz ke chhote kaam bade kaam se zyada asar karte hain. Bas ek simple routine chahiye.", "data": {"tag": "DAILY ROUTINE", "lines": ["Roz ke 3 kaam", "bas itna."]}},
  {"type": "steps", "say": "Subah naye logon ko messages. Dopahar mein purane follow-ups. Aur shaam ko status aur review.", "data": {"title": "DAILY ROUTINE", "items": ["Subah: naye messages", "Dopahar: follow-ups", "Shaam: status + review"]}},
  {"type": "funnel", "say": "Chhoti consistency se list badhti hai, aur follow-up se baat aage badhti hai.", "data": {"steps": ["Naye log", "Baat-cheet", "Follow-up"], "note": "Consistency > ek din ka josh"}},
  {"type": "cta", "say": CTA_LINES[2], "data": {}}],
  "tags": ["#dailyroutine", "#consistency", "#salesroutine"], "points": ["Subah: naye messages", "Dopahar: follow-ups", "Shaam: status + review"]},
 {"id": "rejection", "title": "Na sunna seekho", "scenes": [
  {"type": "hook", "say": "Kisi ne na bola toh dil chhota mat karo. Sales mein na ka matlab hamesha na nahi hota.", "data": {"tag": "REJECTION", "lines": ["\"Na\" ka matlab", "hamesha na nahi."]}},
  {"type": "myth", "say": "Zyadatar log na ko personal le lete hain. Asal mein na ka matlab aksar abhi nahi ya samajh nahi aaya hota hai.", "data": {"myth": "Na matlab hamesha na", "truth": "Na matlab abhi nahi"}},
  {"type": "chat", "say": "Aise jawab do. Samjho, sawaal poochho, aur darwaza khula rakho.", "data": {"msgs": [["them", "Abhi interest nahi hai."], ["me", "Koi baat nahi! Kya aap bata sakte hain kis wajah se?"], ["them", "Timing sahi nahi hai."]]}},
  {"type": "cta", "say": CTA_LINES[0], "data": {}}],
  "tags": ["#rejection", "#salesmindset", "#objectionhandling"], "points": ["Na matlab aksar abhi nahi", "Sawaal poochho", "Darwaza khula rakho"]},
 {"id": "groups", "title": "Group mein spam mat karo", "scenes": [
  {"type": "hook", "say": "WhatsApp groups mein baar baar offer daalne se log aapko block kar dete hain. Isse bachna zaroori hai.", "data": {"tag": "GROUP RULES", "lines": ["Group mein spam", "mat karo."]}},
  {"type": "myth", "say": "Log sochte hain ki zyada groups mein zyada messages bhejo. Sach yeh hai ki pehle value do, phir baat shuru karo.", "data": {"myth": "Har group mein offer", "truth": "Pehle value, phir baat"}},
  {"type": "steps", "say": "Teen kaam karo. Group ke rules padho. Kaam ki baat share karo. Aur interested logon ko personal message karo.", "data": {"title": "GROUP PLAYBOOK", "items": ["Rules padho", "Kaam ki baat share karo", "Interested ko personal DM"]}},
  {"type": "cta", "say": CTA_LINES[1], "data": {}}],
  "tags": ["#whatsappgroups", "#spamfree", "#networkingtips"], "points": ["Rules padho", "Kaam ki baat share karo", "Interested ko personal DM"]},

]

SCENE_TYPES = {"hook", "stat", "funnel", "chat", "steps", "myth", "cta"}
BAD = re.compile(r"guarantee|100\s*%|lakh|crore|₹\s*\d|rs\.?\s*\d|\bearn|kamai|paisa kamao|income|rich|millionaire|scam|genuine|fake|instant|daily\s*\d+\s*leads|sure shot|jackpot", re.I)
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


ANGLES = ["first message to a prospect", "follow-up timing", "handling 'mehnga hai'", "WhatsApp status content", "lead quality vs quantity", "building trust before pitching", "listening before selling",
          "how to qualify a lead in 3 questions", "mistakes beginners make in DMs", "keeping a simple lead tracking sheet", "voice note vs text message", "how often to follow up",
          "asking for referrals politely", "talking to a skeptical prospect", "writing a clear offer in one line", "time management for part-time marketers", "dealing with rejection",
          "reviving old cold leads respectfully", "what to say when a prospect says 'I will think'", "making the call to action simple", "using stories instead of pitching", "avoiding spam in groups",
          "preparing before a call", "ending a conversation politely", "consistency over motivation"]


def _gen(used, today):
    import random as _r
    angle = _r.choice([a for a in ANGLES if a.split()[0].lower() not in " ".join(used[-8:]).lower()] or ANGLES)
    key = os.getenv("GEMINI_API_KEY")
    if not key:
        return None
    prompt = f"""You write a 30-35 second Instagram Reel script for the page @{HANDLE} (business lead-generation help for affiliate marketers, network marketers and small businesses in India).
Language: natural Hinglish in ROMAN letters only (no Devanagari). Educational, practical, calm, honest.
HARD RULES: no income promises, no guarantees, no invented statistics, no claim like "X leads a day" results, no words like earn/income/rich/lakh/crore/guarantee/100%, no rupee amounts. Plain arithmetic examples are allowed only if labelled as an example.
Topic must be NEW and about THIS angle today: "{angle}". Already used titles: {json.dumps(used[-20:])}. Date: {today}.
EVERYTHING the viewer reads must also be Hinglish in Roman letters (title, scene texts, steps, chat, myth/truth, points), NOT English sentences; short English business words are fine (follow-up, lead, DM, bio).
Return JSON: {{"title": "...", "scenes": [5 scenes], "tags": ["#a","#b","#c"], "points": ["short bullet", "short bullet", "short bullet"]}}
Scenes in this order: hook, then 2-3 from [stat, funnel, chat, steps, myth], then cta. Each scene: {{"type":..., "say":"spoken Hinglish line, 12-28 words", "data":{{...}}}}
Each scene may also have "mood": one of thinking, focused, happy, excited, amused, curious, confused, skeptical, surprised, inspired, stressed, frustrated, bored, anxious, sad, determined, relieved, exhausted, proud, suspicious, hesitant, daydreaming, alarmed, peaceful, hopeful (the presenter character shows it; hook = the problem feeling, cta = positive).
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
    import time
    return random.Random(f"{today}-{os.getenv('GITHUB_RUN_ID', '')}-{time.time()}").choice(left)      # test runs never repeat the same topic


BASE_TAGS = ["#leadgeneration", "#salestips", "#digitalmarketingindia", "#businessgrowth", "#networkmarketing", "#affiliatemarketing", "#salesconversation", "#leadsolutionin"]


def caption(t):
    pts = t.get("points") or []
    body = "\n".join(f"✅ {p}" for p in pts[:3])
    tags = list(dict.fromkeys((t.get("tags") or []) + BASE_TAGS))[:12]
    return (f"{t['title']} 👇\n\n{body}\n\n💾 Save kar lo, agli baar kaam aayega.\n📩 Business enquiry ke liye DM karo.\n"
            f"👉 Roz ek naya sales tip ke liye follow karo @{HANDLE}\n\n" + " ".join(tags))


def first_comment(t):
    q = random.choice(["Aap apne prospects ko sabse pehla message kya bhejte ho? Neeche likho 👇",
                                                  "Is tip mein se kaunsa aap aaj hi try karoge? Comment karo 👇",
                                                  "Aapka sabse bada sales challenge kya hai? Comment mein batao 👇"])
    return q + "\nBusiness enquiry ke liye DM karo. 📩"
