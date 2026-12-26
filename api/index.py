import os, json, requests, random, string
from http.server import BaseHTTPRequestHandler

TOKEN = os.environ.get("BOT_TOKEN")
CHANNEL = "@abdo13136"
API = f"https://api.telegram.org/bot{TOKEN}"
ADMIN_ID = 8263914328
ADMIN_USER = "@ABDOMOTAWER"
PAY_NUMBER = "01041446716"
PAY_NAME = "Ahmed"
ACTIVATED = set([ADMIN_ID])
BANNED = set()
ACCEPTED = set([ADMIN_ID])
USER_LANG = {}
USER_STATE = {}
PENDING = {}
LIVE_LANG = {}

PRICES = {"daily": 10, "lessons": 50, "prot_phone": 250, "prot_social": 200, "prot_link": 100, "prot_py": 100, "prot_all": 450, "prot_pes": 40, "prot_pubg": 40, "uc60": 60, "uc325": 275, "uc660": 560, "uc1800": 1370, "uc3850": 2730, "uc8100": 5375, "season50": 335, "season100": 670}
NAMES_AR = {"daily": "🛠️ الأدوات", "lessons": "📚 الدروس", "prot_phone": "🔒 حماية الهاتف", "prot_social": "🛡️ حماية السوشيال", "prot_link": "🔍 كاشف الروابط", "prot_py": "🐍 بايثون", "prot_all": "🔥 الباقة الكاملة", "prot_pes": "⚽ حماية بيس", "prot_pubg": "🎮 حماية بابجي", "uc60": "🎮 60 شدة", "uc325": "🎮 325 شدة", "uc660": "🎮 660 شدة", "uc1800": "🎮 1800 شدة", "uc3850": "🎮 3850 شدة", "uc8100": "🎮 8100 شدة", "season50": "🎮 سيزون LV1-50", "season100": "🎮 سيزون LV1-100"}
NAMES_EN = {"daily": "🛠️ Tools", "lessons": "📚 Lessons", "prot_phone": "🔒 Phone", "prot_social": "🛡️ Social", "prot_link": "🔍 Link", "prot_py": "🐍 Python", "prot_all": "🔥 Full", "prot_pes": "⚽ PES", "prot_pubg": "🎮 PUBG", "uc60": "🎮 60 UC", "uc325": "🎮 325 UC", "uc660": "🎮 660 UC", "uc1800": "🎮 1800 UC", "uc3850": "🎮 3850 UC", "uc8100": "🎮 8100 UC", "season50": "🎮 Season LV1-50", "season100": "🎮 Season LV1-100"}
JOKES_AR = ["😂 مرة واحد محشش راح للدكتور قاله بنسى كتير، قاله من امتى؟ قاله من امتى ايه؟", "😂 مرة واحد بخيل ابنه قاله عايز 10 جنيه، قاله ليه 5؟ خد جنيه وخلاص!"]
JOKES_EN = ["😂 Why did the programmer quit? He didn't get arrays!", "😂 What do you call a fish without eyes? A fsh!"]
LANG_KB = {"inline_keyboard": [[{"text": "🇪🇬 عربي", "callback_data": "lang_ar"}, {"text": "🇺🇸 English", "callback_data": "lang_en"}]]}

def disclaimer_kb(lang):
    return {"inline_keyboard": [[{"text": "✅ I Agree", "callback_data": "accept"}, {"text": "❌ I Refuse", "callback_data": "reject"}]]} if lang=="en" else {"inline_keyboard": [[{"text": "✅ موافق", "callback_data": "accept"}, {"text": "❌ مش موافق", "callback_data": "reject"}]]}
def main_kb(lang):
    if lang=="en":
        return {"inline_keyboard": [[{"text": "📚 Lessons - 50 EGP", "callback_data": "lessons"}, {"text": "🛠️ Tools - 10 EGP", "callback_data": "daily"}], [{"text": "🔒 Phone - 250 EGP", "callback_data": "prot_phone"}, {"text": "🛡️ Social - 200 EGP", "callback_data": "prot_social"}], [{"text": "🔍 Link - 100 EGP", "callback_data": "prot_link"}, {"text": "🐍 Python - 100 EGP", "callback_data": "prot_py"}], [{"text": "🔥 Full Package - 450 EGP", "callback_data": "prot_all"}], [{"text": "⚽ PES - 40 EGP", "callback_data": "prot_pes"}, {"text": "🎮 PUBG Prot - 40 EGP", "callback_data": "prot_pubg"}], [{"text": "🎮 PUBG UC Charging", "callback_data": "pubg_charge"}], [{"text": "💳 Payment", "callback_data": "payment"}, {"text": "📢 Channel", "url": "https://t.me/abdo13136"}]]}
    return {"inline_keyboard": [[{"text": "📚 الدروس - 50 ج", "callback_data": "lessons"}, {"text": "🛠️ الأدوات - 10 ج", "callback_data": "daily"}], [{"text": "🔒 حماية هاتف - 250 ج", "callback_data": "prot_phone"}, {"text": "🛡️ حماية سوشيال - 200 ج", "callback_data": "prot_social"}], [{"text": "🔍 كاشف روابط - 100 ج", "callback_data": "prot_link"}, {"text": "🐍 بايثون - 100 ج", "callback_data": "prot_py"}], [{"text": "🔥 الباقة الكاملة - 450 ج", "callback_data": "prot_all"}], [{"text": "⚽ حماية بيس - 40 ج", "callback_data": "prot_pes"}, {"text": "🎮 حماية بابجي - 40 ج", "callback_data": "prot_pubg"}], [{"text": "🎮 شحن بابجي", "callback_data": "pubg_charge"}], [{"text": "💳 طرق الدفع", "callback_data": "payment"}, {"text": "📢 قناتنا", "url": "https://t.me/abdo13136"}]]}
def pubg_kb(lang):
    if lang=="en":
        return {"inline_keyboard": [[{"text": "60 UC - 60 EGP", "callback_data": "uc60"}, {"text": "325 UC - 275 EGP", "callback_data": "uc325"}], [{"text": "660 UC - 560 EGP", "callback_data": "uc660"}, {"text": "1800 UC - 1370 EGP", "callback_data": "uc1800"}], [{"text": "3850 UC - 2730 EGP", "callback_data": "uc3850"}, {"text": "8100 UC - 5375 EGP", "callback_data": "uc8100"}], [{"text": "Season LV1-50 - 335 EGP", "callback_data": "season50"}, {"text": "Season LV1-100 - 670 EGP", "callback_data": "season100"}], [{"text": "🔙 Back", "callback_data": "menu"}]]}
    return {"inline_keyboard": [[{"text": "60 شدة - 60 ج", "callback_data": "uc60"}, {"text": "325 شدة - 275 ج", "callback_data": "uc325"}], [{"text": "660 شدة - 560 ج", "callback_data": "uc660"}, {"text": "1800 شدة - 1370 ج", "callback_data": "uc1800"}], [{"text": "3850 شدة - 2730 ج", "callback_data": "uc3850"}, {"text": "8100 شدة - 5375 ج", "callback_data": "uc8100"}], [{"text": "سيزون LV1-50 - 335 ج", "callback_data": "season50"}, {"text": "سيزون LV1-100 - 670 ج", "callback_data": "season100"}], [{"text": "🔙 رجوع", "callback_data": "menu"}]]}
def back_kb(lang):
    return {"inline_keyboard": [[{"text": "🔙 Back" if lang=="en" else "🔙 رجوع", "callback_data": "menu"}]]}
def pay_kb(lang, key):
    price = PRICES[key]
    pay_link = f"tel:*9*7*{PAY_NUMBER}*{price}%23"
    if lang=="en":
        return {"inline_keyboard": [[{"text": f"💳 Pay {price} EGP - Click Here", "url": pay_link}], [{"text": "📩 I Transferred", "callback_data": f"transferred_{key}"}, {"text": "🔙 Back", "callback_data": "menu"}]]}
    return {"inline_keyboard": [[{"text": f"💳 ادفع {price} ج - اضغط هنا", "url": pay_link}], [{"text": "📩 أنا حولت", "callback_data": f"transferred_{key}"}, {"text": "🔙 رجوع", "callback_data": "menu"}]]}
def pay_text(lang, key):
    name = NAMES_EN[key] if lang=="en" else NAMES_AR[key]; price = PRICES[key]
    if lang=="en":
        return f"{name}\n\n💰 Price: {price} EGP\n\n💳 Vodafone Cash:\n📱 {PAY_NUMBER}\n👤 {PAY_NAME}\n\n👇 Press pay link, keypad will open with my number and amount ready.\n\nThen press 'I Transferred'\n\nID: "
    return f"{name}\n\n💰 السعر: {price} ج\n\n💳 فودافون كاش:\n📱 {PAY_NUMBER}\n👤 {PAY_NAME}\n\n👇 دوس على لينك الدفع تحت، هيدخلك على لوحة المفاتيح، رقمي والسعر جاهزين.\n\nوبعد ما تحول دوس 'أنا حولت'\n\nID: "
def daily_kb(lang):
    if lang=="en":
        return {"inline_keyboard": [[{"text": "🔐 Password", "callback_data": "gen_pass"}, {"text": "📝 Text Counter", "callback_data": "count"}], [{"text": "🔁 Repeat", "callback_data": "repeat"}, {"text": "🔗 Short Link", "callback_data": "short"}], [{"text": "🌐 Translate", "callback_data": "translate"}, {"text": "😂 Joke", "callback_data": "joke"}], [{"text": "🆔 My ID", "callback_data": "myid"}, {"text": "🖼️ Link to QR", "callback_data": "qr"}], [{"text": "📥 Extract Video", "callback_data": "download"}, {"text": "🎵 Video to Audio", "callback_data": "toaudio"}], [{"text": "🗣️ Live Translate 2 People", "callback_data": "live"}], [{"text": "🔍 Check Link", "callback_data": "checklink"}, {"text": "🧮 Calculator", "callback_data": "calc"}], [{"text": "🔙 Back", "callback_data": "menu"}]]}
    return {"inline_keyboard": [[{"text": "🔐 كلمة سر", "callback_data": "gen_pass"}, {"text": "📝 عداد النصوص", "callback_data": "count"}], [{"text": "🔁 تكرار النص", "callback_data": "repeat"}, {"text": "🔗 اختصار روابط", "callback_data": "short"}], [{"text": "🌐 ترجمة", "callback_data": "translate"}, {"text": "😂 نكتة", "callback_data": "joke"}], [{"text": "🆔 ID بتاعي", "callback_data": "myid"}, {"text": "🖼️ رابط لصورة QR", "callback_data": "qr"}], [{"text": "📥 استخراج فيديو", "callback_data": "download"}, {"text": "🎵 فيديو لصوت", "callback_data": "toaudio"}], [{"text": "🗣️ ترجمة مباشرة لشخصين", "callback_data": "live"}], [{"text": "🔍 فحص الرابط", "callback_data": "checklink"}, {"text": "🧮 آلة حاسبة", "callback_data": "calc"}], [{"text": "🔙 رجوع", "callback_data": "menu"}]]}
def live_kb(lang):
    return {"inline_keyboard": [[{"text": "🇪🇬 أنا عربي - هو انجليزي", "callback_data": "live_ar_en"}, {"text": "🇺🇸 أنا انجليزي - هو عربي", "callback_data": "live_en_ar"}], [{"text": "🇪🇬 أنا عربي - هو فرنسي", "callback_data": "live_ar_fr"}, {"text": "🇫🇷 أنا فرنسي - هو عربي", "callback_data": "live_fr_ar"}], [{"text": "🛑 قفل الترجمة المباشرة", "callback_data": "live_off"}, {"text": "🔙 رجوع", "callback_data": "menu"}]]}

LESSONS = {
 "ar": {"l1": "🐍الدرس 1 - يعني ايه برمجة؟\nprint('اهلا بيك')\n\n🎥 فيديو بالعربي:\nhttps://www.youtube.com/watch?v=rfscVS0vtbw", "l2": "🐍الدرس 2 - المتغيرات\nname = 'Abdo'\n\n🎥 فيديو بالعربي:\nhttps://www.youtube.com/watch?v=rfscVS0vtbw", "l3": "🐍الدرس 3 - الشروط if\n\n🎥 فيديو بالعربي:\nhttps://www.youtube.com/watch?v=rfscVS0vtbw", "l4": "🛡️الدرس 4 - يعني ايه حماية؟\n\n🎥 فيديو حماية بالعربي:\nhttps://www.youtube.com/watch?v=YxLjf26vVFo", "l5": "🛡️الدرس 5 - كلمة سر قوية\n\n🎥 فيديو بالعربي:\nhttps://www.youtube.com/watch?v=YxLjf26vVFo"},
 "en": {"l1": "🐍 Lesson 1 - Programming\nprint('Hello')\n\n🎥 Video EN:\nhttps://www.youtube.com/watch?v=rfscVS0vtbw", "l2": "🐍 Lesson 2 - Variables\nname = 'Abdo'\n\n🎥 Video EN:\nhttps://www.youtube.com/watch?v=rfscVS0vtbw", "l3": "🐍 Lesson 3 - If\n\n🎥 Video EN:\nhttps://www.youtube.com/watch?v=rfscVS0vtbw", "l4": "🛡️ Lesson 4 - Protection\n\n🎥 Video EN:\nhttps://www.youtube.com/watch?v=3Kq1MIfTWCE", "l5": "🛡️ Lesson 5 - Password\n\n🎥 Video EN:\nhttps://www.youtube.com/watch?v=3Kq1MIfTWCE"}
}
def lessons_kb(lang):
    if lang=="en":
        return {"inline_keyboard": [[{"text": "Lesson 1", "callback_data": "l1"}, {"text": "Lesson 2", "callback_data": "l2"}], [{"text": "Lesson 3", "callback_data": "l3"}, {"text": "Lesson 4", "callback_data": "l4"}], [{"text": "Lesson 5", "callback_data": "l5"}, {"text": "🔙 Back", "callback_data": "menu"}]]}
    return {"inline_keyboard": [[{"text": "الدرس 1", "callback_data": "l1"}, {"text": "الدرس 2", "callback_data": "l2"}], [{"text": "الدرس 3", "callback_data": "l3"}, {"text": "الدرس 4", "callback_data": "l4"}], [{"text": "الدرس 5", "callback_data": "l5"}, {"text": "🔙 رجوع", "callback_data": "menu"}]]}

DISCLAIMER_AR = f"⚠️ تحذير مهم - اقراه كويس:\n\nالبوت ده للحماية والاختراق الأخلاقي فقط، مش للأذى.\n\nأي بنت هي أختك أو أمك أو مراتك أو بنتك،\nفاللي مترضيهوش على بنات الناس، مترضيهوش على أختك أو مراتك أو بنتك،\nفمتعملش حاجة حرام.\n\nأي استخدام في الشر حرام ومخالف للقانون، وانت اللي هتتحاسب عليه.\n\nانت موافق ان البتاع يشتغل ولا مش موافق؟\n\nالأدمن: {ADMIN_USER}"
DISCLAIMER_EN = f"⚠️ Warning:\n\nThis bot is for protection and ethical hacking only, not for harm.\n\nAny girl is your sister, mother, wife, or daughter.\nWhat you don't accept for other girls, don't accept for your sister, wife, or daughter.\nSo don't do anything haram.\n\nAny misuse is illegal and you are responsible.\n\nDo you agree to let it work or not?\n\nAdmin: {ADMIN_USER}"

def is_member(chat_id):
    try:
        r = requests.get(f"{API}/getChatMember", params={"chat_id": CHANNEL, "user_id": chat_id}, timeout=5).json()
        return r.get("result", {}).get("status") in ["member", "administrator", "creator"]
    except:
        return False

class handler(BaseHTTPRequestHandler):
    def do_POST(self):
        length = int(self.headers.get('Content-Length', 0))
        data = json.loads(self.rfile.read(length))
        self.send_response(200); self.end_headers()
        cb = data.get("callback_query"); msg = data.get("message")
        if cb:
            chat_id = cb["message"]["chat"]["id"]; msg_id = cb["message"]["message_id"]; d = cb.get("data","")
            if chat_id in BANNED: return
            lang = USER_LANG.get(chat_id, "ar")
            if d not in ["check", "lang_ar", "lang_en"] and chat_id != ADMIN_ID and chat_id not in ACTIVATED:
                if not is_member(chat_id):
                    kb = {"inline_keyboard": [[{"text": "📢 اشترك في القناة", "url": "https://t.me/abdo13136"}], [{"text": "✅ تحققت، اشتركت", "callback_data": "check"}]]}
                    self.edit(chat_id, msg_id, "⚠️ اشترك في القناة الأول عشان البوت يشتغل معاك 👇", kb); return
            if d == "check":
                if chat_id == ADMIN_ID or is_member(chat_id) or chat_id in ACTIVATED:
                    requests.post(f"{API}/sendMessage", json={"chat_id": chat_id, "text": "اختر لغتك / Choose your language 👇", "reply_markup": LANG_KB})
                else:
                    kb = {"inline_keyboard": [[{"text": "📢 اشترك في القناة", "url": "https://t.me/abdo13136"}], [{"text": "✅ تحققت، اشتركت", "callback_data": "check"}]]}
                    requests.post(f"{API}/sendMessage", json={"chat_id": chat_id, "text": "لسه مش مشترك، اشترك الأول 👇", "reply_markup": kb})
                return
            if d in ["lang_ar","lang_en"]:
                USER_LANG[chat_id] = "ar" if d=="lang_ar" else "en"; lang = USER_LANG[chat_id]
                self.edit(chat_id, msg_id, DISCLAIMER_AR if lang=="ar" else DISCLAIMER_EN, disclaimer_kb(lang)); return
            if d == "accept":
                ACCEPTED.add(chat_id)
                self.edit(chat_id, msg_id, "✅ تمام، انت وافقت.\n\nاختار من القايمة 👇" if lang=="ar" else "✅ You agreed.\n\nChoose 👇", main_kb(lang)); return
            if d == "reject":
                if chat_id in ACCEPTED: ACCEPTED.remove(chat_id)
                self.edit(chat_id, msg_id, "❌ انت مش موافق.\n\nالبوت مش هيشتغل معاك.\nلو غيرت رأيك دوس /start تاني ووافق." if lang=="ar" else "❌ You refused.", {"inline_keyboard": [[{"text": "🔄 ابدأ من الأول", "callback_data": "restart"}]]}); return
            if d == "restart":
                requests.post(f"{API}/sendMessage", json={"chat_id": chat_id, "text": "اختر لغتك / Choose your language 👇", "reply_markup": LANG_KB}); return
            if chat_id not in ACCEPTED and chat_id != ADMIN_ID:
                self.edit(chat_id, msg_id, "⚠️ لازم توافق على التحذير الأول.\nدوس /start" if lang=="ar" else "⚠️ You must accept first.", {"inline_keyboard": [[{"text": "🔄 ابدأ من الأول", "callback_data": "restart"}]]}); return
            if d.startswith("confirm_yes_"):
                parts = d.split("_"); uid = int(parts[2]); key = "_".join(parts[3:])
                PENDING[uid] = key; name = NAMES_AR.get(key,key); price = PRICES.get(key,0)
                if key.startswith("uc") or key.startswith("season"):
                    USER_STATE[uid] = f"pubg_id_{key}"
                    requests.post(f"{API}/sendMessage", json={"chat_id": uid, "text": f"✅ الفلوس وصلت يا بطل! 🎉\n\nالخدمة: {name}\n\nابعتلي دلوقتي الـ ID بتاع حساب بابجي عشان اشحنلك."})
                    self.edit(chat_id, msg_id, f"✅ تم تأكيد وصول {price} ج من {uid}\nمستني الـ ID بتاعه", back_kb(lang))
                else:
                    ACTIVATED.add(uid)
                    requests.post(f"{API}/sendMessage", json={"chat_id": uid, "text": f"✅ الفلوس وصلت وتم تفعيل {name}!\n\nاختار من القايمة 👇", "reply_markup": main_kb(USER_LANG.get(uid,"ar"))})
                    self.edit(chat_id, msg_id, f"✅ تم تفعيل {name} لـ {uid}", back_kb(lang))
                return
            if d.startswith("confirm_no_"):
                parts = d.split("_"); uid = int(parts[2])
                requests.post(f"{API}/sendMessage", json={"chat_id": uid, "text": "❌ الفلوس موصلتش.\n\nاتأكد انك حولت على الرقم الصح وحاول تاني."})
                self.edit(chat_id, msg_id, f"❌ قلت ان الفلوس موصلتش لـ {uid}", back_kb(lang)); return
            if d.startswith("shipped_"):
                parts = d.split("_"); uid = int(parts[1]); key = "_".join(parts[2:]); name = NAMES_AR.get(key,key)
                requests.post(f"{API}/sendMessage", json={"chat_id": uid, "text": f"✅ تم الشحن بنجاح! 🎉\n\nالخدمة: {name}\n\nافتح اللعبة وتأكد، الشدات وصلت."})
                self.edit(chat_id, msg_id, f"✅ بعتله ان تم الشحن - {name} لـ {uid}", back_kb(lang)); return
            if d.startswith("activate_"):
                if chat_id == ADMIN_ID:
                    uid = int(d.split("_")[1]); ACTIVATED.add(uid)
                    requests.post(f"{API}/sendMessage", json={"chat_id": uid, "text": "✅ تم تفعيل حسابك!", "reply_markup": main_kb(USER_LANG.get(uid,"ar"))})
                    self.edit(chat_id, msg_id, f"✅ تم تفعيل {uid}", back_kb(lang))
                return
            if d.startswith("transferred_"):
                key = d.replace("transferred_", ""); name = NAMES_AR.get(key,key) if lang=="ar" else NAMES_EN.get(key,key); price = PRICES.get(key,0)
                PENDING[chat_id] = key
                # الجديد: اطلب منه اليوزر + ID + سكرين
                if key.startswith("uc") or key.startswith("season"):
                    USER_STATE[chat_id] = f"wait_proof_{key}"
                    t = f"✅ تمام!\n\nعشان أأكد التحويل ابعتلي دلوقتي:\n\n1- الـ ID بتاع بابجي\n2- سكرين التحويل (صورة)\n\nابعت الـ ID الأول في رسالة، وبعدين ابعت صورة السكرين.\n\nمثال:\nID: 123456789" if lang=="ar" else "✅ Send your PUBG ID first, then screenshot."
                    self.edit(chat_id, msg_id, t, back_kb(lang)); return
                else:
                    USER_STATE[chat_id] = f"wait_proof_{key}"
                    t = f"✅ تمام!\n\nعشان أأكد التحويل ابعتلي دلوقتي:\n\n1- اليوزر بتاعك (مثال: @username)\n2- سكرين التحويل (صورة)\n\nابعت اليوزر الأول في رسالة، وبعدين ابعت صورة السكرين." if lang=="ar" else "✅ Send your username first, then screenshot."
                    self.edit(chat_id, msg_id, t, back_kb(lang)); return
            if d == "menu":
                self.edit(chat_id, msg_id, "اختار من القايمة 👇" if lang=="ar" else "Choose 👇", main_kb(lang)); return
            if d == "daily":
                if chat_id not in ACTIVATED:
                    self.edit(chat_id, msg_id, pay_text(lang,"daily") + str(chat_id), pay_kb(lang,"daily")); return
                self.edit(chat_id, msg_id, "🛠️ أدوات يومية - اختار أداة:" if lang=="ar" else "🛠️ Daily Tools:", daily_kb(lang)); return
            if d == "lessons":
                if chat_id not in ACTIVATED:
                    self.edit(chat_id, msg_id, pay_text(lang,"lessons") + str(chat_id), pay_kb(lang,"lessons")); return
                self.edit(chat_id, msg_id, "📚 الدروس - اختار درس:" if lang=="ar" else "📚 Lessons:", lessons_kb(lang)); return
            if d in ["l1","l2","l3","l4","l5"]:
                self.edit(chat_id, msg_id, LESSONS[lang][d], lessons_kb(lang)); return
            if d == "gen_pass":
                pw = ''.join(random.choice(string.ascii_letters+string.digits+"!@#$%") for _ in range(12))
                self.edit(chat_id, msg_id, f"🔐 كلمة السر:\n`{pw}`", daily_kb(lang)); return
            if d == "count":
                USER_STATE[chat_id]="count"; self.edit(chat_id, msg_id, "📝 ابعتلي أي نص وهعدلك حروفه وكلماته." if lang=="ar" else "📝 Send any text.", back_kb(lang)); return
            if d == "repeat":
                USER_STATE[chat_id]="repeat"; self.edit(chat_id, msg_id, "🔁 ابعتلي كده: النص | العدد\nمثال: اهلا | 3" if lang=="ar" else "🔁 Send: text | times", back_kb(lang)); return
            if d == "translate":
                USER_STATE[chat_id]="translate"; self.edit(chat_id, msg_id, "🌐 ابعتلي أي جملة وهترجمهالك." if lang=="ar" else "🌐 Send sentence.", back_kb(lang)); return
            if d == "short":
                USER_STATE[chat_id]="short"; self.edit(chat_id, msg_id, "🔗 ابعتلي اللينك الطويل." if lang=="ar" else "🔗 Send long link.", back_kb(lang)); return
            if d == "qr":
                USER_STATE[chat_id]="qr"; self.edit(chat_id, msg_id, "🖼️ ابعتلي نص أو لينك وهحوله لصورة QR." if lang=="ar" else "🖼️ Send text/link for QR.", back_kb(lang)); return
            if d == "joke":
                self.edit(chat_id, msg_id, random.choice(JOKES_AR if lang=="ar" else JOKES_EN), daily_kb(lang)); return
            if d == "myid":
                self.edit(chat_id, msg_id, f"🆔 الـ ID بتاعك:\n`{chat_id}`\n@{cb['from'].get('username','-')}", back_kb(lang)); return
            if d == "download":
                USER_STATE[chat_id]="download"; self.edit(chat_id, msg_id, "📥 ابعتلي لينك الفيديو من تيك توك / انستا / يوتيوب / فيس، وهستخرجهولك." if lang=="ar" else "📥 Send video link.", back_kb(lang)); return
            if d == "toaudio":
                USER_STATE[chat_id]="toaudio"; self.edit(chat_id, msg_id, "🎵 ابعتلي فيديو أو لينك فيديو، وهحولهولك لصوت (MP3).\n\nابعت الفيديو هنا على طول." if lang=="ar" else "🎵 Send video to convert to audio.", back_kb(lang)); return
            if d == "live":
                self.edit(chat_id, msg_id, "🗣️ ترجمة مباشرة لشخصين\n\nانت قاعد مع واحد بلغة تانية؟\nاختار انت بتتكلم ايه وهو بيتكلم ايه." if lang=="ar" else "🗣️ Live translate for 2 people.", live_kb(lang)); return
            if d.startswith("live_"):
                if d == "live_off":
                    LIVE_LANG.pop(chat_id, None); USER_STATE.pop(chat_id, None)
                    self.edit(chat_id, msg_id, "🛑 تم قفل الترجمة المباشرة." if lang=="ar" else "Stopped.", daily_kb(lang)); return
                pair = d.replace("live_", ""); my, other = pair.split("_")
                LIVE_LANG[chat_id] = (my, other); USER_STATE[chat_id] = "live_chat"
                self.edit(chat_id, msg_id, f"✅ تمام! الترجمة المباشرة اشتغلت.\n\nانت: {my} - هو: {other}\n\nابعت أي جملة، هترجمها للغة التانية على طول." if lang=="ar" else f"✅ Live translate ON: {my} <-> {other}", back_kb(lang)); return
            if d == "checklink":
                USER_STATE[chat_id]="checklink"; self.edit(chat_id, msg_id, "🔍 ابعتلي اللينك، ولو شاكك فيه متدوسش عليه." if lang=="ar" else "🔍 Send link.", back_kb(lang)); return
            if d == "calc":
                USER_STATE[chat_id]="calc"; self.edit(chat_id, msg_id, "🧮 ابعتلي عملية حسابية، مثال: 5+5*2" if lang=="ar" else "🧮 Send: 5+5*2", back_kb(lang)); return
            if d == "pubg_charge":
                self.edit(chat_id, msg_id, "🎮 شحن بابجي - اختار الباقة:" if lang=="ar" else "🎮 PUBG UC - Choose:", pubg_kb(lang)); return
            if d in ["uc60","uc325","uc660","uc1800","uc3850","uc8100","season50","season100"]:
                self.edit(chat_id, msg_id, pay_text(lang,d) + str(chat_id), pay_kb(lang,d)); return
            if d in ["prot_phone","prot_social","prot_link","prot_py","prot_all"]:
                if chat_id not in ACTIVATED:
                    self.edit(chat_id, msg_id, pay_text(lang,d) + str(chat_id), pay_kb(lang,d)); return
                name = NAMES_AR[d] if lang=="ar" else NAMES_EN[d]
                self.edit(chat_id, msg_id, f"{name}\n\n✅ انت مفعل.\nكلم الأدمن: {ADMIN_USER}" if lang=="ar" else f"{name}\n\n✅ Activated.", back_kb(lang)); return
            if d in ["prot_pes","prot_pubg"]:
                if chat_id not in ACTIVATED:
                    self.edit(chat_id, msg_id, pay_text(lang,d) + str(chat_id), pay_kb(lang,d)); return
                USER_STATE[chat_id]=d
                game = "بيس" if d=="prot_pes" else "بابجي"
                self.edit(chat_id, msg_id, f"🎮 ابعتلي لينك حساب {game} بتاعك أو الـ ID بتاعه." if lang=="ar" else f"Send your {game} link or ID.", back_kb(lang)); return
            if d == "payment":
                txt = f"💳 طرق الدفع:\n\n📱 فودافون كاش:\nالرقم: {PAY_NUMBER}\nالاسم: {PAY_NAME}\n\n💰 الأسعار:\nدروس: 50 ج\nأدوات: 10 ج\nحماية هاتف: 250 ج\nحماية سوشيال: 200 ج\nكاشف روابط: 100 ج\nبايثون: 100 ج\nباقة كاملة: 450 ج\nحماية بيس: 40 ج\nحماية بابجي: 40 ج\nشحن بابجي: زي ما هو" if lang=="ar" else f"💳 Payment:\n\n📱 Vodafone Cash: {PAY_NUMBER} - {PAY_NAME}"
                self.edit(chat_id, msg_id, txt, back_kb(lang)); return
            return
        if msg:
            chat_id = msg["chat"]["id"]; text = msg.get("text","")
            if chat_id in BANNED: return
            # استقبال سكرين التحويل (صورة)
            if msg.get("photo"):
                state = USER_STATE.get(chat_id, "")
                if state.startswith("wait_screenshot_"):
                    key = state.replace("wait_screenshot_", "")
                    name = NAMES_AR.get(key,key); price = PRICES.get(key,0)
                    kb = {"inline_keyboard": [[{"text": "✅ اه وصلت", "callback_data": f"confirm_yes_{chat_id}_{key}"}, {"text": "❌ لا موصلتش", "callback_data": f"confirm_no_{chat_id}_{key}"}]]}
                    photo_id = msg["photo"][-1]["file_id"]
                    # ابعت السكرين للأدمن مع اليوزر والـ ID
                    requests.post(f"{API}/sendPhoto", json={"chat_id": ADMIN_ID, "photo": photo_id, "caption": f"💰 سكرين تحويل جديد!\n\nالخدمة: {name}\nالسعر: {price} ج\nاليوزر: @{msg['from'].get('username','-')}\nID: `{chat_id}`\n\nالفلوس وصلت ولا لا؟", "reply_markup": kb})
                    USER_STATE.pop(chat_id, None)
                    requests.post(f"{API}/sendMessage", json={"chat_id": chat_id, "text": "✅ تمام! بعت السكرين للأدمن.\n\nاستنى شوية، لو الفلوس وصلت هيأكدلك."}); return
                if USER_STATE.get(chat_id) == "toaudio" and msg.get("video"):
                    pass
                if msg.get("video") and USER_STATE.get(chat_id) == "toaudio":
                    requests.post(f"{API}/sendMessage", json={"chat_id": chat_id, "text": "🎵 تمام، استلمت الفيديو.\n\nبحوله لصوت دلوقتي...", "reply_markup": daily_kb(USER_LANG.get(chat_id,"ar"))}); return
            if msg.get("video") and USER_STATE.get(chat_id) == "toaudio":
                requests.post(f"{API}/sendMessage", json={"chat_id": chat_id, "text": "🎵 تمام، استلمت الفيديو.\n\nبحوله لصوت دلوقتي... (في النسخة الكاملة هيتبعتلك ملف MP3)", "reply_markup": daily_kb(USER_LANG.get(chat_id,"ar"))}); return
            if chat_id == ADMIN_ID and text.startswith("/setprice"):
                try:
                    _, key, price = text.split(); PRICES[key] = int(price)
                    requests.post(f"{API}/sendMessage", json={"chat_id": chat_id, "text": f"✅ تم تعديل سعر {key} لـ {price} ج"})
                except:
                    requests.post(f"{API}/sendMessage", json={"chat_id": chat_id, "text": "اكتب كده:\n/setprice prot_phone 250"})
                return
            if chat_id == ADMIN_ID and text.startswith("/setpay"):
                try:
                    global PAY_NUMBER
                    PAY_NUMBER = text.split()[1]
                    requests.post(f"{API}/sendMessage", json={"chat_id": chat_id, "text": f"✅ تم تغيير رقم الكاش لـ {PAY_NUMBER}"})
                except: pass
                return
            if chat_id == ADMIN_ID and text.startswith("/setpayname"):
                try:
                    global PAY_NAME
                    PAY_NAME = text.split(maxsplit=1)[1]
                    requests.post(f"{API}/sendMessage", json={"chat_id": chat_id, "text": f"✅ تم تغيير اسم الكاش لـ {PAY_NAME}"})
                except: pass
                return
            if chat_id == ADMIN_ID and text.startswith("/addjoke"):
                try:
                    JOKES_AR.append(text.split(maxsplit=1)[1])
                    requests.post(f"{API}/sendMessage", json={"chat_id": chat_id, "text": "✅ تم اضافة النكتة"})
                except: pass
                return
            if chat_id == ADMIN_ID and text == "/helpadmin":
                requests.post(f"{API}/sendMessage", json={"chat_id": chat_id, "text": "👑 أوامر المطور:\n\n/setprice prot_phone 250\n/setpay 01000000000\n/setpayname Ahmed\n/addjoke النكتة\n/activate ID\n/ban ID\n/unban ID\n/confirm ID"}); return
            if text.startswith("/activate") and chat_id == ADMIN_ID:
                try:
                    uid = int(text.split()[1]); ACTIVATED.add(uid)
                    requests.post(f"{API}/sendMessage", json={"chat_id": uid, "text": "✅ تم تفعيل حسابك!", "reply_markup": main_kb(USER_LANG.get(uid,"ar"))})
                    requests.post(f"{API}/sendMessage", json={"chat_id": chat_id, "text": f"✅ تم تفعيل {uid}"})
                except: pass
                return
            if text.startswith("/confirm") and chat_id == ADMIN_ID:
                try:
                    uid = int(text.split()[1]); key = PENDING.get(uid, "uc60")
                    USER_STATE[uid] = f"pubg_id_{key}"
                    requests.post(f"{API}/sendMessage", json={"chat_id": uid, "text": "✅ الفلوس وصلت! ابعت ID بابجي"})
                    requests.post(f"{API}/sendMessage", json={"chat_id": chat_id, "text": f"✅ تم تأكيد الدفع لـ {uid}"})
                except: pass
                return
            if text.startswith("/ban") and chat_id == ADMIN_ID:
                try:
                    uid = int(text.split()[1]); BANNED.add(uid)
                    if uid in ACTIVATED: ACTIVATED.remove(uid)
                    requests.post(f"{API}/sendMessage", json={"chat_id": chat_id, "text": f"🚫 تم حظر {uid}"})
                    requests.post(f"{API}/sendMessage", json={"chat_id": uid, "text": f"🚫 تم حظرك.\nكلم الأدمن: {ADMIN_USER}"})
                except: pass
                return
            if text.startswith("/unban") and chat_id == ADMIN_ID:
                try:
                    uid = int(text.split()[1]); BANNED.discard(uid)
                    requests.post(f"{API}/sendMessage", json={"chat_id": chat_id, "text": f"✅ تم فك حظر {uid}"})
                except: pass
                return
            if text == "/start":
                if chat_id == ADMIN_ID:
                    requests.post(f"{API}/sendMessage", json={"chat_id": chat_id, "text": "أهلا بيك يا مطور 👑\nكل حاجة مفتوحة ليك\n\nعشان تعدل أي حاجة ابعت /helpadmin", "reply_markup": main_kb("ar")})
                    return
                if chat_id not in ACTIVATED and not is_member(chat_id):
                    kb = {"inline_keyboard": [[{"text": "📢 اشترك في القناة", "url": "https://t.me/abdo13136"}], [{"text": "✅ تحققت، اشتركت", "callback_data": "check"}]]}
                    requests.post(f"{API}/sendMessage", json={"chat_id": chat_id, "text": "⚠️ اشترك في القناة الأول عشان البوت يشتغل معاك 👇", "reply_markup": kb}); return
                requests.post(f"{API}/sendMessage", json={"chat_id": chat_id, "text": "اختر لغتك / Choose your language 👇", "reply_markup": LANG_KB}); return
            if chat_id not in ACCEPTED and chat_id != ADMIN_ID:
                requests.post(f"{API}/sendMessage", json={"chat_id": chat_id, "text": "⚠️ لازم توافق على التحذير الأول.\nدوس /start"}); return
            state = USER_STATE.get(chat_id, ""); lang = USER_LANG.get(chat_id,"ar")
            # استقبال اليوزر / ID قبل السكرين
            if state.startswith("wait_proof_"):
                key = state.replace("wait_proof_", ""); name = NAMES_AR.get(key,key)
                # خزن اللي بعته واطلب السكرين
                USER_STATE[chat_id] = f"wait_screenshot_{key}"
                # ابعت للأدمن اليوزر / ID اللي بعته
                is_uc = key.startswith("uc") or key.startswith("season")
                label = "ID بابجي" if is_uc else "اليوزر"
                requests.post(f"{API}/sendMessage", json={"chat_id": ADMIN_ID, "text": f"📩 {label} جديد:\n\nالخدمة: {name}\n{label}: `{text}`\nاليوزر: @{msg['from'].get('username','-')}\nID التليجرام: `{chat_id}`\n\nمستني السكرين..."})
                requests.post(f"{API}/sendMessage", json={"chat_id": chat_id, "text": f"✅ تمام! استلمت {label}: `{text}`\n\nدلوقتي ابعت صورة سكرين التحويل 📸"}); return
            if state.startswith("pubg_id_"):
                USER_STATE.pop(chat_id, None); key = state.replace("pubg_id_", ""); name = NAMES_AR.get(key, key)
                kb = {"inline_keyboard": [[{"text": "✅ تم الشحن - ابعتله", "callback_data": f"shipped_{chat_id}_{key}"}]]}
                requests.post(f"{API}/sendMessage", json={"chat_id": ADMIN_ID, "text": f"🚀 اشحن دلوقتي!\n\nالخدمة: {name}\nالسعر: {PRICES.get(key)} ج\n\nID بابجي - دوس عليه يتنسخ:\n`{text}`\n\nمن: `{chat_id}`\n\nبعد ما تشحن دوس 'تم الشحن' تحت.", "reply_markup": kb})
                requests.post(f"{API}/sendMessage", json={"chat_id": chat_id, "text": f"⏳ جاري شحن {name}...\n\nالـ ID: `{text}`\n\nهتوصلك الشدات في خلال دقايق.", "reply_markup": back_kb(lang)}); return
            if state == "live_chat":
                my, other = LIVE_LANG.get(chat_id, ("ar","en"))
                try:
                    has_ar = any('\u0600' <= c <= '\u06FF' for c in text)
                    src = my if has_ar else other; dst = other if has_ar else my
                    r = requests.get("https://api.mymemory.translated.net/get", params={"q": text, "langpair": f"{src}|{dst}"}, timeout=10).json()
                    tr = r.get("responseData", {}).get("translatedText", text)
                    requests.post(f"{API}/sendMessage", json={"chat_id": chat_id, "text": f"🗣️ ترجمة مباشرة:\n\nانت قلت: {text}\n\nباللغة التانية: {tr}", "reply_markup": daily_kb(lang)})
                except:
                    requests.post(f"{API}/sendMessage", json={"chat_id": chat_id, "text": "مش قادر اترجم دلوقتي", "reply_markup": daily_kb(lang)})
                return
            if state == "count":
                USER_STATE.pop(chat_id, None)
                requests.post(f"{API}/sendMessage", json={"chat_id": chat_id, "text": f"📝 النتيجة:\n🔤 الحروف: {len(text)}\n🔤 من غير مسافات: {len(text.replace(' ',''))}\n📄 الكلمات: {len(text.split())}", "reply_markup": daily_kb(lang)}); return
            if state == "repeat":
                USER_STATE.pop(chat_id, None)
                try:
                    tp, n = text.rsplit("|", 1); n = int(n.strip()); out = (tp.strip() + "\n") * min(n, 20)
                    requests.post(f"{API}/sendMessage", json={"chat_id": chat_id, "text": out, "reply_markup": daily_kb(lang)})
                except:
                    requests.post(f"{API}/sendMessage", json={"chat_id": chat_id, "text": "ابعت كده: النص | العدد", "reply_markup": daily_kb(lang)})
                return
            if state == "translate":
                USER_STATE.pop(chat_id, None)
                try:
                    r = requests.get("https://api.mymemory.translated.net/get", params={"q": text, "langpair": "ar|en" if lang=="ar" else "en|ar"}, timeout=10).json()
                    tr = r.get("responseData", {}).get("translatedText", "مش قادر اترجم دلوقتي")
                    requests.post(f"{API}/sendMessage", json={"chat_id": chat_id, "text": f"🌐 الترجمة:\n{tr}", "reply_markup": daily_kb(lang)})
                except:
                    requests.post(f"{API}/sendMessage", json={"chat_id": chat_id, "text": "مش قادر اترجم دلوقتي", "reply_markup": daily_kb(lang)})
                return
            if state == "short":
                USER_STATE.pop(chat_id, None)
                try:
                    r = requests.get(f"https://is.gd/create.php?format=simple&url={text}", timeout=10).text
                    requests.post(f"{API}/sendMessage", json={"chat_id": chat_id, "text": f"🔗 اللينك المختصر:\n{r}", "reply_markup": daily_kb(lang)})
                except:
                    requests.post(f"{API}/sendMessage", json={"chat_id": chat_id, "text": "اللينك مش صحيح", "reply_markup": daily_kb(lang)})
                return
            if state == "qr":
                USER_STATE.pop(chat_id, None)
                qr_url = f"https://api.qrserver.com/v1/create-qr-code/?size=300x300&data={requests.utils.quote(text)}"
                requests.post(f"{API}/sendPhoto", json={"chat_id": chat_id, "photo": qr_url, "caption": "🖼️ الـ QR بتاعك", "reply_markup": daily_kb(lang)}); return
            if state == "download":
                USER_STATE.pop(chat_id, None)
                requests.post(f"{API}/sendMessage", json={"chat_id": chat_id, "text": f"📥 استلمت لينك الفيديو:\n{text}\n\n🎬 جاري استخراج الفيديو...\n\nافتح اللينك ده وحمله:\nhttps://ssstik.io/en?url={requests.utils.quote(text)}", "reply_markup": daily_kb(lang)}); return
            if state == "toaudio":
                USER_STATE.pop(chat_id, None)
                requests.post(f"{API}/sendMessage", json={"chat_id": chat_id, "text": f"🎵 استلمت:\n{text}\n\nبحوله لصوت MP3...", "reply_markup": daily_kb(lang)}); return
            if state == "checklink":
                USER_STATE.pop(chat_id, None)
                bad = ["free", "gift", "win", "hack", "crack", "bit.ly"]; sus = any(b in text.lower() for b in bad)
                t = "⚠️ لينك مشكوك فيه! متدوسش عليه." if sus else "✅ اللينك شكله تمام، بس برضو خلي بالك."
                requests.post(f"{API}/sendMessage", json={"chat_id": chat_id, "text": f"🔍 {text}\n\n{t}", "reply_markup": daily_kb(lang)}); return
            if state == "calc":
                USER_STATE.pop(chat_id, None)
                try:
                    res = eval(text, {"__builtins__": {}})
                    requests.post(f"{API}/sendMessage", json={"chat_id": chat_id, "text": f"🧮 النتيجة: {res}", "reply_markup": daily_kb(lang)})
                except:
                    requests.post(f"{API}/sendMessage", json={"chat_id": chat_id, "text": "عملية غلط، جرب: 5+5*2", "reply_markup": daily_kb(lang)})
                return
            if state in ["prot_pes","prot_pubg"]:
                USER_STATE.pop(chat_id, None); game = "بيس" if state=="prot_pes" else "بابجي"
                requests.post(f"{API}/sendMessage", json={"chat_id": ADMIN_ID, "text": f"🎮 طلب حماية {game}\nمن: `{chat_id}`\n@{msg['from'].get('username','')}\nالحساب - دوس يتنسخ:\n`{text}`"})
                requests.post(f"{API}/sendMessage", json={"chat_id": chat_id, "text": f"✅ تم ارسال حساب {game} للأدمن، هيتفعلك الحماية ويكلمك.", "reply_markup": back_kb(lang)}); return
    def edit(self, chat_id, msg_id, text, kb):
        requests.post(f"{API}/editMessageText", json={"chat_id": chat_id, "message_id": msg_id, "text": text, "reply_markup": kb})
    def check_member(self, chat_id):
        if chat_id in BANNED: return
        if chat_id in ACTIVATED:
            lang = USER_LANG.get(chat_id,"ar")
            requests.post(f"{API}/sendMessage", json={"chat_id": chat_id, "text": "✅ انت مضاف من الأدمن، أهلا بيك 🎉\n\nاختار 👇" if lang=="ar" else "✅ Added by admin.", "reply_markup": main_kb(lang)})
            return
        r = requests.get(f"{API}/getChatMember", params={"chat_id": CHANNEL, "user_id": chat_id}).json()
        status = r.get("result", {}).get("status", "left")
        if status in ["member", "administrator", "creator"]:
            lang = USER_LANG.get(chat_id,"ar")
            requests.post(f"{API}/sendMessage", json={"chat_id": chat_id, "text": (DISCLAIMER_AR + "\n\nاختار 👇") if lang=="ar" else (DISCLAIMER_EN + "\n\nChoose 👇"), "reply_markup": main_kb(lang)})
        else:
            kb = {"inline_keyboard": [[{"text": "📢 اشترك في القناة", "url": "https://t.me/abdo13136"}, {"text": "✅ تحققت، اشتركت", "callback_data": "check"}]]}
            requests.post(f"{API}/sendMessage", json={"chat_id": chat_id, "text": "اشترك الأول 👇 / Subscribe first 👇", "reply_markup": kb})
    def do_GET(self):
        self.send_response(200); self.end_headers(); self.wfile.write(b"Bot is working")
