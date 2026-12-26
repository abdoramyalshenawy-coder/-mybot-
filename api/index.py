import os, json, requests
from http.server import BaseHTTPRequestHandler
TOKEN = os.environ.get("BOT_TOKEN")
CHANNEL = "@abdo13136"
API = f"https://api.telegram.org/bot{TOKEN}"
class handler(BaseHTTPRequestHandler):
    def do_POST(self):
        length = int(self.headers.get('Content-Length', 0))
        data = json.loads(self.rfile.read(length))
        msg = data.get("message") or data.get("callback_query", {}).get("message")
        if not msg:
            self.send_response(200); self.end_headers(); return
        chat_id = msg["chat"]["id"]
        text = data.get("message", {}).get("text", "")
        cb = data.get("callback_query")
        if cb and cb.get("data") == "check":
            self.check_member(chat_id)
            self.send_response(200); self.end_headers(); return
        if text == "/start":
            self.check_member(chat_id)
        self.send_response(200); self.end_headers()
    def check_member(self, chat_id):
        r = requests.get(f"{API}/getChatMember", params={"chat_id": CHANNEL, "user_id": chat_id}).json()
        status = r.get("result", {}).get("status", "left")
        if status in ["member", "administrator", "creator"]:
            requests.post(f"{API}/sendMessage", json={"chat_id": chat_id, "text": "✅ تمام، انت اشتركت في القناة\nأهلا بيك في البوت 🎉"})
        else:
            kb = {"inline_keyboard": [[{"text": "📢 اشترك في القناة", "url": "https://t.me/abdo13136"}], [{"text": "✅ تحققت، اشتركت", "callback_data": "check"}]]}
            requests.post(f"{API}/sendMessage", json={"chat_id": chat_id, "text": "عشان تستخدم البوت لازم تشترك في قناتنا الأول 👇", "reply_markup": kb})
    def do_GET(self):
        self.send_response(200); self.end_headers(); self.wfile.write(b"Bot is working")
