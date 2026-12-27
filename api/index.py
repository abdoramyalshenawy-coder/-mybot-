import os,re,json,random,requests
from datetime import date
from http.server import BaseHTTPRequestHandler
TOKEN=os.environ.get("BOT_TOKEN","");GKEY=os.environ.get("GEMINI_KEY","")
AID=int(os.environ.get("ADMIN_ID","0") or 0);API=f"https://api.telegram.org/bot{TOKEN}"
BAN=set();ACC=set();USERS=set();FEATURES={};POINTS={};DAILY={};NAMES={}
def send(cid,text,kb=None):
 d={"chat_id":cid,"text":text}
 if kb:d["reply_markup"]=kb
 requests.post(f"{API}/sendMessage",json=d,timeout=20)
def main_kb(cid):
 rows=[
 [{"text":"🤖 كلم مايا","callback_data":"كلم مايا"},{"text":"📚 الدروس","callback_data":"الدروس"}],
 [{"text":"🎮 ببجي","callback_data":"ببجي"},{"text":"🎁 اليومي","callback_data":"اليومي"}],
 [{"text":"💳 الدفع والاشتراك","callback_data":"الدفع والاشتراك"},{"text":"👤 حسابي","callback_data":"حسابي"}],
 [{"text":"🛡 الحماية","callback_data":"الحماية"},{"text":"🌐 الترجمة","callback_data":"الترجمة"}],
 [{"text":"👣 الخطوات","callback_data":"الخطوات"},{"text":"✏️ تغيير الاسم","callback_data":"تغيير الاسم"}]]
 for x in FEATURES:rows.append([{"text":x,"callback_data":x[:60]}])
 if cid==AID:rows.append([{"text":"⚙️ الأدمن","callback_data":"الأدمن"}])
 return {"inline_keyboard":rows}
def gemini(prompt):
 try:
  r=requests.post(f"https://generativelanguage.googleapis.com/v1beta/models/gemini-2.5-flash:generateContent?key={GKEY}",json={"contents":[{"parts":[{"text":prompt}]}]},timeout=30).json()
  if "candidates" not in r:return "فيه مشكلة: "+str(r)[:300]
  return r["candidates"][0]["content"]["parts"][0]["text"]
 except Exception as e:return "حصلت مشكلة: "+str(e)[:200]
def talk(text):
 return gemini("انت مايا. المطور والقائد بتاعك هو الأدمن اللي بيكلمك، صاحب البوت. احترميه وقولي حاضر لما يطلب خاصية. رد بالعامية المصرية وباختصار.\n"+text)
def run_feature(name):
 return gemini(f"انت خاصية اسمها {name} جوه بوت. المستخدم داس زرارها. قدم محتواها على طول بالعامية المصرية وباختصار من غير أسئلة.")
LESSONS={"إنجليزي":"🇬🇧 Hello = مرحبًا\nThank you = شكرًا","فرنساوي":"🇫🇷 Bonjour = صباح الخير\nMerci = شكرًا","ألماني":"🇩🇪 Hallo = مرحبًا\nDanke = شكرًا","إسباني":"🇪🇸 Hola = مرحبًا\nGracias = شكرًا","ياباني":"🇯🇵 こんにちは = مرحبًا\nありがとう = شكرًا"}
def lessons_kb():
 return {"inline_keyboard":[[{"text":x,"callback_data":x}] for x in LESSONS]}
def pubg_kb():
 return {"inline_keyboard":[[{"text":"🎯 حساسية ببجي","callback_data":"حساسية ببجي"}],[{"text":"🔫 أفضل سلاح","callback_data":"أفضل سلاح"}],[{"text":"💡 نصائح ببجي","callback_data":"نصائح ببجي"}]]}
def amaya(cid,text):
 t=text.lower().strip();orig=text.strip();USERS.add(cid)
 if cid==AID and t.startswith("2323"):
  n=re.findall(r'\d+',t[4:])
  if n:u=int(n[0]);BAN.add(u);return f"حاضر ✅ حظرت {u}",main_kb(cid)
  return "حاضر، ابعت الرقم",main_kb(cid)
 if cid==AID and t.startswith("3434"):
  rest=orig[4:].strip()
  if rest.isdigit():
   u=int(rest);BAN.discard(u);ACC.add(u);send(u,"تمام، اتفعلت ✅",main_kb(u));return f"حاضر ✅ فعلت {u}",main_kb(cid)
  if rest:FEATURES[rest]=rest;return f"حاضر ✅ ضفت خاصية {rest}",main_kb(cid)
  return "حاضر، ابعت الرقم أو اسم الخاصية",main_kb(cid)
 if cid==AID and ("ضيفي خاصية" in t or "ضيف خاصية" in t or "ضيفي خاصيه" in t):
  name=re.sub(r'.*خاصي[ةه]','',orig).strip(" :")
  if name:FEATURES[name]=name;return f"حاضر ✅ ضفت خاصية {name}، هتلاقي زرارها تحت",main_kb(cid)
  return "حاضر، قولي اسم الخاصية",main_kb(cid)
 if cid==AID and "صلحي نفسك" in t:
  return "حاضر، اختبرت نفسي ✅\n"+gemini("قولي كلمة واحدة: شغالة"),main_kb(cid)
 if cid in BAN:return "⛔ انت محظور.",None
 if t in ["/start","ابدأ","القائمة","رجوع"]:
  return "أهلًا بيك 👋 اختار من الأزرار اللي في الشاشة:",main_kb(cid)
 if orig in FEATURES:return run_feature(orig),main_kb(cid)
 if t.startswith("اسمي "):
  NAMES[cid]=orig[5:].strip();return "تمام ✅ حفظت اسمك: "+NAMES[cid],main_kb(cid)
 if "تغيير الاسم" in t:return "✏️ ابعت: اسمي وبعده اسمك",main_kb(cid)
 if "كلم مايا" in t:return ("أنا معاك يا قائد 😊" if cid==AID else "اختار من الأزرار اللي في الشاشة 👇"),main_kb(cid)
 if "الدروس" in t:return "📚 اختار لغة:",lessons_kb()
 if t in LESSONS:return LESSONS[t],main_kb(cid)
 if "حساسية" in t:return "🎯 كاميرا: 95-120\nADS: 80-100\nجيروسكوب: 250-300",main_kb(cid)
 if "سلاح" in t:return "🔫 قريب: M416 وAKM\nبعيد: Mini14 وKar98",main_kb(cid)
 if "نصائح" in t:return "💡 العب بسماعات وخليك قريب من ساتر.",main_kb(cid)
 if "ببجي" in t:return "🎮 اختار:",pubg_kb()
 if "اليومي" in t:
  today=str(date.today())
  if DAILY.get(cid)==today:return "🎁 خدت هديتك النهارده.",main_kb(cid)
  DAILY[cid]=today;gift=random.choice([50,100,150,200]);POINTS[cid]=POINTS.get(cid,0)+gift
  return f"🎁 خدت {gift} نقطة. رصيدك: {POINTS[cid]}",main_kb(cid)
 if "حسابي" in t:return f"👤 الاسم: {NAMES.get(cid,'مش متسجل')}\nالأيدي: {cid}\nالنقاط: {POINTS.get(cid,0)}",main_kb(cid)
 if "الدفع" in t or "الاشتراك" in t:return "💳 للتفعيل كلم الأدمن وابعتله الأيدي:\n"+str(cid),main_kb(cid)
 if "الحماية" in t:return "🛡 متشاركش كلمة السر أو كود الدخول.",main_kb(cid)
 if "الخطوات" in t:return "👣 دوس /start واختار من الأزرار.",main_kb(cid)
 if "الترجمة" in t:return "🌐 اختار لغة من الدروس.",lessons_kb()
 if "الأدمن" in t and cid==AID:return f"⚙️ حاضر يا قائد\nالمستخدمين: {len(USERS)}\nالمحظورين: {len(BAN)}\nالخواص: {len(FEATURES)}",main_kb(cid)
 if cid==AID:return talk(orig),main_kb(cid)
 return "اختار من الأزرار اللي في الشاشة 👇",main_kb(cid)
class handler(BaseHTTPRequestHandler):
 def do_GET(self):
  self.send_response(200);self.end_headers();self.wfile.write(b"OK")
 def do_POST(self):
  try:
   data=json.loads(self.rfile.read(int(self.headers.get("Content-Length",0))) or b"{}")
   if data.get("callback_query"):
    q=data["callback_query"];cid=q["message"]["chat"]["id"];text=q.get("data","")
    requests.post(f"{API}/answerCallbackQuery",json={"callback_query_id":q["id"]},timeout=10)
   else:
    m=data.get("message") or {};cid=(m.get("chat") or {}).get("id");text=m.get("text","")
   if cid and text:
    out,kb=amaya(cid,text)
    if out:send(cid,out,kb)
  except Exception:pass
  self.send_response(200);self.end_headers();self.wfile.write(b"OK")
