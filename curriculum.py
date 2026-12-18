"""30 Days - 30 Reels: Lead Generation Masterclass (original content for @leads.solution.in).
Each lesson = ONE concept, ONE practical example, ONE actionable task. Honest: no income promises, no fake stats, no guarantees.
Day 0 is the series intro; Days 1-30 are the lessons. Language: Hinglish in Roman letters."""

def K(word, sub, say): return {"type": "concept", "say": say, "data": {"word": word, "sub": sub}}
def V(lt, li, rt, ri, say): return {"type": "compare", "say": say, "data": {"left": lt, "left_items": li, "right": rt, "right_items": ri}}
def S(title, items, say): return {"type": "steps", "say": say, "data": {"title": title, "items": items}}
def M(myth, truth, say): return {"type": "myth", "say": say, "data": {"myth": myth, "truth": truth}}
def C(msgs, say): return {"type": "chat", "say": say, "data": {"msgs": msgs}}
def F(steps, note, say): return {"type": "funnel", "say": say, "data": {"steps": steps, "note": note}}
def N(l, v, rl, r, say): return {"type": "stat", "say": say, "data": {"label": l, "value": v, "suffix": "", "result_label": rl, "result": r, "result_suffix": ""}}

SERIES = "30 Days 30 Reels"
TOPIC = "Lead Generation Masterclass"

DAYS = [
 {"day": 0, "title": "30 Days 30 Reels", "hook": "Kisi business ko grow karna hai, par bina ads ke leads kahan se laayein?", "scenes": [
   K("30 DAYS", "Bina ads ke business growth", "Is series mein hum tees din, tees chhoti reels mein dekhenge ki lead generation se kisi bhi business ko bina ads ke kaise grow kar sakte hain. Roz ek chhota step."),
   S("WHAT WE WILL LEARN", ["Audience, offer, profile", "DM, WhatsApp, follow-up", "Tracking aur growth ki basics"], "Hum seekhenge audience aur offer, profile aur content, DM aur WhatsApp, follow-up, tracking, aur growth ki basics."),
   M("Ek din mein sab seekh lo", "Roz ek chhota step", "Yeh koi jaadu ya overnight success ki kahani nahi hai. Har reel mein ek concept, ek example, aur ek chhota task hoga.")],
   "task": "Is series ko save karo. Aur comment mein batao ki aap kis business ke liye leads chahte ho."},
 {"day": 1, "title": "Lead kya hota hai?", "hook": "Followers aur leads mein kya fark hai? Zyadatar log yahin confuse ho jaate hain.", "scenes": [
   V("FOLLOWER", ["Aapko follow karta hai", "Interest ka pata nahi"], "LEAD", ["Interest dikhata hai", "Baat karne ko ready"], "Follower woh hai jo aapko follow karta hai. Lead woh hai jo aapke kaam mein interest dikhata hai aur baat karna chahta hai."),
   K("LEAD", "Ek interested insaan", "Yaad rakho, lead sirf ek number nahi hota. Lead ek insaan hota hai jisko aapke kaam se faayda ho sakta hai."),
   S("LEAD KE SIGNS", ["Sawaal poochhta hai", "Details maangta hai", "Reply karta hai"], "Lead ke teen simple signs hote hain. Woh sawaal poochhta hai, details maangta hai, aur aapke message ka reply karta hai.")],
   "task": "Apne DMs aur WhatsApp dekho. Kin paanch logon ne aapke kaam mein interest dikhaya hai? Unke naam likh lo."},
 {"day": 2, "title": "Apni audience chuno", "hook": "Agar aap sabko bechna chahte ho, toh aksar kisi ko bhi sahi se nahi bech paate. Kyun?", "scenes": [
   M("Sab log mere customer hain", "Ek khaas audience chuno", "Zyadatar log sochte hain ki sab unke customer ban sakte hain. Sach yeh hai ki jab audience clear hoti hai, tab message bhi clear hota hai."),
   S("IDEAL CUSTOMER", ["Woh kaun hai?", "Uski problem kya hai?", "Woh kahan milta hai?"], "Apne ideal customer ke baare mein teen sawaal poochho. Woh kaun hai, uski problem kya hai, aur woh online kahan milta hai."),
   K("NICHE", "Chhota aur clear group", "Jaise ghar se kaam karne wali mahilayen, ya chhote dukaandaar. Jitna clear group, utna clear message.")],
   "task": "Ek line mein likho: main kis insaan ki kaunsi problem mein help karta hoon?"},
 {"day": 3, "title": "Offer kaise likhein?", "hook": "Log aapse tabhi baat karenge jab unhe aapki offer samajh aaye. Offer kaise likhein?", "scenes": [
   K("OFFER", "Problem ka simple solution", "Offer ka matlab hai ki aap kis problem ko kaise solve karte ho. Yeh ek line mein samajh aana chahiye."),
   V("WEAK OFFER", ["Hamare paas sab kuch hai", "Mujhse sampark karein"], "CLEAR OFFER", ["Is kaam mein help", "Pehle ek chhoti chat"], "Weak offer bahut general hoti hai. Clear offer mein saaf likha hota hai ki aap kiski, kya help karte ho."),
   S("OFFER FORMULA", ["Kiske liye", "Kaunsi problem", "Kaise help"], "Ek simple formula yaad rakho. Kiske liye, kaunsi problem, aur aap kaise help karte ho.")],
   "task": "Apni offer ek line mein likho aur kisi dost ko dikhao. Poochho, kya yeh ek baar mein samajh aaya?"},
 {"day": 4, "title": "Profile ek dukaan hai", "hook": "Log message karne se pehle aapka profile dekhte hain. Aapka profile kya bolta hai?", "scenes": [
   S("PROFILE CHECK", ["Saaf photo", "Bio mein clear kaam", "Ek simple next step"], "Profile ke teen kaam hote hain. Saaf photo, bio mein clear kaam, aur ek simple next step, jaise DM ya link."),
   M("Fancy bio chahiye", "Clear bio chahiye", "Log sochte hain ki bio stylish honi chahiye. Sach yeh hai ki jo bio samajh aaye, wahi kaam karti hai."),
   K("BIO", "Kaun, kiski help, kaise contact", "Bio mein sirf teen cheezein likho. Aap kaun ho, kiski help karte ho, aur contact kaise karna hai.")],
   "task": "Apna bio update karo aur usme likho ki aap kiski kya help karte ho."},
 {"day": 5, "title": "Lead magnet kya hai?", "hook": "Log aapko apna number kyun denge? Unhe pehle kuch useful chahiye.", "scenes": [
   K("LEAD MAGNET", "Free, useful, chhoti cheez", "Lead magnet ek free aur useful cheez hoti hai jo aap logon ko dete ho, jaise checklist, tip sheet ya ek chhoti call."),
   S("IDEAS", ["Checklist", "Chhoti guide", "Free doubt session"], "Kuch ideas hain. Ek checklist, ek chhoti guide, ya ek free doubt session. Cheez chhoti ho, par kaam ki ho."),
   M("Free matlab kuch bhi", "Free bhi useful ho", "Free cheez bina kaam ki ho toh bharosa kam hota hai. Free cheez ek sachchi problem ko solve kare.")],
   "task": "Ek lead magnet idea likho jo aapki audience ki ek problem solve kare."},
 {"day": 6, "title": "Content ke 3 type", "hook": "Roz kya post karein? Yeh sawaal lagbhag sabko pareshan karta hai.", "scenes": [
   F(["Sikhao", "Bharosa banao", "Offer batao"], "Teeno ka mix rakho", "Content ke teen type hote hain. Sikhaane wala, bharosa banane wala, aur offer wala. Teeno ka mix rakhna zaroori hai."),
   M("Roz sirf offer daalo", "Zyada value, kam pitch", "Roz sirf offer daalne se log door ho jaate hain. Pehle value do, phir offer."),
   S("3 TYPES OF POSTS", ["Tip ya sikhane wali post", "Process ya kahani", "Offer ya CTA"], "Ek tip wali post, ek process ya kahani wali post, aur ek offer wali post. Yeh simple mix kaafi hai.")],
   "task": "Agle teen din ke liye teen post ideas likho, har type ka ek."},
 {"day": 7, "title": "Reel ka hook", "hook": "Reel ke pehle teen second tay karte hain ki log rukte hain ya scroll kar dete hain.", "scenes": [
   V("WEAK HOOK", ["Hello dosto", "Aaj main batata hoon"], "STRONG HOOK", ["Kya aap yeh galti karte ho?", "Leads kyun nahi aate?"], "Weak hook mein kuch naya nahi hota. Strong hook mein ek sawaal ya problem hoti hai jo seedha dhyaan kheenchti hai."),
   S("REEL FORMULA", ["Hook: sawaal ya problem", "Value: ek useful baat", "CTA: ek simple action"], "Reel ka simple formula yaad rakho. Pehle hook, phir ek useful baat, aur end mein ek simple action."),
   K("3 SECONDS", "Pehle teen second sabse zaroori", "Hook ko chhota rakho aur seedha rakho. Pehle hi teen second mein viewer ko batao ki use kya milega.")],
   "task": "Ek reel ke liye teen alag hooks likho aur sabse achha wala chuno."},
 {"day": 8, "title": "CTA kaise likhein?", "hook": "Reel achhi thi par koi DM nahi aaya. Problem CTA mein ho sakti hai.", "scenes": [
   V("WEAK CTA", ["Contact karein", "Mujhse judein"], "CLEAR CTA", ["DM mein GUIDE likho", "Comment mein START likho"], "Weak CTA mein kuch clear nahi hota. Clear CTA mein saaf likha hota hai ki viewer ko kya karna hai."),
   K("CTA", "Ek hi clear action", "CTA ka matlab hai call to action. Ek reel mein sirf ek action maango, bahut saare nahi."),
   S("CTA RULES", ["Ek hi action", "Simple shabd", "Kyun karna hai batao"], "CTA ke teen rules hain. Ek hi action, simple shabd, aur yeh bhi batao ki karne se kya milega.")],
   "task": "Apni agli reel ke liye ek clear CTA likho."},
 {"day": 9, "title": "DM ki basics", "hook": "Koi DM kare aur aap der se reply karo, toh interest thanda pad jaata hai.", "scenes": [
   S("DM RULES", ["Jaldi reply", "Friendly tone", "Ek sawaal"], "DM ke teen rules hain. Jaldi reply, friendly tone, aur har message mein ek hi sawaal."),
   C([["them", "Hi, aapka reel dekha."], ["me", "Thank you! Aap kis kaam ke liye dekh rahe ho?"], ["them", "Mujhe details chahiye."]], "Dekho, jab koi pehla message kare toh pehle shukriya bolo. Phir ek sawaal poochho jisse baat aage badhe."),
   K("SPEED", "Jaldi aur clear reply", "Zaroori nahi ki turant jawab ho. Par jaldi aur clear reply bharosa banata hai.")],
   "task": "Teen saved replies likho: greeting, details poochna, aur thank you."},
 {"day": 10, "title": "Pehla message kaisa ho", "hook": "Pehla message bhejte hi log reply kyun nahi karte?", "scenes": [
   M("Lamba message bhejo", "Chhota aur personal", "Log sochte hain ki lamba message zyada impress karta hai. Sach yeh hai ki chhota aur personal message zyada reply laata hai."),
   S("FIRST MESSAGE", ["Chhota rakho", "Naam use karo", "Ek hi sawaal"], "Pehle message ke teen rules. Chhota rakho, unka naam use karo, aur end mein sirf ek sawaal poochho."),
   C([["me", "Hi Rahul! Aapka post dekha. Kya aap abhi leads par kaam kar rahe ho?"], ["them", "Haan, thoda."], ["me", "Achha! Kis cheez mein dikkat aa rahi hai?"]], "Aisa message dekho. Pehle naam, phir unki baat, aur end mein ek aasaan sawaal.")],
   "task": "Ek first message template likho jo do line se chhota ho."},
 {"day": 11, "title": "Sahi lead kaise pehchane", "hook": "Har lead serious nahi hota. Sahi lead kaise pehchanein?", "scenes": [
   S("3 QUESTIONS", ["Problem kya hai?", "Kab tak chahiye?", "Decision kaun lega?"], "Teen sawaal poochho. Unki problem kya hai, kab tak chahiye, aur decision kaun lega."),
   F(["Sab log", "Interested log", "Serious log"], "Time sahi logon par lagao", "Sab leads par barabar time lagana zaroori nahi. Jo serious lag rahe hain, unpar zyada dhyaan do."),
   K("QUALIFY", "Sahi sawaal, sahi log", "Qualify karne ka matlab hai samajhna ki samne wale ko sach mein aapki help chahiye ya nahi.")],
   "task": "Apne liye teen qualify karne wale sawaal likho."},
 {"day": 12, "title": "WhatsApp Business setup", "hook": "Agar aap personal WhatsApp se hi business karte ho, toh yeh setup kaam aa sakta hai.", "scenes": [
   S("SETUP", ["Business profile", "Greeting message", "Labels"], "WhatsApp Business mein business profile, greeting message, aur labels set karo. Isse chats organised rehti hain."),
   V("PERSONAL CHAT", ["Sab chats mix", "Business info nahi"], "BUSINESS APP", ["Profile aur labels", "Greeting message"], "Personal WhatsApp mein sab chats mix ho jaati hain. Business app mein profile aur labels se kaam saaf rehta hai."),
   K("LABELS", "Naya, Interested, Follow-up", "Labels ka simple use yeh hai. Naya lead, interested lead, aur follow-up wala lead alag alag tag karo.")],
   "task": "WhatsApp Business par apna profile aur ek greeting message set karo."},
 {"day": 13, "title": "WhatsApp status ka use", "hook": "WhatsApp status sirf photos ke liye nahi hai. Yeh roz dikhne ka ek free tareeka hai.", "scenes": [
   S("STATUS MIX", ["Ek useful tip", "Ek chhoti kahani", "Ek simple CTA"], "Status mein teen cheezein daalo. Ek useful tip, ek chhoti kahani, aur ek simple call to action."),
   M("Roz sirf offer daalo", "Pehle value, phir offer", "Roz sirf offer daalne se log status skip karne lagte hain. Pehle value do, phir offer."),
   K("STATUS", "Roz dikhne ka mauka", "Status ka fayda yeh hai ki aapke contacts roz aapko dekhte hain. Isliye wahan kaam ki baat daalo.")],
   "task": "Aaj teen status banao: ek tip, ek kahani, aur ek CTA."},
 {"day": 14, "title": "Follow-up ka system", "hook": "Zyadatar baat pehle message mein nahi banti. Follow-up mein banti hai.", "scenes": [
   S("3 DAY FOLLOW-UP", ["Day 1: simple intro", "Day 2: useful baat", "Day 3: seedha sawaal"], "Pehle din simple intro. Doosre din ek useful baat. Teesre din seedha poochho ki aage badhna hai ya nahi."),
   M("Roz same message bhejo", "Har baar kuch naya do", "Baar baar wahi message bhejna spam lagta hai. Har follow-up mein kuch naya ya kaam ki baat honi chahiye."),
   K("FOLLOW-UP", "Yaad dilana, pareshan karna nahi", "Follow-up ka matlab yaad dilana hai, pareshan karna nahi. Tone hamesha respectful rakho.")],
   "task": "Teen follow-up messages likho, har din ke liye ek."},
 {"day": 15, "title": "Mehnga hai bole toh?", "hook": "Jab koi bole mehnga hai, toh discount dene se pehle kya karein?", "scenes": [
   C([["them", "Thoda mehnga lag raha hai."], ["me", "Samajh sakta hoon. Kisse compare kar rahe ho?"], ["them", "Value samajh nahi aayi."]], "Dekho, kai baar problem price nahi hoti. Problem yeh hoti hai ki value samajh nahi aayi."),
   S("OBJECTION STEPS", ["Dhyaan se suno", "Wajah samjho", "Value batao"], "Teen steps yaad rakho. Dhyaan se suno, wajah samjho, aur phir value saaf samjhao."),
   M("Turant discount do", "Pehle wajah samjho", "Turant discount dene se value kam lagti hai. Pehle samjho ki asli objection kya hai.")],
   "task": "Apne business ki ek common objection likho aur uska jawab tay karo."},
 {"day": 16, "title": "Bharosa kaise banta hai", "hook": "Jab log aapko jaante hi nahi, toh bharosa kaise banta hai?", "scenes": [
   S("TRUST BUILDERS", ["Process dikhao", "Sachchi baat batao", "Regular aao"], "Bharosa teen cheezon se banta hai. Apna process dikhao, sachchi baat batao, aur regular dikhte raho."),
   M("Bade bade dave karo", "Sachchai aur process dikhao", "Bade dave dekhkar log shak karte hain. Sachchi baat aur apna kaam karne ka tareeka zyada bharosa dete hain."),
   K("TRUST", "Dheere dheere banta hai", "Bharosa ek din mein nahi banta. Chhoti chhoti baatein regular dikhane se banta hai.")],
   "task": "Apne kaam ka ek process step status ya post mein dikhao."},
 {"day": 17, "title": "Lead tracking sheet", "hook": "Agar leads ka hisaab nahi rakhoge, toh follow-up bhool jaoge.", "scenes": [
   S("SHEET COLUMNS", ["Naam aur number", "Kahan se aaya", "Status aur next date"], "Ek simple sheet banao. Usme naam aur number, lead kahan se aaya, aur status ke saath next follow-up ki date likho."),
   F(["Naya", "Baat hui", "Follow-up"], "Status badalte raho", "Har lead ka status badalte raho. Naya, baat hui, ya follow-up. Isse kuch miss nahi hota."),
   K("TRACKING", "Jo likha, woh yaad", "Tracking ke liye mehngi software zaroori nahi. Ek simple sheet bhi kaafi hai.")],
   "task": "Ek simple sheet banao aur usme paanch leads daalo."},
 {"day": 18, "title": "Lead kahan se aaya?", "hook": "Kaunsi post ya reel se leads aaye? Agar pata nahi, toh aap andhere mein ho.", "scenes": [
   K("SOURCE", "Lead kahan se aaya", "Source ka matlab hai ki lead aap tak kahan se pahuncha, reel se, status se, ya kisi referral se."),
   S("COMMON SOURCES", ["Reel ya post", "WhatsApp status", "Referral"], "Teen common sources hain. Reel ya post, WhatsApp status, aur referral. Har lead ke saamne source likho."),
   M("Sab kuch try karte raho", "Jo chal raha hai woh dekho", "Bina data ke sab kuch try karna thakaane wala hota hai. Dekho kaunsa source kaam kar raha hai, aur usi par zyada dhyaan do.")],
   "task": "Apne paanch leads ke saamne likho ki woh kahan se aaye."},
 {"day": 19, "title": "Referral kaise maangein", "hook": "Kai baar sabse achhe leads purane contacts se hi aate hain.", "scenes": [
   C([["me", "Aapko meri service pasand aayi, thank you!"], ["me", "Agar koi aur ise use kar sake, toh kya aap introduce karwa sakte hain?"], ["them", "Haan, zaroor."]], "Aise politely poochho. Pehle shukriya bolo, phir aaram se poochho ki kya woh kisi ko introduce karwa sakte hain."),
   S("REFERRAL ASK", ["Thank you bolo", "Seedha aur politely poochho", "Aasaan banao"], "Teen steps. Thank you bolo, seedha lekin politely poochho, aur introduce karna aasaan banao."),
   K("REFERRAL", "Bharosa pehle se maujood", "Referral ka fayda yeh hai ki bharosa pehle se bana hota hai. Par kabhi zabardasti mat karo.")],
   "task": "Do purane contacts ko politely poochho ki kya woh kisi ko refer kar sakte hain."},
 {"day": 20, "title": "Groups mein kaise baat karein", "hook": "Groups mein jaana aasaan hai. Wahan sahi tareeke se baat karna zaroori hai.", "scenes": [
   M("Har group mein offer daalo", "Pehle value do", "Har group mein offer daalne se log block kar dete hain. Pehle value do, phir baat shuru karo."),
   S("GROUP PLAYBOOK", ["Group ke rules padho", "Madad karo", "Interested ko personal DM"], "Teen steps. Group ke rules padho, logon ki madad karo, aur jo interested ho unhe personally message karo."),
   K("VALUE FIRST", "Pehle help, phir baat", "Jab aap madad karte ho, log aapko yaad rakhte hain. Offer baad mein aaram se aati hai.")],
   "task": "Ek group mein ek useful tip share karo, bina offer ke."},
 {"day": 21, "title": "Link in bio ka sahi use", "hook": "Reel dekhke jo interested hua, woh agla kadam kya le? Agar rasta nahi hai toh woh chala jayega.", "scenes": [
   S("NEXT STEP PATH", ["Reel dekhi", "Bio mein link", "WhatsApp ya DM"], "Ek simple path banao. Reel dekhi, bio mein link dekha, aur seedha WhatsApp ya DM par baat shuru hui."),
   V("CONFUSING", ["Bahut saare links", "Pata nahi kya karein"], "CLEAR", ["Ek link", "Ek action"], "Bahut saare links confuse karte hain. Ek link aur ek action zyada clear hota hai."),
   K("ONE LINK", "Ek link, ek kaam", "Link ka ek hi kaam rakho. Ya WhatsApp chat, ya form, bas ek.")],
   "task": "Bio mein ek hi link rakho jo seedha baat shuru karwaye."},
 {"day": 22, "title": "Chhota lead form", "hook": "Lead form chhota ho toh zyada log bharte hain. Kitna chhota?", "scenes": [
   S("FORM FIELDS", ["Naam", "Phone number", "Ek sawaal: kya chahiye?"], "Form mein sirf teen cheezein rakho. Naam, phone number, aur ek sawaal ki unhe kya chahiye."),
   M("Lamba form, zyada jaankari", "Chhota form, zyada log", "Lamba form dekhkar log chhod dete hain. Baaki jaankari baat-cheet mein pooch sakte ho."),
   K("FORM", "Sirf zaroori jaankari", "Form ka kaam sirf baat shuru karwana hai. Poori kundli poochna nahi.")],
   "task": "Ek teen-field form ka draft likho."},
 {"day": 23, "title": "Google Maps se local leads", "hook": "Log apne shehar mein near me search karte hain. Kya aapka business wahan dikhta hai?", "scenes": [
   S("MAPS PROFILE", ["Sahi naam aur category", "Phone aur timing", "Photos aur reviews"], "Google Maps profile mein teen cheezein poori rakho. Sahi naam aur category, phone aur timing, aur photos ke saath asli reviews."),
   M("Sirf social media kaafi hai", "Search mein bhi dikho", "Bahut log pehle Google par search karte hain. Agar wahan aap nahi dikhte, toh ek mauka haath se nikal jaata hai."),
   K("LOCAL SEARCH", "Log pehle search karte hain", "Local search ka matlab hai jab koi apne shehar mein kisi service ko dhoondta hai. Yahan sahi details bharosa banati hain.")],
   "task": "Kisi ek local business ka naam Google Maps par search karo aur dekho ki details poori hain ya nahi."},
 {"day": 24, "title": "Business ka audit", "hook": "Kisi business ke saath kaam shuru karne se pehle sabse pehle kya dekhna chahiye?", "scenes": [
   S("QUICK AUDIT", ["Profile aur offer", "Leads kahan se aate hain", "Follow-up kaisa hai"], "Ek chhota audit teen cheezein dekhta hai. Profile aur offer, leads kahan se aate hain, aur follow-up kaisa hota hai."),
   V("ANDAZA", ["Bina dekhe plan", "Galat jagah mehnat"], "AUDIT", ["Pehle haal dekho", "Phir chhota plan"], "Bina dekhe plan banana andaaza hota hai. Audit se pata chalta hai ki mehnat kahan lagani hai."),
   K("AUDIT", "Pehle samjho, phir sudhaaro", "Audit ka matlab hai business ki abhi ki sthiti dekhna. Isse aap sahi jagah se shuruat karte ho.")],
   "task": "Kisi ek business ka teen point ka audit likho: profile, offer, aur follow-up."},
 {"day": 25, "title": "Proof aur case study", "hook": "Naye log kaam par bharosa kab karte hain? Jab unhe asli proof dikhta hai.", "scenes": [
   S("PROOF TYPES", ["Customer ka feedback", "Kaam ka process", "Asli before aur after"], "Proof teen tarah ka ho sakta hai. Customer ka feedback, aapke kaam ka process, aur asli before aur after."),
   M("Bade bade claims", "Sach aur chhota proof", "Bade claims se log shak karte hain. Chhota aur sachcha proof zyada bharosa banata hai."),
   K("CASE STUDY", "Kya kiya, kya hua", "Case study mein sirf itna likho ki problem kya thi, aapne kya kiya, aur kya badla. Sab kuch sach hona chahiye.")],
   "task": "Apne kisi asli kaam ka chhota summary likho: problem, kaam, aur result."},
 {"day": 26, "title": "Business owner se baat", "hook": "Business owner se pehli meeting mein kya poochna chahiye?", "scenes": [
   S("MEETING QUESTIONS", ["Kaun sa customer chahiye", "Abhi leads kaise aate hain", "Aapko kya result chahiye"], "Pehli meeting mein teen sawaal poochho. Kaun sa customer chahiye, abhi leads kaise aate hain, aur owner ko kya result chahiye."),
   V("PITCH ONLY", ["Sirf apni baat", "Zaroorat nahi suni"], "LISTEN FIRST", ["Pehle sawaal", "Phir simple plan"], "Sirf apni baat karne se owner ki zaroorat chhoot jaati hai. Pehle suno, phir ek simple plan batao."),
   K("LISTEN", "Pehle suno, phir suggest karo", "Achha lead generation expert pehle samajhta hai. Phir hi woh sahi tareeka suggest karta hai.")],
   "task": "Business owner ke liye paanch sawaalon ki list banao."},
 {"day": 27, "title": "Numbers samjho", "hook": "Leads aa rahe hain, par kya woh sahi kharch par aa rahe hain? Numbers batate hain.", "scenes": [
   N("Example kharch", 1000, "Example leads", 10, "Example math: agar kharch hazaar hai aur das leads aaye, toh ek lead ka kharch sau hua. Isse cost per lead kehte hain."),
   S("KEY NUMBERS", ["Kharch", "Leads ki sankhya", "Cost per lead"], "Teen numbers yaad rakho. Kharch, leads ki sankhya, aur cost per lead, yaani kharch ko leads se bhaag do."),
   K("CPL", "Kharch bhaag leads", "Sirf cost nahi, lead ki quality bhi dekho. Sasta lead agar serious na ho toh kaam ka nahi.")],
   "task": "Kisi ek mahine ka kharch aur leads likhkar cost per lead nikalo."},
 {"day": 28, "title": "Lead se customer tak", "hook": "Lead mil gaya, par customer nahi bana. Aisa kyun hota hai?", "scenes": [
   F(["Lead", "Baat-cheet", "Customer"], "Follow-up aur clarity zaroori", "Lead se customer banne ka safar baat-cheet aur follow-up se hokar guzarta hai. Beech mein ruk gaye toh baat adhuri rehti hai."),
   S("WHY LEADS DROP", ["Der se reply", "Offer unclear", "Follow-up nahi"], "Leads aksar teen wajah se girte hain. Der se reply, unclear offer, aur follow-up na karna."),
   K("CONVERSION", "Lead se customer ka safar", "Conversion ka matlab hai ki lead ne aapse kuch liya ya kaam shuru kiya. Isme time aur bharosa lagta hai.")],
   "task": "Apne paanch purane leads ko ek friendly follow-up bhejo."},
 {"day": 29, "title": "Weekly review", "hook": "Hafte ke end mein agar aap review nahi karte, toh aap seekhte nahi.", "scenes": [
   S("WEEKLY REVIEW", ["Kya chala", "Kya nahi chala", "Agle hafte kya badlein"], "Har hafte teen sawaal poochho. Kya chala, kya nahi chala, aur agle hafte kya badalna hai."),
   M("Bas kaam karte raho", "Kaam aur review dono", "Sirf kaam karte rehne se seekhna mushkil hota hai. Thoda review seekhne ko tez karta hai."),
   K("REVIEW", "Chhoti si weekly aadat", "Review ke liye das minute kaafi hain. Bas apni sheet kholo aur teen sawaal ke jawab likho.")],
   "task": "Aaj ka weekly review likho: ek cheez jo chali aur ek jo nahi chali."},
 {"day": 30, "title": "30 din ka recap", "hook": "Tees din ho gaye. Ab sab kuch ek jagah dekhte hain.", "scenes": [
   S("30 DAY RECAP", ["Audience, offer, profile", "Content, DM, follow-up", "Tracking aur growth basics"], "Humne seekha audience, offer aur profile. Phir content, DM aur follow-up. Aur end mein tracking aur growth ki basics."),
   K("CONSISTENCY", "Roz ka chhota kaam", "Lead generation ek din ka kaam nahi hai. Roz ka chhota kaam aur regular review hi aage le jaate hain."),
   M("Ek din mein sab ho jayega", "Roz ek chhota step", "Koi shortcut ya jaadu nahi hota. Sachchi mehnat, saaf message, aur samajhdaari se chalna hi tareeka hai.")],
   "task": "Agle tees din ka plan likho: har din ka ek chhota kaam."},
]
HANDLE_TAGS = ["#LeadGeneration", "#BusinessGrowth", "#LocalBusiness", "#SalesTips", "#LeadGenerationTips"]
KEYWORDS = "Lead Generation, Lead Generation Without Ads, Business Growth, Local Business Growth, Sales Tips, WhatsApp Marketing, Follow Up, Lead Tracking, Instagram Marketing, Learn Lead Generation"
