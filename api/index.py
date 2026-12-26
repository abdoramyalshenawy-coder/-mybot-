import os, json, requests
from http.server import BaseHTTPRequestHandler

TOKEN = os.environ.get("BOT_TOKEN")
CHANNEL = "@abdo13136"
API = f"https://api.telegram.org/bot{TOKEN}"

MAIN_KB = {"inline_keyboard": [
    [{"text": "📚 دروس بايثون", "callback_data": "lessons"}],
    [{"text": "🛡️ أدوات الاختراق الأخلاقي", "callback_data": "tools"}],
    [{"text": "💰 أسعار الكورس", "callback_data": "price"}],
    [{"text": "📢 قناتنا", "url": "https://t.me/abdo13136"}]
]}
BACK_KB = {"inline_keyboard": [[{"text": "🔙 رجوع للقايمة", "callback_data": "menu"}]]}

class handler(BaseHTTPRequestHandler):
    def do_POST(self):
        length = int(self.headers.get('Content-Length', 0))
        data = json.loads(self.rfile.read(length))
        self.send_response(200); self.end_headers()
        cb = data.get("callback_query")
        msg = data.get("message")
        if cb:
            chat_id = cb["message"]["chat"]["id"]
            msg_id = cb["message"]["message_id"]
            d = cb.get("data", "")
            if d == "check":
                self.check_member(chat_id)
                return
            r = requests.get(f"{API}/getChatMember", params={"chat_id": CHANNEL, "user_id": chat_id}).json()
            status = r.get("result", {}).get("status", "left")
            if status not in ["member", "administrator", "creator"]:
                self.check_member(chat_id)
                return
            if d == "menu":
                self.edit(chat_id, msg_id, "أهلا بيك 👇 اختار:", MAIN_KB)
            elif d == "lessons":
                self.edit(chat_id, msg_id, "📚 دروس بايثون:\n\n1- أساسيات بايثون\n2- بايثون في الأمن السيبراني\n3- عمل أدوات فحص للحماية", BACK_KB)
            elif d == "tools":
                self.edit(chat_id, msg_id, "🛡️ أدوات هتتعلمها:\n\n• Nmap - فحص الشبكات وحمايتها\n• Wireshark - تحليل الشبكة\n• أدوات بايثون لحماية موقعك", BACK_KB)
            elif d == "price":
                self.edit(chat_id, msg_id, "💰 أسعار الكورس:\n\nقولي الأسعار اللي عايزها وأنا أعدلها", BACK_KB)
            return
        if msg:
            chat_id = msg["chat"]["id"]
            text = msg.get("text", "")
            if text == "/start":
                self.check_member(chat_id)

    def edit(self, chat_id, msg_id, text, kb):
        requests.post(f"{API}/editMessageText", json={"chat_id": chat_id, "message_id": msg_id, "text": text, "reply_markup": kb})

    def check_member(self, chat_id):
        r = requests.get(f"{API}/getChatMember", params={"chat_id": CHANNEL, "user_id": chat_id}).json()
        status = r.get("result", {}).get("status", "left")
        if status in ["member", "administrator", "creator"]:
            requests.post(f"{API}/sendMessage", json={"chat_id": chat_id, "text": "✅ تمام، انت اشتركت في القناة\nأهلا بيك في البوت 🎉\n\nاختار من القايمة 👇", "reply_markup": MAIN_KB})
        else:
            kb = {"inline_keyboard": [[{"text": "📢 اشترك في القناة", "url": "https://t.me/abdo13136"}], [{"text": "✅ تحققت، اشتركت", "callback_data": "check"}]]}
            requests.post(f"{API}/sendMessage", json={"chat_id": chat_id, "text": "عشان تستخدم البوت لازم تشترك في قناتنا الأول 👇", "reply_markup": kb})

    def do_GET(self):
        self.send_response(200); self.end_headers(); self.wfile.write(b"Bot is working")
