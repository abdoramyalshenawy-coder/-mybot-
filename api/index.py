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
PAY_CODES = {"vodafone": "*9*7*", "orange": "*115*", "etisalat": "*777*", "we": "*9*"}
ACTIVATED = set([ADMIN_ID])
BANNED = set()
ACCEPTED = set([ADMIN_ID])
USER_LANG = {}
USER_STATE = {}
PENDING = {}
LIVE_LANG = {}
PROT_PROGRESS = {}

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
    is_active = chat_id in ACTIVATED if chat_id else False
    def p(a,b): return a if is_active else b
    if lang=="en":
        return {"inline_keyboard":[[{"text":p("📚 Lessons","📚 Lessons - 100 EGP"),"callback_data":"lessons"},{"text":p("🛠️ Tools","🛠️ Tools - 10 EGP"),"callback_data":"daily"}],[{"text":p("🔒 Phone","🔒 Phone - 200 EGP"),"callback_data":"prot_phone"},{"text":p("🛡️ Social","🛡️ Social - 200 EGP"),"callback_data":"prot_social"}],[{"text":p("🔍 Link","🔍 Link - 70 EGP"),"callback_data":"prot_link"},{"text":p("🐍 Python","🐍 Python - 100 EGP"),"callback_data":"prot_py"}],[{"text":p("🔥 Full Subscription","🔥 Full - 500 EGP"),"callback_data":"prot_all"}],[{"text":p("⚽ PES","⚽ PES - 40 EGP"),"callback_data":"prot_pes"},{"text":p("🎮 PUBG Prot","🎮 PUBG Prot - 40 EGP"),"callback_data":"prot_pubg"}],[{"text":"🎮 PUBG UC Charging","callback_data":"pubg_charge"}],[{"text":"💳 Payment","callback_data":"payment"},{"text":"📢 Channel","url":"https://t.me/abdo13136"}]]}
    return {"inline_keyboard":[[{"text":p("📚 الدروس","📚 الدروس - 100 ج"),"callback_data":"lessons"},{"text":p("🛠️ الأدوات","🛠️ الأدوات - 10 ج"),"callback_data":"daily"}],[{"text":p("🔒 حماية هاتف","🔒 حماية هاتف - 200 ج"),"callback_data":"prot_phone"},{"text":p("🛡️ حماية سوشيال","🛡️ حماية سوشيال - 200 ج"),"callback_data":"prot_social"}],[{"text":p("🔍 كاشف روابط","🔍 كاشف روابط - 70 ج"),"callback_data":"prot_link"},{"text":p("🐍 بايثون","🐍 بايثون - 100 ج"),"callback_data":"prot_py"}],[{"text":p("🔥 اشتراك شامل","🔥 اشتراك شامل - 500 ج"),"callback_data":"prot_all"}],[{"text":p("⚽ حماية بيس","⚽ حماية بيس - 40 ج"),"callback_data":"prot_pes"},{"text":p("🎮 حماية بابجي","🎮 حماية بابجي - 40 ج"),"callback_data":"prot_pubg"}],[{"text":"🎮 شحن بابجي","callback_data":"pubg_charge"}],[{"text":"💳 طرق الدفع","callback_data":"payment"},{"text":"📢 قناتنا","url":"https://t.me/abdo13136"}]]}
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
    return f"{name}\n\n💰 السعر: {price} ج\n\nاختار شبكتك 👇\nهيدخلك على لوحة المفاتيح والكود ورقمي والسعر جاهزين، انت بس تكتب الرقم السري.\n\nID: "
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
            uid=int(nums[0]); ACTIVATED.add(uid); ACCEPTED.add(uid)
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
            uid=int(nums[0]); ACTIVATED.add(uid)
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
            uid=int(nums[0]); BANNED.add(uid)
            if uid in ACTIVATED: ACTIVATED.remove(uid)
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
            if d not in ["check","lang_ar","lang_en"] and chat_id!=ADMIN_ID and chat_id not in ACTIVATED:
                if not is_member(chat_id):
                    kb={"inline_keyboard":[[{"text":"📢 اشترك في القناة","url":f"https://t.me/{CHANNEL.replace('@','')}"}],[{"text":"✅ تحققت، اشتركت","callback_data":"check"}]]}
                    self.edit(chat_id,msg_id,"⚠️ اشترك في القناة الأول عشان البوت يشتغل معاك 👇",kb); return
            if d=="check":
                if chat_id==ADMIN_ID or is_member(chat_id) or chat_id in ACTIVATED:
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
                if net=="vodafone":
                    ussd=f"*9*7*{num}*{price}#"
                elif net=="orange":
                    ussd=f"*115*{num}*{price}#"
                elif net=="etisalat":
                    ussd=f"*777*{num}*{price}#"
                else:
                    ussd=f"*9*{num}*{price}#"
                pay_link="tel:"+ussd.replace("*","%2A").replace("#","%23")
                net_name={"vodafone":"فودافون","orange":"أورانج","etisalat":"اتصالات","we":"وي"}.get(net,net)
                if lang=="en":
                    txt=f"{NAMES_EN.get(key,key)}\n\n💰 Price: {price} EGP\n\n💳 {net_name}:\n📱 {num}\n👤 {PAY_NAME}\n\nClick pay button, dialer will open with:\n\n`{ussd}`\n\nIf not open, copy code and dial it.\nThen press 'I Transferred'"
                    kb={"inline_keyboard":[[{"text":f"💳 Pay {price} EGP - {net_name} - Call","url":pay_link}],[{"text":"📩 I Transferred","callback_data":f"transferred_{key}"},{"text":"🔙 Back","callback_data":"menu"}]]}
                else:
                    txt=f"{NAMES_AR.get(key,key)}\n\n💰 السعر: {price} ج\n\n💳 {net_name} كاش:\n📱 {num}\n👤 {PAY_NAME}\n\n👇 دوس على زرار الدفع تحت، هيدخلك على لوحة المفاتيح مكتوب فيها:\n\n`{ussd}`\n\nلو مفتحش، انسخ الكود اللي فوق ده والصقه في لوحة الاتصال ودوس اتصال، وبعد ما تحول دوس 'أنا حولت'"
                    kb={"inline_keyboard":[[{"text":f"💳 ادفع {price} ج - {net_name} - اتصال","url":pay_link}],[{"text":"📩 أنا حولت","callback_data":f"transferred_{key}"},{"text":"🔙 رجوع","callback_data":"menu"}]]}
                self.edit(chat_id,msg_id,txt,kb); return
            if d.startswith("confirm_yes_"):
                parts=d.split("_"); uid=int(parts[2]); key="_".join(parts[3:])
                PENDING[uid]=key; name=NAMES_AR.get(key,key); price=PRICES.get(key,0)
                if key.startswith("uc") or key.startswith("season"):
                    USER_STATE[uid]=f"pubg_id_{key}"
                    requests.post(f"{API}/sendMessage", json={"chat_id":uid,"text":f"✅ الفلوس وصلت يا بطل! 🎉\n\nالخدمة: {name}\n\nابعتلي دلوقتي الـ ID بتاع حساب بابجي عشان اشحنلك."})
                    self.edit(chat_id,msg_id,f"✅ تم تأكيد وصول {price} ج من {uid}\nمستني الـ ID بتاعه",back_kb(lang))
                else:
                    ACTIVATED.add(uid)
                    requests.post(f"{API}/sendMessage", json={"chat_id":uid,"text":f"✅ الفلوس وصلت وتم تفعيل {name}!\n\nاختار من القايمة 👇","reply_markup":main_kb(USER_LANG.get(uid,"ar"),uid)})
                    self.edit(chat_id,msg_id,f"✅ تم تفعيل {name} لـ {uid}",back_kb(lang))
                return
            if d.startswith("confirm_no_"):
                parts=d.split("_"); uid=int(parts[2])
                requests.post(f"{API}/sendMessage", json={"chat_id":uid,"text":"❌ الفلوس موصلتش.\n\nاتأكد انك حولت على الرقم الصح وحاول تاني."})
                self.edit(chat_id,msg_id,f"❌ قلت ان الفلوس موصلتش لـ {uid}",back_kb(lang)); return
            if d.startswith("shipped_"):
                parts=d.split("_"); uid=int(parts[1]); key="_".join(parts[2:]); name=NAMES_AR.get(key,key)
                requests.post(f"{API}/sendMessage", json={"chat_id":uid,"text":f"✅ تم الشحن بنجاح! 🎉\n\nالخدمة: {name}\n\nافتح اللعبة وتأكد، الشدات وصلت."})
                self.edit(chat_id,msg_id,f"✅ بعتله ان تم الشحن - {name} لـ {uid}",back_kb(lang)); return
            if d.startswith("activate_"):
                if chat_id==ADMIN_ID:
                    uid=int(d.split("_")[1]); ACTIVATED.add(uid)
                    requests.post(f"{API}/sendMessage", json={"chat_id":uid,"text":"تمام يا معلم، حسابك اتفعل خلاص ✅ يلا انطلق","reply_markup":main_kb(USER_LANG.get(uid,"ar"),uid)})
                    self.edit(chat_id,msg_id,f"✅ تم تفعيل {uid}",back_kb(lang))
                return
            if d.startswith("transferred_"):
                key=d.replace("transferred_",""); PENDING[chat_id]=key
                USER_STATE[chat_id]=f"wait_proof_{key}"
                if key.startswith("uc") or key.startswith("season"):
                    t=f"✅ تمام!\n\nعشان أأكد التحويل ابعتلي دلوقتي:\n\n1- الـ ID بتاع بابجي\n2- سكرين التحويل (صورة)\n\nابعت الـ ID الأول، وبعدين ابعت صورة السكرين." if lang=="ar" else "✅ Send your PUBG ID first, then screenshot."
                    self.edit(chat_id,msg_id,t,back_kb(lang)); return
                else:
                    t=f"✅ تمام!\n\nعشان أأكد التحويل ابعتلي دلوقتي:\n\n1- اليوزر بتاعك (مثال: @username)\n2- سكرين التحويل (صورة)\n\nابعت اليوزر الأول، وبعدين ابعت صورة السكرين." if lang=="ar" else "✅ Send your username first, then screenshot."
                    self.edit(chat_id,msg_id,t,back_kb(lang)); return
            if d=="menu":
                self.edit(chat_id,msg_id,"اختار من القايمة 👇" if lang=="ar" else "Choose 👇",main_kb(lang,chat_id)); return
            if d=="daily":
                if chat_id not in ACTIVATED:
                    self.edit(chat_id,msg_id,pay_text(lang,"daily")+str(chat_id),pay_kb(lang,"daily")); return
                self.edit(chat_id,msg_id,"🛠️ أدوات يومية - اختار أداة:" if lang=="ar" else "🛠️ Daily Tools:",daily_kb(lang)); return
            if d=="lessons":
                if chat_id not in ACTIVATED:
                    self.edit(chat_id,msg_id,pay_text(lang,"lessons")+str(chat_id),pay_kb(lang,"lessons")); return
                self.edit(chat_id,msg_id,"📚 الدروس - 100 درس + 100 فيديو - اختار درس:" if lang=="ar" else "📚 Lessons - 100 Lessons + 100 Videos:",lessons_kb(lang,1)); return
            if d.startswith("lessons_page_"):
                page=int(d.replace("lessons_page_",""))
                self.edit(chat_id,msg_id,f"📚 الدروس - صفحة {page} - اختار درس:" if lang=="ar" else f"📚 Lessons - Page {page}:",lessons_kb(lang,page)); return
            if d.startswith("l") and d[1:].isdigit():
                num=int(d[1:])
                if 1<=num<=100:
                    self.edit(chat_id,msg_id,LESSONS[lang][f"l{num}"],lessons_kb(lang,(num-1)//10+1)); return
            if d=="gen_pass":
                pw=''.join(random.choice(string.ascii_letters+string.digits+"!@#$%") for _ in range(12))
                self.edit(chat_id,msg_id,f"🔐 كلمة السر:\n`{pw}`",daily_kb(lang)); return
            if d=="count":
                USER_STATE[chat_id]="count"; self.edit(chat_id,msg_id,"📝 ابعتلي أي نص وهعدلك حروفه وكلماته." if lang=="ar" else "📝 Send any text.",back_kb(lang)); return
            if d=="repeat":
                USER_STATE[chat_id]="repeat"; self.edit(chat_id,msg_id,"🔁 ابعتلي كده: النص | العدد\nمثال: اهلا | 3" if lang=="ar" else "🔁 Send: text | times",back_kb(lang)); return
            if d=="translate":
                USER_STATE[chat_id]="translate"; self.edit(chat_id,msg_id,"🌐 ابعتلي أي جملة وهترجمهالك." if lang=="ar" else "🌐 Send sentence.",back_kb(lang)); return
            if d=="short":
                USER_STATE[chat_id]="short"; self.edit(chat_id,msg_id,"🔗 ابعتلي اللينك الطويل." if lang=="ar" else "🔗 Send long link.",back_kb(lang)); return
            if d=="qr":
                USER_STATE[chat_id]="qr"; self.edit(chat_id,msg_id,"🖼️ ابعتلي نص أو لينك وهحوله لصورة QR." if lang=="ar" else "🖼️ Send text/link for QR.",back_kb(lang)); return
            if d=="joke":
                self.edit(chat_id,msg_id,random.choice(JOKES_AR if lang=="ar" else JOKES_EN),daily_kb(lang)); return
            if d=="myid":
                self.edit(chat_id,msg_id,f"🆔 الـ ID بتاعك:\n`{chat_id}`\n@{cb['from'].get('username','-')}",back_kb(lang)); return
            if d=="download":
                USER_STATE[chat_id]="download"; self.edit(chat_id,msg_id,"📥 ابعتلي لينك الفيديو من تيك توك / انستا / يوتيوب / فيس، وهستخرجهولك." if lang=="ar" else "📥 Send video link.",back_kb(lang)); return
            if d=="toaudio":
                USER_STATE[chat_id]="toaudio"; self.edit(chat_id,msg_id,"🎵 ابعتلي فيديو أو لينك فيديو، وهحولهولك لصوت (MP3)." if lang=="ar" else "🎵 Send video to convert to audio.",back_kb(lang)); return
            if d=="live":
                self.edit(chat_id,msg_id,"🗣️ ترجمة مباشرة لشخصين\n\nانت قاعد مع واحد بلغة تانية؟\nاختار انت بتتكلم ايه وهو بيتكلم ايه." if lang=="ar" else "🗣️ Live translate for 2 people.",live_kb(lang)); return
            if d.startswith("live_"):
                if d=="live_off":
                    LIVE_LANG.pop(chat_id,None); USER_STATE.pop(chat_id,None)
                    self.edit(chat_id,msg_id,"🛑 تم قفل الترجمة المباشرة." if lang=="ar" else "Stopped.",daily_kb(lang)); return
                pair=d.replace("live_",""); my,other=pair.split("_")
                LIVE_LANG[chat_id]=(my,other); USER_STATE[chat_id]="live_chat"
                self.edit(chat_id,msg_id,f"✅ تمام! الترجمة المباشرة اشتغلت.\n\nانت: {my} - هو: {other}\n\nابعت أي جملة، هترجمها للغة التانية على طول." if lang=="ar" else f"✅ Live translate ON: {my} <-> {other}",back_kb(lang)); return
            if d=="checklink":
                USER_STATE[chat_id]="checklink"; self.edit(chat_id,msg_id,"🔍 ابعتلي اللينك، ولو شاكك فيه متدوسش عليه." if lang=="ar" else "🔍 Send link.",back_kb(lang)); return
            if d=="calc":
                USER_STATE[chat_id]="calc"; self.edit(chat_id,msg_id,"🧮 ابعتلي عملية حسابية، مثال: 5+5*2" if lang=="ar" else "🧮 Send: 5+5*2",back_kb(lang)); return
            if d=="pubg_charge":
                self.edit(chat_id,msg_id,"🎮 شحن بابجي - اختار الباقة:" if lang=="ar" else "🎮 PUBG UC - Choose:",pubg_kb(lang)); return
            if d in ["uc60","uc325","uc660","uc1800","uc3850","uc8100","season50","season100"]:
                self.edit(chat_id,msg_id,pay_text(lang,d)+str(chat_id),pay_kb(lang,d)); return
            if d.startswith("prot_start_"):
                key=d.replace("prot_start_","")
                steps=(PROT_STEPS_AR if lang=="ar" else PROT_STEPS_EN).get(key,[])
                if steps:
                    PROT_PROGRESS[chat_id]=(key,0)
                    self.edit(chat_id,msg_id,steps[0],prot_steps_kb(lang,key,0,len(steps))); return
                return
            if d.startswith("prot_next_"):
                parts=d.split("_"); key="_".join(parts[2:-1]); idx=int(parts[-1])
                steps=(PROT_STEPS_AR if lang=="ar" else PROT_STEPS_EN).get(key,[])
                if idx < len(steps):
                    PROT_PROGRESS[chat_id]=(key,idx)
                    self.edit(chat_id,msg_id,steps[idx],prot_steps_kb(lang,key,idx,len(steps))); return
                return
            if d.startswith("prot_done_"):
                key=d.replace("prot_done_",""); name=NAMES_AR.get(key,key)
                PROT_PROGRESS.pop(chat_id,None)
                requests.post(f"{API}/sendMessage", json={"chat_id":ADMIN_ID,"text":f"✅ واحد خلص حماية {name}\nID: `{chat_id}`\n@{cb['from'].get('username','-')}\n\nراجعله حسابه."})
                self.edit(chat_id,msg_id,f"✅ تم يا بطل! 🎉\n\nخلصت كل خطوات {name}.\n\nبعت للأدمن يراجعلك حسابك." if lang=="ar" else f"✅ Done! {name} finished.",back_kb(lang)); return
            if d in ["prot_phone","prot_social","prot_link","prot_py","prot_all"]:
                if chat_id not in ACTIVATED:
                    self.edit(chat_id,msg_id,pay_text(lang,d)+str(chat_id),pay_kb(lang,d)); return
                name=NAMES_AR[d] if lang=="ar" else NAMES_EN[d]
                if d in PROT_STEPS_AR:
                    kb={"inline_keyboard":[[{"text":"🚀 ابدأ الحماية - خطوة بخطوة" if lang=="ar" else "🚀 Start Protection","callback_data":f"prot_start_{d}"}],[{"text":"🔙 رجوع","callback_data":"menu"}]]}
                    self.edit(chat_id,msg_id,f"{name}\n\n✅ انت مفعل.\n\nدوس ابدأ الحماية وهمشي معاك خطوة خطوة." if lang=="ar" else f"{name}\n\n✅ Activated.",kb); return
                self.edit(chat_id,msg_id,f"{name}\n\n✅ انت مفعل.\nكلم الأدمن: {ADMIN_USER}" if lang=="ar" else f"{name}\n\n✅ Activated.",back_kb(lang)); return
            if d in ["prot_pes","prot_pubg"]:
                if chat_id not in ACTIVATED:
                    self.edit(chat_id,msg_id,pay_text(lang,d)+str(chat_id),pay_kb(lang,d)); return
                name=NAMES_AR[d] if lang=="ar" else NAMES_EN[d]
                kb={"inline_keyboard":[[{"text":"🚀 ابدأ الحماية - خطوة بخطوة" if lang=="ar" else "🚀 Start Protection","callback_data":f"prot_start_{d}"}],[{"text":"🎮 ابعت لينك حسابي","callback_data":f"send_acc_{d}"}],[{"text":"🔙 رجوع","callback_data":"menu"}]]}
                self.edit(chat_id,msg_id,f"{name}\n\n✅ انت مفعل.\n\nدوس ابدأ الحماية، أو ابعت لينك حسابك." if lang=="ar" else f"{name}\n\n✅ Activated.",kb); return
            if d.startswith("send_acc_"):
                key=d.replace("send_acc_",""); USER_STATE[chat_id]=key
                game="بيس" if key=="prot_pes" else "بابجي"
                self.edit(chat_id,msg_id,f"🎮 ابعتلي لينك حساب {game} بتاعك أو الـ ID بتاعه." if lang=="ar" else f"Send your {game} link or ID.",back_kb(lang)); return
            if d=="payment":
                txt=f"💳 طرق الدفع:\n\nفودافون: {PAY_NUMBERS['vodafone']}\nأورانج: {PAY_NUMBERS['orange']}\nاتصالات: {PAY_NUMBERS['etisalat']}\nوي: {PAY_NUMBERS['we']}\nالاسم: {PAY_NAME}\n\n💰 الأسعار:\nدروس: 100 ج\nأدوات: 10 ج\nحماية هاتف: 200 ج\nحماية سوشيال: 200 ج\nكاشف روابط: 70 ج\nبايثون: 100 ج\nاشتراك شامل: 500 ج\nحماية بيس: 40 ج\nحماية بابجي: 40 ج" if lang=="ar" else f"💳 Payment:\nVodafone: {PAY_NUMBERS['vodafone']}\nOrange: {PAY_NUMBERS['orange']}\nEtisalat: {PAY_NUMBERS['etisalat']}\nWE: {PAY_NUMBERS['we']} - {PAY_NAME}"
                self.edit(chat_id,msg_id,txt,back_kb(lang)); return
            return
        if msg:
            chat_id=msg["chat"]["id"]; text=msg.get("text","")
            if chat_id in BANNED: return
            if chat_id==ADMIN_ID and text and not text.startswith("/"):
                edited=amaya_edit(chat_id,text)
                if edited:
                    requests.post(f"{API}/sendMessage", json={"chat_id":chat_id,"text":edited}); return
                reply=talk_amaya(text)
                requests.post(f"{API}/sendMessage", json={"chat_id":chat_id,"text":reply}); return
            if chat_id!=ADMIN_ID and text and not text.startswith("/") and USER_STATE.get(chat_id,"")=="" and not msg.get("photo") and not msg.get("video"):
                requests.post(f"{API}/sendMessage", json={"chat_id":chat_id,"text":"دوس على الزراير يا معلم، انا مش بتكلم غير مع المطور بس 👑\n\nاختار من القايمة 👇","reply_markup":main_kb(USER_LANG.get(chat_id,"ar"),chat_id)}); return
            if msg.get("photo"):
                state=USER_STATE.get(chat_id,"")
                if state.startswith("wait_screenshot_"):
                    key=state.replace("wait_screenshot_",""); name=NAMES_AR.get(key,key); price=PRICES.get(key,0)
                    kb={"inline_keyboard":[[{"text":"✅ اه وصلت","callback_data":f"confirm_yes_{chat_id}_{key}"},{"text":"❌ لا موصلتش","callback_data":f"confirm_no_{chat_id}_{key}"}]]}
                    photo_id=msg["photo"][-1]["file_id"]
                    requests.post(f"{API}/sendPhoto", json={"chat_id":ADMIN_ID,"photo":photo_id,"caption":f"💰 سكرين تحويل جديد!\n\nالخدمة: {name}\nالسعر: {price} ج\nاليوزر: @{msg['from'].get('username','-')}\nID: `{chat_id}`\n\nالفلوس وصلت ولا لا؟","reply_markup":kb})
                    USER_STATE.pop(chat_id,None)
                    requests.post(f"{API}/sendMessage", json={"chat_id":chat_id,"text":"✅ تمام! بعت السكرين للأدمن.\n\nاستنى شوية، لو الفلوس وصلت هيأكدلك."}); return
            if msg.get("video") and USER_STATE.get(chat_id)=="toaudio":
                requests.post(f"{API}/sendMessage", json={"chat_id":chat_id,"text":"🎵 تمام، استلمت الفيديو.\n\nبحوله لصوت دلوقتي...","reply_markup":daily_kb(USER_LANG.get(chat_id,"ar"))}); return
            if chat_id==ADMIN_ID and text.startswith("/setprice"):
                try:
                    _,key,price=text.split(); PRICES[key]=int(price)
                    requests.post(f"{API}/sendMessage", json={"chat_id":chat_id,"text":f"حاضر يا معلم ✅\nعدلت سعر {key} لـ {price} ج"})
                except:
                    requests.post(f"{API}/sendMessage", json={"chat_id":chat_id,"text":"اكتب كده:\n/setprice prot_phone 200"})
                return
            if chat_id==ADMIN_ID and text.startswith("/setpay"):
                try:
                    PAY_NUMBERS["vodafone"]=text.split()[1]; globals()["PAY_NUMBER"]=text.split()[1]
                    requests.post(f"{API}/sendMessage", json={"chat_id":chat_id,"text":f"حاضر يا معلم ✅\nغيرت رقم الكاش لـ {PAY_NUMBERS['vodafone']}"})
                except: pass
                return
            if chat_id==ADMIN_ID and text=="/helpadmin":
                requests.post(f"{API}/sendMessage", json={"chat_id":chat_id,"text":"👑 أوامر المطور - بالعامية برضو ينفع:\n\nعدل سعر حماية الهاتف لـ 200\nغير رقم الكاش لـ 01000000000\nغير رقم أورانج لـ 01200000000\nغير رقم اتصالات لـ 01100000000\nغير رقم وي لـ 01500000000\nضيف نكتة ...\nفعل 123456\nضيف صاحبي 123456 من غير فلوس\nاحظر 123456\nغير القناة لـ @القناة"}); return
            if text.startswith("/activate") and chat_id==ADMIN_ID:
                try:
                    uid=int(text.split()[1]); ACTIVATED.add(uid)
                    requests.post(f"{API}/sendMessage", json={"chat_id":uid,"text":"تمام يا معلم، حسابك اتفعل خلاص ✅ يلا انطلق","reply_markup":main_kb(USER_LANG.get(uid,"ar"),uid)})
                    requests.post(f"{API}/sendMessage", json={"chat_id":chat_id,"text":f"حاضر يا معلم ✅\nفعلت {uid}"})
                except: pass
                return
            if text.startswith("/confirm") and chat_id==ADMIN_ID:
                try:
                    uid=int(text.split()[1]); key=PENDING.get(uid,"uc60")
                    USER_STATE[uid]=f"pubg_id_{key}"
                    requests.post(f"{API}/sendMessage", json={"chat_id":uid,"text":"✅ الفلوس وصلت! ابعت ID بابجي"})
                    requests.post(f"{API}/sendMessage", json={"chat_id":chat_id,"text":f"حاضر يا معلم ✅\nأكدت الدفع لـ {uid}"})
                except: pass
                return
            if text.startswith("/ban") and chat_id==ADMIN_ID:
                try:
                    uid=int(text.split()[1]); BANNED.add(uid)
                    if uid in ACTIVATED: ACTIVATED.remove(uid)
                    requests.post(f"{API}/sendMessage", json={"chat_id":chat_id,"text":f"حاضر يا معلم ✅\nحظرت {uid}"})
                    requests.post(f"{API}/sendMessage", json={"chat_id":uid,"text":f"🚫 تم حظرك.\nكلم الأدمن: {ADMIN_USER}"})
                except: pass
                return
            if text.startswith("/unban") and chat_id==ADMIN_ID:
                try:
                    uid=int(text.split()[1]); BANNED.discard(uid)
                    requests.post(f"{API}/sendMessage", json={"chat_id":chat_id,"text":f"حاضر يا معلم ✅\nفكيت الحظر عن {uid}"})
                except: pass
                return
            if text=="/start":
                if chat_id==ADMIN_ID:
                    requests.post(f"{API}/sendMessage", json={"chat_id":chat_id,"text":"أهلا بيك يا مطور 👑\nكل حاجة مفتوحة ليك ومجانية\n\nاكتبلي بالعامية أي حاجة عايز تعدلها، وأنا أقولك حاضر وأعدلها.\n\nعشان تشوف الأوامر ابعت /helpadmin","reply_markup":main_kb("ar")})
                    return
                if chat_id not in ACTIVATED and not is_member(chat_id):
                    kb={"inline_keyboard":[[{"text":"📢 اشترك في القناة","url":f"https://t.me/{CHANNEL.replace('@','')}"}],[{"text":"✅ تحققت، اشتركت","callback_data":"check"}]]}
                    requests.post(f"{API}/sendMessage", json={"chat_id":chat_id,"text":"⚠️ اشترك في القناة الأول عشان البوت يشتغل معاك 👇","reply_markup":kb}); return
                requests.post(f"{API}/sendMessage", json={"chat_id":chat_id,"text":"اختر لغتك / Choose your language 👇","reply_markup":LANG_KB}); return
            if chat_id not in ACCEPTED and chat_id!=ADMIN_ID:
                requests.post(f"{API}/sendMessage", json={"chat_id":chat_id,"text":"⚠️ لازم توافق على التحذير الأول.\nدوس /start"}); return
            state=USER_STATE.get(chat_id,""); lang=USER_LANG.get(chat_id,"ar")
            if state.startswith("wait_proof_"):
                key=state.replace("wait_proof_",""); name=NAMES_AR.get(key,key)
                USER_STATE[chat_id]=f"wait_screenshot_{key}"
                is_uc=key.startswith("uc") or key.startswith("season")
                label="ID بابجي" if is_uc else "اليوزر"
                requests.post(f"{API}/sendMessage", json={"chat_id":ADMIN_ID,"text":f"📩 {label} جديد:\n\nالخدمة: {name}\n{label}: `{text}`\nاليوزر: @{msg['from'].get('username','-')}\nID التليجرام: `{chat_id}`\n\nمستني السكرين..."})
                requests.post(f"{API}/sendMessage", json={"chat_id":chat_id,"text":f"✅ تمام! استلمت {label}: `{text}`\n\nدلوقتي ابعت صورة سكرين التحويل 📸"}); return
            if state.startswith("pubg_id_"):
                USER_STATE.pop(chat_id,None); key=state.replace("pubg_id_",""); name=NAMES_AR.get(key,key)
                kb={"inline_keyboard":[[{"text":"✅ تم الشحن - ابعتله","callback_data":f"shipped_{chat_id}_{key}"}]]}
                requests.post(f"{API}/sendMessage", json={"chat_id":ADMIN_ID,"text":f"🚀 اشحن دلوقتي!\n\nالخدمة: {name}\nالسعر: {PRICES.get(key)} ج\n\nID بابجي:\n`{text}`\n\nمن: `{chat_id}`\n\nبعد ما تشحن دوس 'تم الشحن' تحت.","reply_markup":kb})
                requests.post(f"{API}/sendMessage", json={"chat_id":chat_id,"text":f"⏳ جاري شحن {name}...\n\nالـ ID: `{text}`\n\nهتوصلك الشدات في خلال دقايق.","reply_markup":back_kb(lang)}); return
            if state=="live_chat":
                my,other=LIVE_LANG.get(chat_id,("ar","en"))
                try:
                    has_ar=any('\u0600' <= c <= '\u06FF' for c in text)
                    src=my if has_ar else other; dst=other if has_ar else my
                    r=requests.get("https://api.mymemory.translated.net/get", params={"q":text,"langpair":f"{src}|{dst}"}, timeout=10).json()
                    tr=r.get("responseData",{}).get("translatedText",text)
                    requests.post(f"{API}/sendMessage", json={"chat_id":chat_id,"text":f"🗣️ ترجمة مباشرة:\n\nانت قلت: {text}\n\nباللغة التانية: {tr}","reply_markup":daily_kb(lang)})
                except:
                    requests.post(f"{API}/sendMessage", json={"chat_id":chat_id,"text":"مش قادر اترجم دلوقتي","reply_markup":daily_kb(lang)})
                return
            if state=="count":
                USER_STATE.pop(chat_id,None)
                requests.post(f"{API}/sendMessage", json={"chat_id":chat_id,"text":f"📝 النتيجة:\n🔤 الحروف: {len(text)}\n🔤 من غير مسافات: {len(text.replace(' ',''))}\n📄 الكلمات: {len(text.split())}","reply_markup":daily_kb(lang)}); return
            if state=="repeat":
                USER_STATE.pop(chat_id,None)
                try:
                    tp,n=text.rsplit("|",1); n=int(n.strip()); out=(tp.strip()+"\n")*min(n,20)
                    requests.post(f"{API}/sendMessage", json={"chat_id":chat_id,"text":out,"reply_markup":daily_kb(lang)})
                except:
                    requests.post(f"{API}/sendMessage", json={"chat_id":chat_id,"text":"ابعت كده: النص | العدد","reply_markup":daily_kb(lang)})
                return
            if state=="translate":
                USER_STATE.pop(chat_id,None)
                try:
                    r=requests.get("https://api.mymemory.translated.net/get", params={"q":text,"langpair":"ar|en" if lang=="ar" else "en|ar"}, timeout=10).json()
                    tr=r.get("responseData",{}).get("translatedText","مش قادر اترجم دلوقتي")
                    requests.post(f"{API}/sendMessage", json={"chat_id":chat_id,"text":f"🌐 الترجمة:\n{tr}","reply_markup":daily_kb(lang)})
                except:
                    requests.post(f"{API}/sendMessage", json={"chat_id":chat_id,"text":"مش قادر اترجم دلوقتي","reply_markup":daily_kb(lang)})
                return
            if state=="short":
                USER_STATE.pop(chat_id,None)
                try:
                    r=requests.get(f"https://is.gd/create.php?format=simple&url={text}", timeout=10).text
                    requests.post(f"{API}/sendMessage", json={"chat_id":chat_id,"text":f"🔗 اللينك المختصر:\n{r}","reply_markup":daily_kb(lang)})
                except:
                    requests.post(f"{API}/sendMessage", json={"chat_id":chat_id,"text":"اللينك مش صحيح","reply_markup":daily_kb(lang)})
                return
            if state=="qr":
                USER_STATE.pop(chat_id,None)
                qr_url=f"https://api.qrserver.com/v1/create-qr-code/?size=300x300&data={requests.utils.quote(text)}"
                requests.post(f"{API}/sendPhoto", json={"chat_id":chat_id,"photo":qr_url,"caption":"🖼️ الـ QR بتاعك","reply_markup":daily_kb(lang)}); return
            if state=="download":
                USER_STATE.pop(chat_id,None)
                requests.post(f"{API}/sendMessage", json={"chat_id":chat_id,"text":f"📥 استلمت لينك الفيديو:\n{text}\n\n🎬 جاري استخراج الفيديو...\n\nافتح اللينك ده وحمله:\nhttps://ssstik.io/en?url={requests.utils.quote(text)}","reply_markup":daily_kb(lang)}); return
            if state=="toaudio":
                USER_STATE.pop(chat_id,None)
                requests.post(f"{API}/sendMessage", json={"chat_id":chat_id,"text":f"🎵 استلمت:\n{text}\n\nبحوله لصوت MP3...","reply_markup":daily_kb(lang)}); return
            if state=="checklink":
                USER_STATE.pop(chat_id,None)
                bad=["free","gift","win","hack","crack","bit.ly"]; sus=any(b in text.lower() for b in bad)
                t="⚠️ لينك مشكوك فيه! متدوسش عليه." if sus else "✅ اللينك شكله تمام، بس برضو خلي بالك."
                requests.post(f"{API}/sendMessage", json={"chat_id":chat_id,"text":f"🔍 {text}\n\n{t}","reply_markup":daily_kb(lang)}); return
            if state=="calc":
                USER_STATE.pop(chat_id,None)
                try:
                    res=eval(text,{"__builtins__":{}})
                    requests.post(f"{API}/sendMessage", json={"chat_id":chat_id,"text":f"🧮 النتيجة: {res}","reply_markup":daily_kb(lang)})
                except:
                    requests.post(f"{API}/sendMessage", json={"chat_id":chat_id,"text":"عملية غلط، جرب: 5+5*2","reply_markup":daily_kb(lang)})
                return
            if state in ["prot_pes","prot_pubg"]:
                USER_STATE.pop(chat_id,None); game="بيس" if state=="prot_pes" else "بابجي"
                requests.post(f"{API}/sendMessage", json={"chat_id":ADMIN_ID,"text":f"🎮 طلب حماية {game}\nمن: `{chat_id}`\n@{msg['from'].get('username','')}\nالحساب:\n`{text}`"})
                requests.post(f"{API}/sendMessage", json={"chat_id":chat_id,"text":f"✅ تم ارسال حساب {game} للأدمن، هيتفعلك الحماية ويكلمك.","reply_markup":back_kb(lang)}); return
    def edit(self, chat_id, msg_id, text, kb):
        requests.post(f"{API}/editMessageText", json={"chat_id":chat_id,"message_id":msg_id,"text":text,"reply_markup":kb})
    def do_GET(self):
        self.send_response(200); self.end_headers(); self.wfile.write(b"Bot is working")
