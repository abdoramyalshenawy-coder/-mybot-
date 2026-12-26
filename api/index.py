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
PENDING_UC = {}

PRICES = {"daily": 50, "lessons": 100, "prot_phone": 300, "prot_social": 250, "prot_link": 150, "prot_py": 150, "prot_all": 500, "prot_pes": 200, "prot_pubg": 200, "uc60": 60, "uc325": 275, "uc660": 560, "uc1800": 1370, "uc3850": 2730, "uc8100": 5375, "season50": 335, "season100": 670}
NAMES_AR = {"daily": "🛠️ الأدوات", "lessons": "📚 الدروس", "prot_phone": "🔒 حماية الهاتف", "prot_social": "🛡️ حماية السوشيال", "prot_link": "🔍 كاشف الروابط", "prot_py": "🐍 بايثون", "prot_all": "🔥 الباقة الكاملة", "prot_pes": "⚽ حماية بيس", "prot_pubg": "🎮 حماية بابجي", "uc60": "🎮 60 شدة", "uc325": "🎮 325 شدة", "uc660": "🎮 660 شدة", "uc1800": "🎮 1800 شدة", "uc3850": "🎮 3850 شدة", "uc8100": "🎮 8100 شدة", "season50": "🎮 سيزون LV1-50", "season100": "🎮 سيزون LV1-100"}
NAMES_EN = {"daily": "🛠️ Tools", "lessons": "📚 Lessons", "prot_phone": "🔒 Phone", "prot_social": "🛡️ Social", "prot_link": "🔍 Link", "prot_py": "🐍 Python", "prot_all": "🔥 Full", "prot_pes": "⚽ PES", "prot_pubg": "🎮 PUBG", "uc60": "🎮 60 UC", "uc325": "🎮 325 UC", "uc660": "🎮 660 UC", "uc1800": "🎮 1800 UC", "uc3850": "🎮 3850 UC", "uc8100": "🎮 8100 UC", "season50": "🎮 Season LV1-50", "season100": "🎮 Season LV1-100"}
JOKES_AR = ["😂 مرة واحد محشش راح للدكتور قاله بنسى كتير، قاله من امتى؟ قاله من امتى ايه؟", "😂 مرة واحد بخيل ابنه قاله عايز 10 جنيه، قاله ليه 5؟ خد جنيه وخلاص!"]
JOKES_EN = ["😂 Why did the programmer quit? He didn't get arrays!", "😂 What do you call a fish without eyes? A fsh!"]
LANG_KB = {"inline_keyboard": [[{"text": "🇪🇬 عربي", "callback_data": "lang_ar"}, {"text": "🇺🇸 English", "callback_data": "lang_en"}]]}

def disclaimer_kb(lang):
    return {"inline_keyboard": [[{"text": "✅ I Agree", "callback_data": "accept"}, {"text": "❌ I Refuse", "callback_data": "reject"}]]} if lang=="en" else {"inline_keyboard": [[{"text": "✅ موافق", "callback_data": "accept"}, {"text": "❌ رفض", "callback_data": "reject"}]]}

def main_kb(lang):
    if lang=="en":
        return {"inline_keyboard": [[{"text": "📚 Lessons - 100 EGP", "callback_data": "lessons"}, {"text": "🛠️ Tools - 50 EGP", "callback_data": "daily"}], [{"text": "🔒 Phone - 300 EGP", "callback_data": "prot_phone"}, {"text": "🛡️ Social - 250 EGP", "callback_data": "prot_social"}], [{"text": "🔍 Link - 150 EGP", "callback_data": "prot_link"}, {"text": "🐍 Python - 150 EGP", "callback_data": "prot_py"}], [{"text": "🔥 Full Package - 500 EGP", "callback_data": "prot_all"}], [{"text": "⚽ PES - 200 EGP", "callback_data": "prot_pes"}, {"text": "🎮 PUBG Prot - 200 EGP", "callback_data": "prot_pubg"}], [{"text": "🎮 شحن بابجي - PUBG UC", "callback_data": "pubg_charge"}], [{"text": "💳 Payment", "callback_data": "payment"}, {"text": "📢 Channel", "url": "https://t.me/abdo13136"}]]}
    return {"inline_keyboard": [[{"text": "📚 الدروس - 100 ج", "callback_data": "lessons"}, {"text": "🛠️ الأدوات - 50 ج", "callback_data": "daily"}], [{"text": "🔒 حماية هاتف - 300 ج", "callback_data": "prot_phone"}, {"text": "🛡️ حماية سوشيال - 250 ج", "callback_data": "prot_social"}], [{"text": "🔍 كاشف روابط - 150 ج", "callback_data": "prot_link"}, {"text": "🐍 بايثون - 150 ج", "callback_data": "prot_py"}], [{"text": "🔥 الباقة الكاملة - 500 ج", "callback_data": "prot_all"}], [{"text": "⚽ حماية بيس - 200 ج", "callback_data": "prot_pes"}, {"text": "🎮 حماية بابجي - 200 ج", "callback_data": "prot_pubg"}], [{"text": "🎮 شحن بابجي", "callback_data": "pubg_charge"}], [{"text": "💳 طرق الدفع", "callback_data": "payment"}, {"text": "📢 قناتنا", "url": "https://t.me/abdo13136"}]]}

def pubg_kb(lang):
    if lang=="en":
        return {"inline_keyboard": [[{"text": "60 UC - 60 EGP", "callback_data": "uc60"}, {"text": "325 UC - 275 EGP", "callback_data": "uc325"}], [{"text": "660 UC - 560 EGP", "callback_data": "uc660"}, {"text": "1800 UC - 1370 EGP", "callback_data": "uc1800"}], [{"text": "3850 UC - 2730 EGP", "callback_data": "uc3850"}, {"text": "8100 UC - 5375 EGP", "callback_data": "uc8100"}], [{"text": "Season LV1-50 - 335 EGP", "callback_data": "season50"}, {"text": "Season LV1-100 - 670 EGP", "callback_data": "season100"}], [{"text": "🔙 Back", "callback_data": "menu"}]]}
    return {"inline_keyboard": [[{"text": "60 شدة - 60 ج", "callback_data": "uc60"}, {"text": "325 شدة - 275 ج", "callback_data": "uc325"}], [{"text": "660 شدة - 560 ج", "callback_data": "uc660"}, {"text": "1800 شدة - 1370 ج", "callback_data": "uc1800"}], [{"text": "3850 شدة - 2730 ج", "callback_data": "uc3850"}, {"text": "8100 شدة - 5375 ج", "callback_data": "uc8100"}], [{"text": "سيزون LV1-50 - 335 ج", "callback_data": "season50"}, {"text": "سيزون LV1-100 - 670 ج", "callback_data": "season100"}], [{"text": "🔙 رجوع", "callback_data": "menu"}]]}

def back_kb(lang):
    return {"inline_keyboard": [[{"text": "🔙 Back" if lang=="en" else "🔙 رجوع", "callback_data": "menu"}]]}
def pay_kb(lang, key):
    return {"inline_keyboard": [[{"text": "📩 I Paid" if lang=="en" else "📩 أنا دفعت", "callback_data": f"request_{key}"}, {"text": "🔙 Back" if lang=="en" else "🔙 رجوع", "callback_data": "menu"}]]}
def pay_text(lang, key):
    name = NAMES_EN[key] if lang=="en" else NAMES_AR[key]; price = PRICES[key]
    if lang=="en":
        return f"{name}\n\n💰 Price: {price} EGP\n\n💳 Vodafone Cash:\n📱 {PAY_NUMBER}\n👤 {PAY_NAME}\n\n1- Transfer {price} EGP\n2- Screenshot\n3- Press I Paid\n\nID: "
    return f"{name}\n\n💰 السعر: {price} ج\n\n💳 حول على فودافون كاش:\n📱 {PAY_NUMBER}\n👤 {PAY_NAME}\n\n1- حول {price} ج على الرقم ده\n2- خد سكرين\n3- دوس أنا دفعت\n\nID: "
def daily_kb(lang):
    if lang=="en":
        return {"inline_keyboard": [[{"text": "🔐 Password", "callback_data": "gen_pass"}, {"text": "📝 Text Counter", "callback_data": "count"}], [{"text": "🔁 Repeat", "callback_data": "repeat"}, {"text": "🔗 Short Link", "callback_data": "short"}], [{"text": "🌐 Translate", "callback_data": "translate"}, {"text": "😂 Joke", "callback_data": "joke"}], [{"text": "🆔 My ID", "callback_data": "myid"}, {"text": "🖼️ Link to QR", "callback_data": "qr"}], [{"text": "📥 Download Video", "callback_data": "download"}, {"text": "🔍 Check Link", "callback_data": "checklink"}], [{"text": "🧮 Calculator", "callback_data": "calc"}, {"text": "🔙 Back", "callback_data": "menu"}]]}
    return {"inline_keyboard": [[{"text": "🔐 كلمة سر", "callback_data": "gen_pass"}, {"text": "📝 عداد النصوص", "callback_data": "count"}], [{"text": "🔁 تكرار النص", "callback_data": "repeat"}, {"text": "🔗 اختصار روابط", "callback_data": "short"}], [{"text": "🌐 ترجمة", "callback_data": "translate"}, {"text": "😂 نكتة", "callback_data": "joke"}], [{"text": "🆔 ID بتاعي", "callback_data": "myid"}, {"text": "🖼️ رابط لصورة QR", "callback_data": "qr"}], [{"text": "📥 تحميل فيديو", "callback_data": "download"}, {"text": "🔍 فحص الرابط", "callback_data": "checklink"}], [{"text": "🧮 آلة حاسبة", "callback_data": "calc"}, {"text": "🔙 رجوع", "callback_data": "menu"}]]}

LESSONS = {
 "ar": {"l1": "🐍الدرس 1 - يعني ايه برمجة؟\nprint('اهلا بيك')\n\n🎥 فيديو بالعربي:\nhttps://www.youtube.com/watch?v=rfscVS0vtbw", "l2": "🐍الدرس 2 - المتغيرات\nname = 'Abdo'\n\n🎥 فيديو بالعربي:\nhttps://www.youtube.com/watch?v=rfscVS0vtbw", "l3": "🐍الدرس 3 - الشروط if\n\n🎥 فيديو بالعربي:\nhttps://www.youtube.com/watch?v=rfscVS0vtbw", "l4": "🛡️الدرس 4 - يعني ايه حماية؟\n\n🎥 فيديو حماية بالعربي:\nhttps://www.youtube.com/watch?v=YxLjf26vVFo", "l5": "🛡️الدرس 5 - كلمة سر قوية\n\n🎥 فيديو بالعربي:\nhttps://www.youtube.com/watch?v=YxLjf26vVFo"},
 "en": {"l1": "🐍 Lesson 1 - Programming\nprint('Hello')\n\n🎥 Video EN:\nhttps://www.youtube.com/watch?v=rfscVS0vtbw", "l2": "🐍 Lesson 2 - Variables\nname = 'Abdo'\n\n🎥 Video EN:\nhttps://www.youtube.com/watch?v=rfscVS0vtbw", "l3": "🐍 Lesson 3 - If\n\n🎥 Video EN:\nhttps://www.youtube.com/watch?v=rfscVS0vtbw", "l4": "🛡️ Lesson 4 - Protection\n\n🎥 Video EN:\nhttps://www.youtube.com/watch?v=3Kq1MIfTWCE", "l5": "🛡️ Lesson 5 - Password\n\n🎥 Video EN:\nhttps://www.youtube.com/watch?v=3Kq1MIfTWCE"}
}
def lessons_kb(lang):
    if lang=="en":
        return {"inline_keyboard": [[{"text": "Lesson 1", "callback_data": "l1"}, {"text": "Lesson 2", "callback_data": "l2"}], [{"text": "Lesson 3", "callback_data": "l3"}, {"text": "Lesson 4", "callback_data": "l4"}], [{"text": "Lesson 5", "callback_data": "l5"}, {"text": "🔙 Back", "callback_data": "menu"}]]}
    return {"inline_keyboard": [[{"text": "الدرس 1", "callback_data": "l1"}, {"text": "الدرس 2", "callback_data": "l2"}], [{"text": "الدرس 3", "callback_data": "l3"}, {"text": "الدرس 4", "callback_data": "l4"}], [{"text": "الدرس 5", "callback_data": "l5"}, {"text": "🔙 رجوع", "callback_data": "menu"}]]}

DISCLAIMER_AR = f"⚠️ تحذير مهم - اقراه كويس:\n\nالبوت ده للحماية والاختراق الأخلاقي فقط، مش للأذى.\n\nافتكر: أختك، أمك، مراتك، بنتك...\nترضى حد يعمل فيهم كده؟ أكيد لأ.\nفـ متعملش في بنات الناس اللي مترضاهوش على أهل بيتك.\n\nأي استخدام في الشر حرام ومخالف للقانون، وانت اللي هتتحاسب عليه.\n\nهل انت موافق؟\n\nالأدمن: {ADMIN_USER}"
DISCLAIMER_EN = f"⚠️ Warning:\n\nThis bot is for protection and ethical hacking only, not for harm.\n\nRemember: your sister, mother, wife, daughter...\nDon't do to others what you don't accept for your family.\n\nAny misuse is illegal and you are responsible.\n\nDo you agree?\n\nAdmin: {ADMIN_USER}"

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
            if d in ["lang_ar","lang_en"]:
                USER_LANG[chat_id] = "ar" if d=="lang_ar" else "en"; lang = USER_LANG[chat_id]
                self.edit(chat_id, msg_id, DISCLAIMER_AR if lang=="ar" else DISCLAIMER_EN, disclaimer_kb(lang)); return
            if d == "accept":
                ACCEPTED.add(chat_id)
                self.edit(chat_id, msg_id, "✅ تمام، انت وافقت.\n\nاختار من القايمة 👇" if lang=="ar" else "✅ You agreed.\n\nChoose 👇", main_kb(lang)); return
            if d == "reject":
                if chat_id in ACCEPTED: ACCEPTED.remove(chat_id)
                self.edit(chat_id, msg_id, "❌ انت رفضت الشروط.\n\nالبوت مش هيشتغل معاك.\nلو غيرت رأيك دوس /start تاني ووافق." if lang=="ar" else "❌ You refused.\n\nBot will not work.", {"inline_keyboard": [[{"text": "🔄 ابدأ من الأول", "callback_data": "restart"}]]}); return
            if d == "restart":
                requests.post(f"{API}/sendMessage", json={"chat_id": chat_id, "text": "اختر لغتك / Choose your language 👇", "reply_markup": LANG_KB}); return
            if chat_id not in ACCEPTED and chat_id != ADMIN_ID:
                self.edit(chat_id, msg_id, "⚠️ لازم توافق على التحذير الأول.\nدوس /start" if lang=="ar" else "⚠️ You must accept first.", {"inline_keyboard": [[{"text": "🔄 ابدأ من الأول", "callback_data": "restart"}]]}); return
            if d == "check":
                self.check_member(chat_id); return
            if d.startswith("activate_"):
                if chat_id == ADMIN_ID:
                    uid = int(d.split("_")[1]); ACTIVATED.add(uid)
                    requests.post(f"{API}/sendMessage", json={"chat_id": uid, "text": "✅ تم تفعيل حسابك!", "reply_markup": main_kb(USER_LANG.get(uid,"ar"))})
                    self.edit(chat_id, msg_id, f"✅ تم تفعيل {uid}", back_kb(lang))
                return
            if d.startswith("request"):
                parts = d.split("_"); key = parts[1] if len(parts)>1 else "prot_all"
                name = NAMES_AR.get(key,key) if lang=="ar" else NAMES_EN.get(key,key); price = PRICES.get(key, 0)
                if key.startswith("uc") or key.startswith("season"):
                    PENDING_UC[chat_id] = key
                    requests.post(f"{API}/sendMessage", json={"chat_id": ADMIN_ID, "text": f"💰 طلب شحن بابجي جديد\nالخدمة: {name}\nالسعر: {price} ج\nID: {chat_id}\n@{cb['from'].get('username','')}\n\nلو الفلوس وصلت ابعت:\n/confirm {chat_id}"})
                    t = f"✅ تم ارسال طلب الشحن.\nالخدمة: {name}\nالسعر: {price} ج\n\nحول على:\n📱 {PAY_NUMBER}\n👤 {PAY_NAME}\n\nواستنى الأدمن يأكد وصول الفلوس." if lang=="ar" else "✅ Request sent, wait for admin."
                    self.edit(chat_id, msg_id, t, back_kb(lang)); return
                kb = {"inline_keyboard": [[{"text": "✅ تفعيل المستخدم ده", "callback_data": f"activate_{chat_id}"}]]}
                requests.post(f"{API}/sendMessage", json={"chat_id": ADMIN_ID, "text": f"🔔 طلب تفعيل\nالخدمة: {name}\nالسعر: {price} ج\nID: {chat_id}\n@{cb['from'].get('username','')}", "reply_markup": kb})
                t = f"✅ تم ارسال طلب التفعيل.\nالخدمة: {name}\nالسعر: {price} ج\nاستنى الأدمن يفعلك." if lang=="ar" else f"✅ Request sent.\nService: {name}\nPrice: {price} EGP"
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
                USER_STATE[chat_id]="download"; self.edit(chat_id, msg_id, "📥 ابعتلي لينك الفيديو من تيك توك / انستا / يوتيوب / فيس." if lang=="ar" else "📥 Send video link.", back_kb(lang)); return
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
                txt = f"💳 طرق الدفع:\n\n📱 فودافون كاش:\nالرقم: {PAY_NUMBER}\nالاسم: {PAY_NAME}\n\n💰 الأسعار:\nدروس: 100 ج\nأدوات: 50 ج\nحماية هاتف: 300 ج\nحماية سوشيال: 250 ج\nكاشف روابط: 150 ج\nبايثون: 150 ج\nباقة كاملة: 500 ج\nحماية بيس: 200 ج\nحماية بابجي: 200 ج\nشحن بابجي: من 60 لـ 5375 ج\n\nبعد التحويل ابعت الصورة في القناة:\nhttps://t.me/abdo13136" if lang=="ar" else f"💳 Payment:\n\n📱 Vodafone Cash: {PAY_NUMBER} - {PAY_NAME}\n\nPrices: Lessons 100, Tools 50, Phone 300, Social 250, Link 150, Python 150, Full 500, PES 200, PUBG 200"
                self.edit(chat_id, msg_id, txt, back_kb(lang)); return
            return
        if msg:
            chat_id = msg["chat"]["id"]; text = msg.get("text","")
            if chat_id in BANNED: return
            if text.startswith("/activate") and chat_id == ADMIN_ID:
                try:
                    uid = int(text.split()[1]); ACTIVATED.add(uid)
                    requests.post(f"{API}/sendMessage", json={"chat_id": uid, "text": "✅ تم تفعيل حسابك!", "reply_markup": main_kb(USER_LANG.get(uid,"ar"))})
                    requests.post(f"{API}/sendMessage", json={"chat_id": chat_id, "text": f"✅ تم تفعيل {uid}"})
                except: pass
                return
            if text.startswith("/confirm") and chat_id == ADMIN_ID:
                try:
                    uid = int(text.split()[1]); key = PENDING_UC.get(uid, "uc60"); name = NAMES_AR.get(key, key)
                    USER_STATE[uid] = f"pubg_id_{key}"
                    requests.post(f"{API}/sendMessage", json={"chat_id": uid, "text": f"✅ الفلوس وصلت يا بطل! 🎉\n\nالخدمة: {name}\n\nابعتلي دلوقتي الـ ID بتاع حساب بابجي عشان اشحنلك."})
                    requests.post(f"{API}/sendMessage", json={"chat_id": chat_id, "text": f"✅ تم تأكيد الدفع لـ {uid} - مستني الـ ID بتاعه"})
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
                    requests.post(f"{API}/sendMessage", json={"chat_id": chat_id, "text": "أهلا بيك يا مطور 👑\nكل حاجة مفتوحة ليك", "reply_markup": main_kb("ar")})
                    return
                requests.post(f"{API}/sendMessage", json={"chat_id": chat_id, "text": "اختر لغتك / Choose your language 👇", "reply_markup": LANG_KB}); return
            if chat_id not in ACCEPTED and chat_id != ADMIN_ID:
                requests.post(f"{API}/sendMessage", json={"chat_id": chat_id, "text": "⚠️ لازم توافق على التحذير الأول.\nدوس /start"}); return
            state = USER_STATE.get(chat_id, ""); lang = USER_LANG.get(chat_id,"ar")
            if state.startswith("pubg_id_"):
                USER_STATE.pop(chat_id, None); key = state.replace("pubg_id_", ""); name = NAMES_AR.get(key, key)
                requests.post(f"{API}/sendMessage", json={"chat_id": ADMIN_ID, "text": f"🚀 اشحن دلوقتي!\nالخدمة: {name}\nالسعر: {PRICES.get(key)} ج\nID بابجي: {text}\nمن: {chat_id}\n@{msg['from'].get('username','')}"})
                requests.post(f"{API}/sendMessage", json={"chat_id": chat_id, "text": f"⏳ جاري شحن {name}...\n\nالـ ID: {text}\n\nهتوصلك الشدات في خلال دقايق، افتح اللعبة وتأكد.", "reply_markup": back_kb(lang)}); return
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
                requests.post(f"{API}/sendMessage", json={"chat_id": chat_id, "text": f"📥 لينك الفيديو:\n{text}\n\nافتحه في متصفح وحمله، أو ابعته للأدمن: {ADMIN_USER}", "reply_markup": daily_kb(lang)}); return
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
                requests.post(f"{API}/sendMessage", json={"chat_id": ADMIN_ID, "text": f"🎮 طلب حماية {game}\nمن: {chat_id}\n@{msg['from'].get('username','')}\nالحساب:\n{text}"})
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
