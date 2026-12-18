# leads.solution.in – "30 Days 30 Reels" Lead Generation Masterclass

रोज एक Reel, 31 reels: **Day 0 (intro) + Day 1 ते Day 30**. प्रत्येक Reel मध्ये **एक concept, एक practical example, एक task**, आणि शेवटी "उद्याचा Day" teaser.
Ivory + purple लूक, Hinglish आवाज, word-highlight captions, characters (assets/characters/), आणि **प्रत्येक Day चा स्वतंत्र cover photo**.
कॅप्शन: "Day N of 30 Days..." + हुक + "In this reel we will understand" + TODAY'S TASK + "DAY N+1 – Tomorrow at 7:00 PM" + Follow/Comment + SEO Keywords + हॅशटॅग्स. पहिली कमेंट आपोआप.

## प्रामाणिक मजकूर
उत्पन्नाचे आश्वासन, guarantee, रुपयांचे आकडे किंवा खोटे आकडे नाहीत ("No fake promises"). मजकूर `curriculum.py` मध्ये आहे: तिथे कोणताही दिवस बदलता येतो.

## सेटअप
1. फाइल्स रेपोच्या रूटमध्ये अपलोड करा (`assets/characters/` तसेच ठेवा).
2. Secrets: `IG_USER_ID`, `IG_ACCESS_TOKEN`, `CLOUDINARY_CLOUD_NAME`, `CLOUDINARY_UPLOAD_PRESET`, `GEMINI_API_KEY`.
3. Actions → **Leads MANUAL post** → `day` = `0`, `dry_run` ✔ → output artifact मध्ये MP4 + `_cover.jpg` + caption TXT (आवाजासहित) पाहा. कोणताही Day (0–30) असा तपासता येतो.
4. खरी पोस्ट: `dry_run` बंद. `day` रिकामे ठेवल्यास मालिकेतला पुढचा Day पोस्ट होतो.
5. रोजचे ऑटो-पोस्ट: ठरलेल्या वेळी (Variable `LEADS_TIME`, डिफॉल्ट `19:00` IST) cron-job.org ट्रिगरने. Day 0 → Day 1 → ... → Day 30, मग थांबते. पुन्हा सुरू करायचे तर `python post.py --restart`.
Variables (ऐच्छिक): `LEADS_TIME` (उदा. `11:11`), `GEMINI_TTS_VOICE` (Orus/Charon/Puck).

## Naya (graphics update)
- `viz.py`: explainer graphics library (phone mockups, coins, funnel/stack, target, dashboard, flip-board, gauge, notepad, calendar grid...). Har Day (0-30) la vegla variant combination milto (`viz.PLAN`), mhanje roj vegla disto.
- Cover (`dayNN_cover.jpg`): series header, presenter, sticky note, "DAY nn / 30" chip, bold title, 4 icon cards.
- Fakt FORMAT/style reference sarkha; text, illustrations, character ani handle sagle original ahet.

## Presenter photo + expressions (NAVA)
- Client chi photo: `assets/presenter/main.jpg`. Reel madhe ti circle madhe disto, cover var motha disto.
- Vegvegle emotions (happy, thinking, surprised, worried, confident, excited, serious, smile) banvayla: GitHub > Actions > **Make expressions** > Run workflow (ekdach). Te `assets/presenter/` madhe apoaap save hotat.
- Te naslyas sagle reels madhe mool photo vaparla jato.
- Theme: dark navy (reference sarkha), purple/yellow accents. Series: "Bina ads ke lead generation - business growth".
