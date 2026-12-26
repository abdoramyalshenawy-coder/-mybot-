import os
import json
import urllib.request
import urllib.parse
from http.server import BaseHTTPRequestHandler

# حط التوكن بتاعك هنا بدل اللي موجود
TOKEN = "9230179554:AAF-hww9_nn6tXtwhNIjRJF4jteRrWddaFA"
# لو حاطط التوكن في Vercel في Env اسمه BOT_TOKEN هياخده لوحده
if os.environ.get("BOT_TOKEN"):
    TOKEN = os.environ.get("BOT_TOKEN")

ADMIN_ID = 0  # حط الايدي بتاعك هنا لو عايز لوحة تحكم

# الاعدادات - بنعدلها من غير global
CONFIG = {
    "PAY_NUMBER": "01000000000",
    "PAY_NAME": "عبدو",
}

# الطلبات - بتتحفظ طول ما السيرفر شغال
ORDERS = {}
USER_STATE = {}

API = f"https://api.telegram.org/bot{TOKEN}"

def api(method, data):
    try:
        req = urllib.request.Request(
            API + "/" + method,
            data=json.dumps(data).encode(),
            headers={"Content-Type": "application/json"},
        )
        with urllib.request.urlopen(req, timeout=10) as r:
            return json.loads(r.read().decode())
    except Exception as e:
        print("API ERROR:", e)
        return {}

def send(chat_id, text, reply_markup=None):
    d = {"chat_id": chat_id, "text": text, "parse_mode": "HTML"}
    if reply_markup:
        d["reply_markup"] = reply_markup
    return api("sendMessage", d)

def main_kb():
    return {
        "keyboard": [
            [{"text": "🛒 اطلب"} , {"text": "💳 طرق الدفع"}],
            [{"text": "📦 طلباتي"} , {"text": "📞 الدعم"}],
        ],
        "resize_keyboard": True
    }

def start_msg():
    return (
        "👋 <b>أهلاً بيك في المتجر</b>\n\n"
        "🛒 اطلب من الزرار تحت\n"
        "💳 شوف طرق الدفع\n"
        "📦 تابع طلباتك\n\n"
        "دوس <b>🛒 اطلب</b> عشان تبدأ"
    )

def handle_update(upd):
    msg = upd.get("message") or upd.get("edited_message")
    if not msg:
        return
    chat_id = msg["chat"]["id"]
    text = (msg.get("text") or "").strip()
    user_id = msg["from"]["id"]

    # حالة انتظار رقم التحويل / تعديل الدفع
    state = USER_STATE.get(user_id, "")

    if text == "/start":
        USER_STATE[user_id] = ""
        send(chat_id, start_msg(), main_kb())
        return

    if text == "🛒 اطلب":
        USER_STATE[user_id] = "wait_order"
        send(chat_id, "📝 اكتب طلبك كده:\n\nمثال:\n<code>تيشيرت اسود مقاس L - 2 قطعة</code>\n\nواكتب اسمك ورقمك وعنوانك", main_kb())
        return

    if text == "💳 طرق الدفع":
        send(chat_id, f"💳 <b>طرق الدفع</b>\n\n📱 فودافون كاش:\n<code>{CONFIG['PAY_NUMBER']}</code>\n👤 الاسم: {CONFIG['PAY_NAME']}\n\nبعد التحويل ابعت صورة التحويل هنا", main_kb())
        return

    if text == "📦 طلباتي":
        my = [o for o in ORDERS.values() if o["user_id"] == user_id]
        if not my:
            send(chat_id, "📦 مفيش طلبات لسه.\nدوس 🛒 اطلب عشان تعمل اول طلب", main_kb())
        else:
            t = "📦 <b>طلباتك:</b>\n\n"
            for o in my[-5:]:
                t += f"#{o['id']} - {o['text'][:40]} - {o['status']}\n"
            send(chat_id, t, main_kb())
        return

    if text == "📞 الدعم":
        send(chat_id, "📞 للدعم ابعت رسالتك هنا وهنرد عليك في اسرع وقت ❤️", main_kb())
        return

    # امر الادمن لتغيير رقم الدفع
    if text.startswith("/setpay"):
        parts = text.split()
        if len(parts) >= 2:
            CONFIG["PAY_NUMBER"] = parts[1]
            if len(parts) >= 3:
                CONFIG["PAY_NAME"] = " ".join(parts[2:])
            send(chat_id, f"✅ تم تحديث الدفع:\n{CONFIG['PAY_NUMBER']} - {CONFIG['PAY_NAME']}", main_kb())
        else:
            send(chat_id, "اكتب كده:\n<code>/setpay 01000000000 الاسم</code>", main_kb())
        return

    if state == "wait_order":
        oid = len(ORDERS) + 1
        ORDERS[oid] = {"id": oid, "user_id": user_id, "text": text, "status": "⏳ قيد المراجعة"}
        USER_STATE[user_id] = ""
        send(chat_id, f"✅ تم استلام طلبك رقم <b>#{oid}</b>\n\n{text}\n\nهنكلمك للتأكيد ❤️", main_kb())
        if ADMIN_ID:
            send(ADMIN_ID, f"🔔 طلب جديد #{oid}\nمن: {user_id}\n{text}")
        return

    # اي رسالة عادية
    send(chat_id, "تمام وصلت ✅\nدوس 🛒 اطلب عشان تعمل طلب جديد", main_kb())

class handler(BaseHTTPRequestHandler):
    def do_GET(self):
        self.send_response(200)
        self.send_header("Content-Type", "text/plain")
        self.end_headers()
        self.wfile.write(b"Bot is working")

    def do_POST(self):
        try:
            length = int(self.headers.get("Content-Length", 0))
            body = self.rfile.read(length).decode()
            upd = json.loads(body) if body else {}
            handle_update(upd)
        except Exception as e:
            print("ERROR:", e)
        self.send_response(200)
        self.send_header("Content-Type", "application/json")
        self.end_headers()
        self.wfile.write(b'{"ok":true}')

    def log_message(self, format, *args):
        return
