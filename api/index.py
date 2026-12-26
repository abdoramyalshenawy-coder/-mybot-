import os, json, requests, random, string, re
from http.server import BaseHTTPRequestHandler

TOKEN = os.environ.get("BOT_TOKEN")
CHANNEL = "@abdo13136"
API = f"https://api.telegram.org/bot{TOKEN}"
ADMIN_ID = 8263914328
ADMIN_USER = "@ABDOMOTAWER"
PAY_NUMBER = "01041446716"
PAY_NAME = "Ahmed"
PAY_NUMBERS = {"vodafone": "01041446716", "orange": "01041446716", "etisalat": "01041446716", "we": "01041446716"}
BANNED = set()
ACCEPTED = set([ADMIN_ID])
USER_LANG = {}
USER_STATE = {}
PENDING = {}
LIVE_LANG = {}
PROT_PROGRESS = {}
ACTIVATED = {}

def is_activated(uid, key=None):
    if uid == ADMIN_ID:
        return True
    if key is None:
        return uid in ACTIVATED and len(ACTIVATED.get(uid, set())) > 0
    s = ACTIVATED.get(uid, set())
    return key in s or "prot_all" in s
def add_activation(uid, key):
    if uid not in ACTIVATED:
        ACTIVATED[uid] = set()
    ACTIVATED[uid].add(key)

PRICES = {"daily": 10, "lessons": 100, "prot_phone": 200, "prot_social": 200, "prot_link": 70, "prot_py": 100, "prot_all": 500, "prot_pes": 40, "prot_pubg": 40, "uc60": 60, "uc325": 275, "uc660": 560, "uc1800": 1370, "uc3850": 2730, "uc8100": 5375, "season50": 335, "season100": 670}
NAMES_AR = {"daily": "🛠️ الأدوات", "lessons": "📚 الدروس", "prot_phone": "🔒 حماية الهاتف", "prot_social": "🛡️ حماية السوشيال", "prot_link": "🔍 كاشف الروابط", "prot_py": "🐍 بايثون", "prot_all": "🔥 اشتراك شامل", "prot_pes": "⚽ حماية بيس", "prot_pubg": "🎮 حماية بابجي", "uc60": "🎮 60 شدة", "uc325": "🎮 325 شدة", "uc660": "🎮 660 شدة", "uc1800": "🎮 1800 شدة", "uc3850": "🎮 3850 شدة", "uc8100": "🎮 8100 شدة", "season50": "🎮 سيزون LV1-50", "season100": "🎮 سيزون LV1-100"}
NAMES_EN = {"daily": "🛠️ Tools", "lessons": "📚 Lessons", "prot_phone": "🔒 Phone", "prot_social": "🛡️ Social", "prot_link": "🔍 Link", "prot_py": "🐍 Python", "prot_all": "🔥 Full Subscription", "prot_pes": "⚽ PES", "prot_pubg": "🎮 PUBG", "uc60": "🎮 60 UC", "uc325": "🎮 325 UC", "uc660": "🎮 660 UC", "uc1800": "🎮 1800 UC", "uc3850": "🎮 3850 UC", "uc8100": "🎮 8100 UC", "season50": "🎮 Season LV1-50", "season100": "🎮 Season LV1-100"}
JOKES_AR = ["😂 مرة واحد محشش راح للدكتور قاله بنسى كتير، قاله من امتى؟ قاله من امتى ايه؟", "😂 مرة واحد بخيل ابنه قاله عايز 10 جنيه، قاله ليه 5؟ خد جنيه وخلاص!"]
JOKES_EN = ["😂 Why did the programmer quit? He didn't get arrays!", "😂 What do you call a fish without eyes? A fsh!"]
PROT_STEPS_AR = {
 "prot_phone": ["🔒 خطوة 1: اقفل الشاشة ببصمة + رقم سري قوي\nعملتها؟ دوس اللي بعدها", "🔒 خطوة 2: شغل 'العثور على هاتفي'", "🔒 خطوة 3: امسح أي تطبيق غريب", "🔒 خطوة 4: متدوسش على أي لينك غريب", "🔒 خطوة 5: حدث الموبايل لآخر تحديث"],
 "prot_social": ["🛡️ خطوة 1: غير كلمة السر لواحدة قوية", "🛡️ خطوة 2: شغل التحقق بخطوتين", "🛡️ خطوة 3: اربط الحساب برقمك + ايميلك", "🛡️ خطوة 4: اخرج أي جهاز غريب", "🛡️ خطوة 5: متبعتش كود التحقق لأي حد"],
 "prot_pes": ["⚽ خطوة 1: اربط حساب كونامي + جوجل + ايميل", "⚽ خطوة 2: شغل التحقق بخطوتين", "⚽ خطوة 3: غير الباسورد", "⚽ خطوة 4: متديش حسابك لحد"],
 "prot_pubg": ["🎮 خطوة 1: اربط الحساب بالفيس + تويتر + رقمك + ايميلك", "🎮 خطوة 2: شغل التحقق بخطوتين", "🎮 خطوة 3: غير الباسورد", "🎮 خطوة 4: متديش حسابك لحد"],
 "prot_link": ["🔍 خطوة 1: أي لينك يجيلك ابعته للبوت الأول", "🔍 خطوة 2: لو البوت قالك مشكوك فيه متدوسش عليه", "🔍 خطوة 3: متدخلش بياناتك في أي موقع غريب"],
 "prot_py": ["🐍 خطوة 1: اتفرج على درس بايثون 1", "🐍 خطوة 2: جرب تكتب print بنفسك", "🐍 خطوة 3: اتفرج على درس المتغيرات وطبقه"],
}
PROT_STEPS_EN = {
 "prot_phone": ["🔒 Step 1: Lock with fingerprint + PIN", "🔒 Step 2: Turn on Find My Phone", "🔒 Step 3: Delete strange apps", "🔒 Step 4: Don't click strange links", "🔒 Step 5: Update phone"],
 "prot_social": ["🛡️ Step 1: Change password", "🛡️ Step 2: Turn on Two Factor", "🛡️ Step 3: Link phone + email", "🛡️ Step 4: Remove strange devices", "🛡️ Step 5: Never send code"],
 "prot_pes": ["⚽ Step 1: Link Konami + Google + Email", "⚽ Step 2: Two Factor", "⚽ Step 3: Change password", "⚽ Step 4: Don't share"],
 "prot_pubg": ["🎮 Step 1: Link Facebook + Twitter + Phone + Email", "🎮 Step 2: Two Factor", "🎮 Step 3: Change password", "🎮 Step 4: Don't share"],
 "prot_link": ["🔍 Step 1: Send link to bot first", "🔍 Step 2: If suspicious don't click", "🔍 Step 3: Don't enter data in strange sites"],
 "prot_py": ["🐍 Step 1: Watch Python 1", "🐍 Step 2: Try print", "🐍 Step 3: Watch variables"],
}
def build_lessons():
    ar={}; en={}
    topics_ar=["يعني ايه برمجة؟","المتغيرات","الشروط if","يعني ايه حماية؟","كلمة سر قوية","الواي فاي والحماية","الروابط الملغومة","التحقق بخطوتين","الفيسبوك والحماية","الواتساب والحماية","بايثون من الصفر","الحلقات Loops","الدوال Functions","القوائم Lists","الاختراق الأخلاقي","حماية حسابك","التصيد الاحتيالي","كلمة سر لكل حساب","التشفير","الشبكات"]
    topics_en=["What is Programming?","Variables","If Conditions","What is Protection?","Strong Password","WiFi Protection","Malicious Links","Two Factor Auth","Facebook Protection","WhatsApp Protection","Python From Zero","Loops","Functions","Lists","Ethical Hacking","Protect Your Account","Phishing","Password For Each Account","Encryption","Networks"]
    v_ar=["https://www.youtube.com/watch?v=rfscVS0vtbw","https://www.youtube.com/watch?v=YxLjf26vVFo"]
    v_en=["https://www.youtube.com/watch?v=rfscVS0vtbw","https://www.youtube.com/watch?v=3Kq1MIfTWCE"]
    for i in range(1,101):
        ar[f"l{i}"]=f"📚 الدرس {i} - {topics_ar[(i-1)%len(topics_ar)]}\n\nشرح كامل للدرس {i}.\n\n🎥 فيديو {i} بالعربي:\n{v_ar[i%len(v_ar)]}"
        en[f"l{i}"]=f"📚 Lesson {i} - {topics_en[(i-1)%len(topics_en)]}\n\nFull explanation for lesson {i}.\n\n🎥 Video {i} in English:\n{v_en[i%len(v_en)]}"
    return {"ar":ar,"en":en}
LESSONS=build_lessons()
LANG_KB={"inline_keyboard":[[{"text":"🇪🇬 عربي","callback_data":"lang_ar"},{"text":"🇺🇸 English","callback_data":"lang_en"}]]}
def disclaimer_kb(lang):
    return {"inline_keyboard":[[{"text":"✅ I Agree","callback_data":"accept"},{"text":"❌ I Refuse","callback_data":"reject"}]]} if lang=="en" else {"inline_keyboard":[[{"text":"✅ موافق","callback_data":"accept"},{"text":"❌ مش موافق","callback_data":"reject"}]]}
def main_kb(lang, chat_id=None):
    def p(a,b,key): return a if (chat_id and is_activated(chat_id,key)) else b
    if lang=="en":
        return {"inline_keyboard":[[{"text":p("📚 Lessons","📚 Lessons - 100 EGP","lessons"),"callback_data":"lessons"},{"text":p("🛠️ Tools","🛠️ Tools - 10 EGP","daily"),"callback_data":"daily"}],[{"text":p("🔒 Phone","🔒 Phone - 200 EGP","prot_phone"),"callback_data":"prot_phone"},{"text":p("🛡️ Social","🛡️ Social - 200 EGP","prot_social"),"callback_data":"prot_social"}],[{"text":p("🔍 Link","🔍 Link - 70 EGP","prot_link"),"callback_data":"prot_link"},{"text":p("🐍 Python","🐍 Python - 100 EGP","prot_py"),"callback_data":"prot_py"}],[{"text":p("🔥 Full Subscription","🔥 Full - 500 EGP","prot_all"),"callback_data":"prot_all"}],[{"text":p("⚽ PES","⚽ PES - 40 EGP","prot_pes"),"callback_data":"prot_pes"},{"text":p("🎮 PUBG Prot","🎮 PUBG Prot - 40 EGP","prot_pubg"),"callback_data":"prot_pubg"}],[{"text":"🎮 PUBG UC Charging","callback_data":"pubg_charge"}],[{"text":"💳 Payment","callback_data":"payment"},{"text":"📢 Channel","url":"https://t.me/abdo13136"}]]}
    return {"inline_keyboard":[[{"text":p("📚 الدروس","📚 الدروس - 100 ج","lessons"),"callback_data":"lessons"},{"text":p("🛠️ الأدوات","🛠️ الأدوات - 10 ج","daily"),"callback_data":"daily"}],[{"text":p("🔒 حماية هاتف","🔒 حماية هاتف - 200 ج","prot_phone"),"callback_data":"prot_phone"},{"text":p("🛡️ حماية سوشيال","🛡️ حماية سوشيال - 200 ج","prot_social"),"callback_data":"prot_social"}],[{"text":p("🔍 كاشف روابط","🔍 كاشف روابط - 70 ج","prot_link"),"callback_data":"prot_link"},{"text":p("🐍 بايثون","🐍 بايثون - 100 ج","prot_py"),"callback_data":"prot_py"}],[{"text":p("🔥 اشتراك شامل","🔥 اشتراك شامل - 500 ج","prot_all"),"callback_data":"prot_all"}],[{"text":p("⚽ حماية بيس","⚽ حماية بيس - 40 ج","prot_pes"),"callback_data":"prot_pes"},{"text":p("🎮 حماية بابجي","🎮 حماية بابجي - 40 ج","prot_pubg"),"callback_data":"prot_pubg"}],[{"text":"🎮 شحن بابجي","callback_data":"pubg_charge"}],[{"text":"💳 طرق الدفع","callback_data":"payment"},{"text":"📢 قناتنا","url":"https://t.me/abdo13136"}]]}
def pubg_kb(lang):
    if lang=="en":
        return {"inline_keyboard":[[{"text":"60 UC - 60 EGP","callback_data":"uc60"},{"text":"325 UC - 275 EGP","callback_data":"uc325"}],[{"text":"660 UC - 560 EGP","callback_data":"uc660"},{"text":"1800 UC - 1370 EGP","callback_data":"uc1800"}],[{"text":"3850 UC - 2730 EGP","callback_data":"uc3850"},{"text":"8100 UC - 5375 EGP","callback_data":"uc8100"}],[{"text":"Season LV1-50 - 335 EGP","callback_data":"season50"},{"text":"Season LV1-100 - 670 EGP","callback_data":"season100"}],[{"text":"🔙 Back","callback_data":"menu"}]]}
    return {"inline_keyboard":[[{"text":"60 شدة - 60 ج","callback_data":"uc60"},{"text":"325 شدة - 275 ج","callback_data":"uc325"}],[{"text":"660 شدة - 560 ج","callback_data":"uc660"},{"text":"1800 شدة - 1370 ج","callback_data":"uc1800"}],[{"text":"3850 شدة - 2730 ج","callback_data":"uc3850"},{"text":"8100 شدة - 5375 ج","callback_data":"uc8100"}],[{"text":"سيزون LV1-50 - 335 ج","callback_data":"season50"},{"text":"سيزون LV1-100 - 670 ج","callback_data":"season100"}],[{"text":"🔙 رجوع","callback_data":"menu"}]]}
def back_kb(lang):
    return {"inline_keyboard":[[{"text":"🔙 Back" if lang=="en" else "🔙 رجوع","callback_data":"menu"}]]}
def pay_kb(lang, key):
    if lang=="en":
        return {"inline_keyboard":[[{"text":"🟥 Vodafone Cash","callback_data":f"paynet_{key}_vodafone"}],[{"text":"🟧 Orange Cash","callback_data":f"paynet_{key}_orange"}],[{"text":"🟩 Etisalat Cash","callback_data":f"paynet_{key}_etisalat"}],[{"text":"🟪 WE Pay","callback_data":f"paynet_{key}_we"}],[{"text":"🔙 Back","callback_data":"menu"}]]}
    return {"inline_keyboard":[[{"text":"🟥 فودافون كاش","callback_data":f"paynet_{key}_vodafone"}],[{"text":"🟧 أورانج كاش","callback_data":f"paynet_{key}_orange"}],[{"text":"🟩 اتصالات كاش","callback_data":f"paynet_{key}_etisalat"}],[{"text":"🟪 وي باي","callback_data":f"paynet_{key}_we"}],[{"text":"🔙 رجوع","callback_data":"menu"}]]}
def pay_text(lang, key):
    name=NAMES_EN[key] if lang=="en" else NAMES_AR[key]; price=PRICES[key]
    if lang=="en":
        return f"{name}\n\n💰 Price: {price} EGP\n\nChoose your network 👇"
    return f"{name}\n\n💰 السعر: {price} ج\n\nاختار شبكتك 👇\nهيديك الكود تنسخه وتلصقه في الاتصال وتدوس اتصال.\n\nID: "
def daily_kb(lang):
    if lang=="en":
        return {"inline_keyboard":[[{"text":"🔐 Password","callback_data":"gen_pass"},{"text":"📝 Text Counter","callback_data":"count"}],[{"text":"🔁 Repeat","callback_data":"repeat"},{"text":"🔗 Short Link","callback_data":"short"}],[{"text":"🌐 Translate","callback_data":"translate"},{"text":"😂 Joke","callback_data":"joke"}],[{"text":"🆔 My ID","callback_data":"myid"},{"text":"🖼️ Link to QR","callback_data":"qr"}],[{"text":"📥 Extract Video","callback_data":"download"},{"text":"🎵 Video to Audio","callback_data":"toaudio"}],[{"text":"🗣️ Live Translate 2 People","callback_data":"live"}],[{"text":"🔍 Check Link","callback_data":"checklink"},{"text":"🧮 Calculator","callback_data":"calc"}],[{"text":"🔙 Back","callback_data":"menu"}]]}
    return {"inline_keyboard":[[{"text":"🔐 كلمة سر","callback_data":"gen_pass"},{"text":"📝 عداد النصوص","callback_data":"count"}],[{"text":"🔁 تكرار النص","callback_data":"repeat"},{"text":"🔗 اختصار روابط","callback_data":"short"}],[{"text":"🌐 ترجمة","callback_data":"translate"},{"text":"😂 نكتة","callback_data":"joke"}],[{"text":"🆔 ID بتاعي","callback_data":"myid"},{"text":"🖼️ رابط لصورة QR","callback_data":"qr"}],[{"text":"📥 استخراج فيديو","callback_data":"download"},{"text":"🎵 فيديو لصوت","callback_data":"toaudio"}],[{"text":"🗣️ ترجمة مباشرة لشخصين","callback_data":"live"}],[{"text":"🔍 فحص الرابط","callback_data":"checklink"},{"text":"🧮 آلة حاسبة","callback_data":"calc"}],[{"text":"🔙 رجوع","callback_data":"menu"}]]}
def live_kb(lang):
    return {"inline_keyboard":[[{"text":"🇪🇬 أنا عربي - هو انجليزي","callback_data":"live_ar_en"},{"text":"🇺🇸 أنا انجليزي - هو عربي","callback_data":"live_en_ar"}],[{"text":"🇪🇬 أنا عربي - هو فرنسي","callback_data":"live_ar_fr"},{"text":"🇫🇷 أنا فرنسي - هو عربي","callback_data":"live_fr_ar"}],[{"text":"🛑 قفل الترجمة المباشرة","callback_data":"live_off"},{"text":"🔙 رجوع","callback_data":"menu"}]]}
def lessons_kb(lang, page=1):
    start=(page-1)*10+1; end=min(page*10,100); rows=[]; i=start
    while i<=end:
        row=[{"text":f"الدرس {i}" if lang=="ar" else f"Lesson {i}","callback_data":f"l{i}"}]
        if i+1<=end:
            row.append({"text":f"الدرس {i+1}" if lang=="ar" else f"Lesson {i+1}","callback_data":f"l{i+1}"})
        rows.append(row); i+=2
    nav=[]
    if page>1: nav.append({"text":"⬅️ اللي قبل","callback_data":f"lessons_page_{page-1}"})
    if end<100: nav.append({"text":"اللي بعد ➡️","callback_data":f"lessons_page_{page+1}"})
    if nav: rows.append(nav)
    rows.append([{"text":"🔙 رجوع" if lang=="ar" else "🔙 Back","callback_data":"menu"}])
    return {"inline_keyboard":rows}
def prot_steps_kb(lang, key, idx, total):
    if idx < total-1:
        return {"inline_keyboard":[[{"text":"✅ عملتها - اللي بعدها ➡️" if lang=="ar" else "✅ Done - Next ➡️","callback_data":f"prot_next_{key}_{idx+1}"}],[{"text":"🔙 رجوع","callback_data":"menu"}]]}
    return {"inline_keyboard":[[{"text":"✅ تم - خلصت كل الخطوات" if lang=="ar" else "✅ Done - Finished","callback_data":f"prot_done_{key}"}],[{"text":"🔙 رجوع","callback_data":"menu"}]]}
DISCLAIMER_AR=f"⚠️ تحذير مهم - اقراه كويس:\n\nالبوت ده للحماية والاختراق الأخلاقي فقط، مش للأذى، وللخير بس.\n\nأي بنت هي أختك أو أمك أو مراتك أو بنتك،\nفاللي مترضيهوش على بنات الناس، مترضيهوش على أختك أو مراتك أو بنتك،\nفمتعملش حاجة حرام.\n\nأي استخدام في الشر حرام ومخالف للقانون، وانت اللي هتتحاسب عليه.\n\nالمطور بريء من أي مشكلة تحصل بسبب حد استخدم الطريق غلط، المطور مالوش دعوة بيه.\n\nانت موافق ان البتاع يشتغل ولا مش موافق؟\n\nالأدمن: {ADMIN_USER}"
DISCLAIMER_EN=f"⚠️ Warning:\n\nThis bot is for protection and ethical hacking only, for good only.\n\nAny girl is your sister, mother, wife, or daughter.\nWhat you don't accept for other girls, don't accept for your sister, wife, or daughter.\nSo don't do anything haram.\n\nAny misuse is illegal and you are responsible. Developer is innocent.\n\nDo you agree?\n\nAdmin: {ADMIN_USER}"
def talk_amaya(text):
    t=text.lower()
    if "ازيك" in t or "عامل ايه" in t or "اخبارك" in t or "يا بوت" in t: return "نعم يا معلم 😎\nانا معاك، عايز تعدل ايه النهارده؟\nابعت /helpadmin عشان تشوف الأوامر."
    if "شكرا" in t or "تسلم" in t: return "حبيبي يا عبده، ده واجبي ❤️\nعايز تعمل حاجة تانية؟"
    if "سعر" in t or "فلوس" in t: return "عايز تعدل سعر ايه يا معلم؟\nاكتب كده:\nعدل سعر حماية الهاتف لـ 200"
    if "حظر" in t or "بان" in t: return "عايز تحظر مين؟ ابعتلي كده:\nاحظر 123456"
    if "فعل" in t: return "عايز تفعل مين؟ ابعتلي كده:\nفعل 123456\nأو: ضيف صاحبي 123456 من غير فلوس"
    if "شحن" in t or "بابجي" in t: return "شحن بابجي شغال تمام يا معلم 🎮"
    if "سلام" in t or "باي" in t: return "سلام يا معلم، خلي بالك من نفسك 👋"
    return "تمام يا معلم، فهمتك 👍\n\nعايزني اعمل ايه بالظبط؟\nابعت /helpadmin"
def amaya_edit(chat_id, text):
    t=text.lower().strip()
    if ("ضيف" in t and "صاحبي" in t) or ("من غير" in t and "فلوس" in t) or ("من غير" in t and "دفع" in t):
        nums=re.findall(r'\d+', t)
        if nums:
            uid=int(nums[0]); add_activation(uid,"prot_all"); ACCEPTED.add(uid)
            requests.post(f"{API}/sendMessage", json={"chat_id":uid,"text":"تمام يا معلم، صاحبك فعلك حسابك من غير فلوس ✅ يلا انطلق","reply_markup":main_kb(USER_LANG.get(uid,"ar"),uid)})
            return f"حاضر يا معلم ✅\nفعلت صاحبك {uid} من غير فلوس"
        return "حاضر، ابعتلي ID صاحبك كده:\nضيف صاحبي 123456 من غير فلوس"
    if "غير" in t and "قناة" in t:
        m=re.search(r'@\w+', text)
        if m:
            globals()["CHANNEL"]=m.group(0)
            return f"حاضر يا معلم ✅\nغيرت القناة لـ {globals()['CHANNEL']}"
        return "حاضر، ابعت القناة كده:\nغير القناة لـ @القناة"
    if ("عدل" in t or "غير" in t) and ("سعر" in t or "جنيه" in t):
        nums=re.findall(r'\d+', t)
        if not nums: return "حاضر يا معلم، بس قولي السعر كام؟\nمثال: عدل سعر حماية الهاتف لـ 200"
        price=int(nums[-1]); key=None
        if "هاتف" in t: key="prot_phone"
        elif "سوشيال" in t: key="prot_social"
        elif "روابط" in t or "رابط" in t: key="prot_link"
        elif "بايثون" in t: key="prot_py"
        elif "دروس" in t or "درس" in t: key="lessons"
        elif "ادوات" in t or "أدوات" in t: key="daily"
        elif "شامل" in t or "كاملة" in t or "بوت كله" in t: key="prot_all"
        elif "بيس" in t: key="prot_pes"
        elif "بابجي" in t and "حماية" in t: key="prot_pubg"
        elif "60" in t: key="uc60"
        elif "325" in t: key="uc325"
        elif "660" in t: key="uc660"
        elif "1800" in t: key="uc1800"
        elif "3850" in t: key="uc3850"
        elif "8100" in t: key="uc8100"
        elif "سيزون" in t and "50" in t: key="season50"
        elif "سيزون" in t and "100" in t: key="season100"
        if key:
            PRICES[key]=price; return f"حاضر يا معلم ✅\nعدلت سعر {NAMES_AR.get(key,key)} لـ {price} ج"
        return "حاضر، عدل سعر ايه؟ قولي: عدل سعر حماية الهاتف لـ 200"
    if "رقم" in t and "اورنج" in t:
        nums=re.findall(r'01\d+', t)
        if nums: PAY_NUMBERS["orange"]=nums[0]; return f"حاضر يا معلم ✅\nغيرت رقم أورانج لـ {nums[0]}"
        return "حاضر، ابعت الرقم كده:\nغير رقم أورانج لـ 01200000000"
    if "رقم" in t and "اتصالات" in t:
        nums=re.findall(r'01\d+', t)
        if nums: PAY_NUMBERS["etisalat"]=nums[0]; return f"حاضر يا معلم ✅\nغيرت رقم اتصالات لـ {nums[0]}"
        return "حاضر، ابعت الرقم كده:\nغير رقم اتصالات لـ 01100000000"
    if "رقم" in t and ("وي" in t or " we" in t):
        nums=re.findall(r'01\d+', t)
        if nums: PAY_NUMBERS["we"]=nums[0]; return f"حاضر يا معلم ✅\nغيرت رقم وي لـ {nums[0]}"
        return "حاضر، ابعت الرقم كده:\nغير رقم وي لـ 01500000000"
    if "رقم" in t and ("كاش" in t or "فودافون" in t):
        nums=re.findall(r'01\d+', t)
        if nums:
            PAY_NUMBERS["vodafone"]=nums[0]; globals()["PAY_NUMBER"]=nums[0]
            return f"حاضر يا معلم ✅\nغيرت رقم فودافون لـ {nums[0]}"
        return "حاضر، ابعت الرقم كده:\nغير رقم الكاش لـ 01000000000"
    if "اسم" in t and "كاش" in t:
        if "لـ" in text:
            globals()["PAY_NAME"]=text.split("لـ")[-1].strip()
            return f"حاضر يا معلم ✅\nغيرت اسم الكاش لـ {globals()['PAY_NAME']}"
        return "حاضر، قولي الاسم الجديد ايه؟"
    if "ضيف" in t and "نكتة" in t:
        joke=text
        for w in ["ضيف نكتة","ضيف النكتة","زود نكتة"]:
            if w in joke: joke=joke.replace(w,"").strip()
        if joke: JOKES_AR.append(joke); return "حاضر يا معلم ✅\nضفت النكتة 😂"
        return "حاضر، ابعت النكتة كده:\nضيف نكتة مرة واحد..."
    if "فعل" in t:
        nums=re.findall(r'\d+', t)
        if nums:
            uid=int(nums[0]); add_activation(uid,"prot_all")
            requests.post(f"{API}/sendMessage", json={"chat_id":uid,"text":"تمام يا معلم، حسابك اتفعل خلاص ✅ يلا انطلق","reply_markup":main_kb(USER_LANG.get(uid,"ar"),uid)})
            return f"حاضر يا معلم ✅\nفعلت {uid} خلاص"
        return "حاضر، فعل مين؟ ابعتلي الـ ID"
    if "احظر" in t or "حظر" in t or "بان" in t:
        if "فك" in t:
            nums=re.findall(r'\d+', t)
            if nums: BANNED.discard(int(nums[0])); return f"حاضر يا معلم ✅\nفكيت الحظر عن {nums[0]}"
            return "حاضر، افك الحظر عن مين؟"
        nums=re.findall(r'\d+', t)
        if nums:
            uid=int(nums[0]); BANNED.add(uid); ACTIVATED.pop(uid,None)
            return f"حاضر يا معلم ✅\nحظرت {uid} 🚫"
        return "حاضر، احظر مين؟ ابعتلي الـ ID"
    return None
def is_member(chat_id):
    try:
        r=requests.get(f"{API}/getChatMember", params={"chat_id":CHANNEL,"user_id":chat_id}, timeout=5).json()
        return r.get("result",{}).get("status") in ["member","administrator","creator"]
    except:
        return False
class handler(BaseHTTPRequestHandler):
    def do_POST(self):
        length=int(self.headers.get('Content-Length',0))
        data=json.loads(self.rfile.read(length))
        self.send_response(200); self.end_headers()
        cb=data.get("callback_query"); msg=data.get("message")
        if cb:
            chat_id=cb["message"]["chat"]["id"]; msg_id=cb["message"]["message_id"]; d=cb.get("data","")
            if chat_id in BANNED: return
            lang=USER_LANG.get(chat_id,"ar")
            if d not in ["check","lang_ar","lang_en"] and chat_id!=ADMIN_ID and not is_activated(chat_id):
                if not is_member(chat_id):
                    kb={"inline_keyboard":[[{"text":"📢 اشترك في القناة","url":f"https://t.me/{CHANNEL.replace('@','')}"}],[{"text":"✅ تحققت، اشتركت","callback_data":"check"}]]}
                    self.edit(chat_id,msg_id,"⚠️ اشترك في القناة الأول عشان البوت يشتغل معاك 👇",kb); return
            if d=="check":
                if chat_id==ADMIN_ID or is_member(chat_id) or is_activated(chat_id):
                    requests.post(f"{API}/sendMessage", json={"chat_id":chat_id,"text":"اختر لغتك / Choose your language 👇","reply_markup":LANG_KB})
                else:
                    kb={"inline_keyboard":[[{"text":"📢 اشترك في القناة","url":f"https://t.me/{CHANNEL.replace('@','')}"}],[{"text":"✅ تحققت، اشتركت","callback_data":"check"}]]}
                    requests.post(f"{API}/sendMessage", json={"chat_id":chat_id,"text":"لسه مش مشترك، اشترك الأول 👇","reply_markup":kb})
                return
            if d in ["lang_ar","lang_en"]:
                USER_LANG[chat_id]="ar" if d=="lang_ar" else "en"; lang=USER_LANG[chat_id]
                self.edit(chat_id,msg_id,DISCLAIMER_AR if lang=="ar" else DISCLAIMER_EN,disclaimer_kb(lang)); return
            if d=="accept":
                ACCEPTED.add(chat_id)
                self.edit(chat_id,msg_id,"✅ تمام، انت وافقت.\n\nاختار من القايمة 👇" if lang=="ar" else "✅ You agreed.",main_kb(lang,chat_id)); return
            if d=="reject":
                if chat_id in ACCEPTED: ACCEPTED.remove(chat_id)
                self.edit(chat_id,msg_id,"❌ انت مش موافق.\n\nالبوت مش هيشتغل معاك.\nلو غيرت رأيك دوس /start تاني." if lang=="ar" else "❌ You refused.",{"inline_keyboard":[[{"text":"🔄 ابدأ من الأول","callback_data":"restart"}]]}); return
            if d=="restart":
                requests.post(f"{API}/sendMessage", json={"chat_id":chat_id,"text":"اختر لغتك / Choose your language 👇","reply_markup":LANG_KB}); return
            if chat_id not in ACCEPTED and chat_id!=ADMIN_ID:
                self.edit(chat_id,msg_id,"⚠️ لازم توافق على التحذير الأول.\nدوس /start" if lang=="ar" else "⚠️ You must accept first.",{"inline_keyboard":[[{"text":"🔄 ابدأ من الأول","callback_data":"restart"}]]}); return
            if d.startswith("paynet_"):
                parts=d.split("_"); key="_".join(parts[1:-1]); net=parts[-1]
                price=PRICES[key]; num=PAY_NUMBERS.get(net, PAY_NUMBER)
                if net=="vodafone": ussd=f"*9*7*{num}*{price}#"
                elif net=="orange": ussd=f"*115*{num}*{price}#"
                elif net=="etisalat": ussd=f"*777*{num}*{price}#"
                else: ussd=f"*9*{num}*{price}#"
                net_name={"vodafone":"فودافون","orange":"أورانج","etisalat":"اتصالات","we":"وي"}.get(net,net)
                if lang=="en":
                    txt=f"{NAMES_EN.get(key,key)}\n\n💰 Price: {price} EGP\n\n💳 {net_name}:\n📱 {num}\n👤 {PAY_NAME}\n\nCopy this code and paste it in dialer, then press Call:\n\n`{ussd}`"
                    kb={"inline_keyboard":[[{"text":"📩 I Transferred","callback_data":f"transferred_{key}"}],[{"text":"🔙 Back","callback_data":"menu"}]]}
                else:
                    txt=f"{NAMES_AR.get(key,key)}\n\n💰 السعر: {price} ج\n\n💳 {net_name} كاش:\n📱 {num}\n👤 {PAY_NAME}\n\n👇 انسخ الكود ده زي ما هو والصقه في لوحة الاتصال ودوس اتصال:\n\n`{ussd}`\n\nطريقة النسخ: دوس ضغطة طويلة على الكود، دوس نسخ، روح على الاتصال، الصقه، دوس اتصال، اكتب الرقم السري.\n\nوبعد ما تحول دوس 'أنا حولت'"
                    kb={"inline_keyboard":[[{"text":"📩 أنا حولت","callback_data":f"transferred_{key}"}],[{"text":"🔙 رجوع","callback_data":"menu"}]]}
                self.edit(chat_id,msg_id,txt,kb); return
            if d.startswith("confirm_yes_"):
                parts=d.split("_"); uid=int(parts[2]); key="_".join(parts[3:])
                PENDING[uid]=key; name=NAMES_AR.get(key,key); price=PRICES.get(key,0)
                if key.startswith("uc") or key.startswith("season"):
                    USER_STATE[uid]=f"pubg_id_{key}"
                    requests.post(f"{API}/sendMessage", json={"chat_id":uid,"text":f"✅ الفلوس وصلت يا بطل! 🎉\n\nالخدمة: {name}\n\nابعتلي دلوقتي الـ ID بتاع حساب بابجي عشان اشحنلك."})
                    self.edit(chat_id,msg_id,f"✅ تم تأكيد وصول {price} ج من {uid}\nمستني الـ ID بتاعه",back_kb(lang))
                else:
                    add_activation(uid, key)
                    requests.post(f"{API}/sendMessage", json={"chat_id":uid,"text":f"✅ الفلوس وصلت وتم تفعيل {name}!\n\nاختار من القايمة 👇","reply_markup":main_kb(USER_LANG.get(uid,"ar"),uid)})
                    self.edit(chat_id,msg_id,f"✅ تم تفعيل {name} لـ {uid}",back_kb(lang))
                return
            if d.startswith("confirm_no_"):
                parts=d.split("_"); uid=int(parts[2])
                requests.post(f"{API}/sendMessage", json={"chat_id":uid,"text":"❌ الفلوس موصلتش.\n\nاتأكد انك حولت على الرقم الصح وحاول تاني."})
                self.edit(chat_id,msg_id,f"❌ قلت ان
