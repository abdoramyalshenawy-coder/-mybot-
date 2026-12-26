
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
USER_LANG = {}

LANG_KB = {"inline_keyboard": [
    [{"text": "🇪🇬 عربي", "callback_data": "lang_ar"}],
    [{"text": "🇺🇸 English", "callback_data": "lang_en"}]
]}

def main_kb(lang):
    if lang == "en":
        return {"inline_keyboard": [
            [{"text": "🛠️ Daily Tools", "callback_data": "daily"}],
            [{"text": "📚 Lessons - 100 Lessons", "callback_data": "lessons"}],
            [{"text": "🔒 Full Phone Protection - 300 EGP", "callback_data": "prot_phone"}],
            [{"text": "🛡️ Social Media Protection - 250 EGP", "callback_data": "prot_social"}],
            [{"text": "🔍 Link Checker - 150 EGP", "callback_data": "prot_link"}],
            [{"text": "🐍 Python for Protection - 150 EGP", "callback_data": "prot_py"}],
            [{"text": "⚽ PES Account Protection", "callback_data": "prot_pes"}],
            [{"text": "🔥 Full Package - 500 EGP", "callback_data": "prot_all"}],
            [{"text": "💳 Payment", "callback_data": "payment"}],
            [{"text": "📢 Channel", "url": "https://t.me/abdo13136"}]
        ]}
    return {"inline_keyboard": [
        [{"text": "🛠️ أدوات يومية", "callback_data": "daily"}],
        [{"text": "📚 الدروس - 100 درس", "callback_data": "lessons"}],
        [{"text": "🔒 حماية الهاتف الكامل - 300 ج", "callback_data": "prot_phone"}],
        [{"text": "🛡️ حماية السوشيال ميديا - 250 ج", "callback_data": "prot_social"}],
        [{"text": "🔍 كاشف الروابط الملغومة - 150 ج", "callback_data": "prot_link"}],
        [{"text": "🐍 كورس بايثون للحماية - 150 ج", "callback_data": "prot_py"}],
        [{"text": "⚽ حماية حساب بيس", "callback_data": "prot_pes"}],
        [{"text": "🔥 الباقة الكاملة - 500 ج", "callback_data": "prot_all"}],
        [{"text": "💳 طرق الدفع", "callback_data": "payment"}],
        [{"text": "📢 قناتنا", "url": "https://t.me/abdo13136"}]
    ]}

def back_kb(lang):
    t = "🔙 Back" if lang=="en" else "🔙 رجوع"
    return {"inline_keyboard": [[{"text": t, "callback_data": "menu"}]]}

def daily_kb(lang):
    if lang=="en":
        return {"inline_keyboard": [
            [{"text": "🔐 Strong Password", "callback_data": "gen_pass"}],
            [{"text": "🌐 Translate", "callback_data": "translate"}],
            [{"text": "🔗 Short Link", "callback_data": "short"}],
            [{"text": "📷 Make QR", "callback_data": "qr"}],
            [{"text": "🔍 Check Link", "callback_data": "checklink"}],
            [{"text": "🔙 Back", "callback_data": "menu"}]
        ]}
    return {"inline_keyboard": [
        [{"text": "🔐 توليد كلمة سر قوية", "callback_data": "gen_pass"}],
        [{"text": "🌐 ترجمة", "callback_data": "translate"}],
        [{"text": "🔗 اختصار الروابط", "callback_data": "short"}],
        [{"text": "📷 انشاء باركود QR", "callback_data": "qr"}],
        [{"text": "🔍 فحص الرابط", "callback_data": "checklink"}],
        [{"text": "🔙 رجوع", "callback_data": "menu"}]
    ]}

LESSONS = {
 "ar": {
  "l1": "🐍 الدرس 1 - يعني ايه برمجة؟\nالبرمجة هي انك تدي أوامر للكمبيوتر.\nمثال: print('اهلا')\n🎥 فيديو عربي:\nhttps://www.youtube.com/watch?v=rfscVS0vtbw",
  "l2": "🐍 الدرس 2 - المتغيرات\nالمتغير زي صندوق بتحط فيه قيمة.\nمثال: name = 'Abdo'\n🎥 فيديو:\nhttps://www.youtube.com/watch?v=rfscVS0vtbw",
  "l3": "🐍 الدرس 3 - الشروط if\nلو الشرط صح اعمل كده، لو غلط اعمل كده.\n🎥 فيديو:\nhttps://www.youtube.com/watch?v=rfscVS0vtbw",
  "l4": "🛡️ الدرس 4 - يعني ايه حماية؟\nالحماية هي انك تقفل الثغرات قبل ما حد يستغلها.\n🎥 فيديو حماية عربي:\nhttps://www.youtube.com/watch?v=YxLjf26vVFo",
  "l5": "🛡️ الدرس 5 - كلمة سر قوية\nلازم تكون طويلة، فيها حروف وأرقام ورموز، ومختلفة لكل حساب.\n🎥 فيديو:\nhttps://www.youtube.com/watch?v=YxLjf26vVFo",
 },
 "en": {
  "l1": "🐍 Lesson 1 - What is Programming?\nProgramming is giving orders to computer.\nExample: print('Hello')\n🎥 Video EN:\nhttps://www.youtube.com/watch?v=rfscVS0vtbw",
  "l2": "🐍 Lesson 2 - Variables\nVariable is like a box to store value.\nExample: name = 'Abdo'\n🎥 Video:\nhttps://www.youtube.com/watch?v=rfscVS0vtbw",
  "l3": "🐍 Lesson 3 - If Conditions\nIf condition true do this, else do that.\n🎥 Video:\nhttps://www.youtube.com/watch?v=rfscVS0vtbw",
  "l4": "🛡️ Lesson 4 - What is Protection?\nProtection means closing gaps before anyone uses them.\n🎥 Video EN:\nhttps://www.youtube.com/watch?v=3Kq1MIfTWCE",
  "l5": "🛡️ Lesson 5 - Strong Password\nMust be long, with letters, numbers, symbols, different for each account.\n🎥 Video:\nhttps://www.youtube.com/watch?v=3Kq1MIfTWCE",
 }
}

def lessons_kb(lang):
    if lang=="en":
        return {"inline_keyboard": [
            [{"text": "Lesson 1 - Programming", "callback_data": "l1"}],
            [{"text": "Lesson 2 - Variables", "callback_data": "l2"}],
            [{"text": "Lesson 3 - If", "callback_data": "l3"}],
            [{"text": "Lesson 4 - Protection", "callback_data": "l4"}],
            [{"text": "Lesson 5 - Password", "callback_data": "l5"}],
            [{"text": "🔙 Back", "callback_data": "menu"}]
        ]}
    return {"inline_keyboard": [
        [{"text": "الدرس 1 - يعني ايه برمجة", "callback_data": "l1"}],
        [{"text": "الدرس 2 - المتغيرات", "callback_data": "l2"}],
        [{"text": "الدرس 3 - الشروط", "callback_data": "l3"}],
        [{"text": "الدرس 4 - الحماية", "callback_data": "l4"}],
        [{"text": "الدرس 5 - كلمة سر قوية", "callback_data": "l5"}],
        [{"text": "🔙 رجوع", "callback_data": "menu"}]
    ]}

DISCLAIMER_AR = f"⚠️ تنبيه مهم قبل ما تبدأ:\n\nالبوت ده للحماية والاختراق الأخلاقي فقط، مش للأذى.\n\nافتكر: أختك، أمك، مراتك، بنتك، صاحبتك...\nترضى حد يعمل فيهم كده؟ أكيد لأ.\nفـ متعملش في بنات الناس اللي مترضاهوش على أهل بيتك.\n\nأي استخدام في الشر، ده حرام ومخالف للقانون، وانت اللي هتتحاسب عليه، احنا ملناش دعوة بيه.\n\nلو عندك مشكلة كلم الأدمن: {ADMIN_USER}"
DISCLAIMER_EN = f"⚠️ Important Warning:\n\nThis bot is for protection and ethical hacking only, not for harm.\n\nRemember: your sister, mother, wife, daughter...\nDon't do to others what you don't accept for your family.\n\nAny misuse is illegal and you are responsible.\n\nAdmin: {ADMIN_USER}"

class handler(BaseHTTPRequestHandler):
    def do_POST(self):
        length = int(self.headers.get('Content-Length', 0))
        data = json.loads(self.rfile.read(length))
        self.send_response(200); self.end_headers()
        cb = data.get("callback_query"); msg = data.get("message")
        if cb:
            chat_id = cb["message"]["chat"]["id"]; msg_id = cb["message"]["message_id"]; d = cb.get("data","")
            if chat_id in BANNED:
                return
            lang = USER_LANG.get(chat_id, "ar")
            if d in ["lang_ar","lang_en"]:
                USER_LANG[chat_id] = "ar" if d=="lang_ar" else "en"
                lang = USER_LANG[chat_id]
                txt = DISCLAIMER_AR if lang=="ar" else DISCLAIMER_EN
                txt += "\n\nاختار 👇" if lang=="ar" else "\n\nChoose 👇"
                self.edit(chat_id, msg_id, txt, main_kb(lang)); return
            if d == "check":
                self.check_member(chat_id); return
            if d.startswith("activate_"):
                if chat_id == ADMIN_ID:
                    uid = int(d.split("_")[1]); ACTIVATED.add(uid)
                    requests.post(f"{API}/sendMessage", json={"chat_id": uid, "text": "✅ تم تفعيل حسابك!", "reply_markup": main_kb(USER_LANG.get(uid,"ar"))})
                    self.edit(chat_id, msg_id, f"✅ تم تفعيل {uid}", back_kb(lang))
                return
            if d == "request":
                kb = {"inline_keyboard": [[{"text": "✅ تفعيل المستخدم ده", "callback_data": f"activate_{chat_id}"}]]}
                requests.post(f"{API}/sendMessage", json={"chat_id": ADMIN_ID, "text": f"🔔 طلب تفعيل\nID: {chat_id}\n@{cb['from'].get('username','')}", "reply_markup": kb})
                t = "✅ تم ارسال طلب التفعيل للأدمن." if lang=="ar" else "✅ Request sent to admin."
                self.edit(chat_id, msg_id, t, back_kb(lang)); return
            if d == "menu":
                t = "اختار من القايمة 👇" if lang=="ar" else "Choose 👇"
                self.edit(chat_id, msg_id, t, main_kb(lang)); return
            if d == "daily":
                t = "🛠️ أدوات يومية:" if lang=="ar" else "🛠️ Daily Tools:"
                self.edit(chat_id, msg_id, t, daily_kb(lang)); return
            if d == "lessons":
                t = "📚 الدروس - أول 10 دروس (هنكمل لحد 100):" if lang=="ar" else "📚 Lessons - First 10 (we will complete to 100):"
                self.edit(chat_id, msg_id, t, lessons_kb(lang)); return
            if d in ["l1","l2","l3","l4","l5"]:
                self.edit(chat_id, msg_id, LESSONS[lang][d], back_kb(lang)); return
            if d == "gen_pass":
                pw = ''.join(random.choice(string.ascii_letters+string.digits+"!@#$%") for _ in range(12))
                self.edit(chat_id, msg_id, f"🔐 كلمة السر:\n`{pw}`", back_kb(lang)); return
            if d == "translate":
                t = "🌐 ابعتلي أي جملة وهترجمهالك." if lang=="ar" else "🌐 Send me any sentence to translate."
                self.edit(chat_id, msg_id, t, back_kb(lang)); return
            if d == "short":
                t = "🔗 ابعتلي اللينك الطويل." if lang=="ar" else "🔗 Send long link."
                self.edit(chat_id, msg_id, t, back_kb(lang)); return
            if d == "qr":
                t = "📷 ابعتلي نص أو لينك وهعملك QR." if lang=="ar" else "📷 Send text/link for QR."
                self.edit(chat_id, msg_id, t, back_kb(lang)); return
            if d == "checklink":
                t = "🔍 ابعتلي اللينك، ولو شاكك فيه متدوسش عليه." if lang=="ar" else "🔍 Send link, if suspicious don't click."
                self.edit(chat_id, msg_id, t, back_kb(lang)); return
            if d in ["prot_phone","prot_social","prot_link","prot_py","prot_pes","prot_all"]:
                titles_ar = {"prot_phone":"🔒 حماية الهاتف الكامل - 300 ج","prot_social":"🛡️ حماية السوشيال ميديا - 250 ج","prot_link":"🔍 كاشف الروابط - 150 ج","prot_py":"🐍 كورس بايثون - 150 ج","prot_pes":"⚽ حماية حساب بيس","prot_all":"🔥 الباقة الكاملة - 500 ج"}
                titles_en = {"prot_phone":"🔒 Full Phone Protection - 300 EGP","prot_social":"🛡️ Social Protection - 250 EGP","prot_link":"🔍 Link Checker - 150 EGP","prot_py":"🐍 Python Course - 150 EGP","prot_pes":"⚽ PES Protection","prot_all":"🔥 Full Package - 500 EGP"}
                title = titles_ar[d] if lang=="ar" else titles_en[d]
                if chat_id not in ACTIVATED:
                    kb = {"inline_keyboard": [[{"text": "💳 طرق الدفع" if lang=="ar" else "💳 Payment", "callback_data": "payment"}], [{"text": "📩 طلب تفعيل" if lang=="ar" else "📩 Request Activation", "callback_data": "request"}], [{"text": "🔙 رجوع" if lang=="ar" else "🔙 Back", "callback_data": "menu"}]]}
                    txt = f"{title}\n\n🔒 مقفولة.\n1- حول فودافون كاش\n2- ابعت صورة التحويل في القناة\n3- دوس طلب تفعيل\n\nID: {chat_id}" if lang=="ar" else f"{title}\n\n🔒 Locked.\n1- Pay Vodafone Cash\n2- Send screenshot in channel\n3- Request activation\n\nID: {chat_id}"
                    self.edit(chat_id, msg_id, txt, kb); return
                else:
                    txt = f"{title}\n\n✅ انت مفعل.\nكلم الأدمن: {ADMIN_USER}" if lang=="ar" else f"{title}\n\n✅ Activated.\nAdmin: {ADMIN_USER}"
                    self.edit(chat_id, msg_id, txt, back_kb(lang)); return
            if d == "payment":
                txt = f"💳 طرق الدفع:\n\n📱 فودافون كاش:\nالرقم: {PAY_NUMBER}\nالاسم: {PAY_NAME}\n\n💰 الأسعار:\nحماية الهاتف: 300 ج\nحماية سوشيال: 250 ج\nكاشف روابط: 150 ج\nبايثون: 150 ج\nالباقة الكاملة: 500 ج\n\nبعد التحويل ابعت الصورة في القناة:\nhttps://t.me/abdo13136" if lang=="ar" else f"💳 Payment:\n\n📱 Vodafone Cash:\nNumber: {PAY_NUMBER}\nName: {PAY_NAME}\n\n💰 Prices:\nPhone: 300 EGP\nSocial: 250 EGP\nLink: 150 EGP\nPython: 150 EGP\nFull: 500 EGP\n\nSend screenshot in channel:\nhttps://t.me/abdo13136"
                self.edit(chat_id, msg_id, txt, back_kb(lang)); return
            return
        if msg:
            chat_id = msg["chat"]["id"]; text = msg.get("text","")
            if chat_id in BANNED:
                return
            if text.startswith("/activate") and chat_id == ADMIN_ID:
                try:
                    uid = int(text.split()[1]); ACTIVATED.add(uid)
                    requests.post(f"{API}/sendMessage", json={"chat_id": uid, "text": "✅ تم تفعيل حسابك!", "reply_markup": main_kb(USER_LANG.get(uid,"ar"))})
                    requests.post(f"{API}/sendMessage", json={"chat_id": chat_id, "text": f"✅ تم تفعيل {uid}"})
                except: pass
                return
            if text.startswith("/ban") and chat_id == ADMIN_ID:
                try:
                    uid = int(text.split()[1]); BANNED.add(uid)
                    if uid in ACTIVATED: ACTIVATED.remove(uid)
                    requests.post(f"{API}/sendMessage", json={"chat_id": chat_id, "text": f"🚫 تم حظر {uid}"})
                    requests.post(f"{API}/sendMessage", json={"chat_id": uid, "text": f"🚫 تم حظرك من البوت.\nكلم الأدمن: {ADMIN_USER}"})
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
                    requests.post(f"{API}/sendMessage", json={"chat_id": chat_id, "text": "أهلا بيك يا مطور 👑\nكل حاجة مفتوحة ليك، من غير اشتراك ولا دفع", "reply_markup": main_kb("ar")})
                    return
                requests.post(f"{API}/sendMessage", json={"chat_id": chat_id, "text": "اختر لغتك / Choose your language 👇", "reply_markup": LANG_KB}); return
    def edit(self, chat_id, msg_id, text, kb):
        requests.post(f"{API}/editMessageText", json={"chat_id": chat_id, "message_id": msg_id, "text": text, "reply_markup": kb})
    def check_member(self, chat_id):
        if chat_id in BANNED:
            return
        if chat_id in ACTIVATED:
            lang = USER_LANG.get(chat_id,"ar")
            txt = "✅ انت مضاف من الأدمن، أهلا بيك 🎉\n\nاختار 👇" if lang=="ar" else "✅ Added by admin, welcome 🎉\n\nChoose 👇"
            requests.post(f"{API}/sendMessage", json={"chat_id": chat_id, "text": txt, "reply_markup": main_kb(lang)})
            return
        r = requests.get(f"{API}/getChatMember", params={"chat_id": CHANNEL, "user_id": chat_id}).json()
        status = r.get("result", {}).get("status", "left")
        if status in ["member", "administrator", "creator"]:
            lang = USER_LANG.get(chat_id,"ar")
            txt = (DISCLAIMER_AR + "\n\nاختار 👇") if lang=="ar" else (DISCLAIMER_EN + "\n\nChoose 👇")
            requests.post(f"{API}/sendMessage", json={"chat_id": chat_id, "text": txt, "reply_markup": main_kb(lang)})
        else:
            kb = {"inline_keyboard": [[{"text": "📢 اشترك في القناة", "url": "https://t.me/abdo13136"}], [{"text": "✅ تحققت، اشتركت", "callback_data": "check"}]]}
            requests.post(f"{API}/sendMessage", json={"chat_id": chat_id, "text": "اشترك الأول 👇 / Subscribe first 👇", "reply_markup": kb})
    def do_GET(self):
        self.send_response(200); self.end_headers(); self.wfile.write(b"Bot is working")
