# leads.solution.in – रोज 1 Reel (ऑटो)

रोज एक Reel: Hinglish आवाज, animated scenes (आकडे, funnel, WhatsApp chat, steps, myth vs truth), word-highlight captions, कॅप्शन + हॅशटॅग्स + पहिली कमेंट, रँडम वेळ (संध्याकाळी 6:30–8:30).

## प्रामाणिक मजकूर (क्लायंटला आधी दाखवा)
कोणतेही उत्पन्नाचे आश्वासन, "guarantee", "100%", रुपयांचे आकडे किंवा खोटे आकडे नाहीत. Gemini ने लिहिलेला मजकूर `topics.py` मधील तपासणीतून जातो; नाही गेला तर लायब्ररीतील टॉपिक वापरला जातो.

## कॅरेक्टर्स
`assets/characters/` मध्ये इमेजेस ठेवा (transparent PNG सर्वोत्तम). ते hook आणि शेवटच्या CTA scene मध्ये, तसेच चॅटच्या प्रोफाइल फोटोत येतात. लोगो असल्यास `assets/logo.png`.

## सेटअप
1. फाइल्स रेपोच्या रूटमध्ये अपलोड करा.
2. Secrets: `IG_USER_ID`, `IG_ACCESS_TOKEN`, `CLOUDINARY_CLOUD_NAME`, `CLOUDINARY_UPLOAD_PRESET`, `GEMINI_API_KEY`.
3. Actions → **Leads MANUAL post** → `dry_run` ✔ → output artifact मधील MP4/TXT पाहा (आवाजासहित).
4. नंतर `dry_run` बंद करून खरी पोस्ट. रोजचे ऑटो-पोस्ट cron-job.org ट्रिगरने.
Variables (ऐच्छिक): `GEMINI_TTS_VOICE` (Orus/Charon/Puck), `LEADS_PER_DAY` (1 किंवा 2).
