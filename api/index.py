import os,re,json,random,requests
from datetime import date
from http.server import BaseHTTPRequestHandler
TOKEN=os.environ.get("BOT_TOKEN","");GKEY=os.environ.get("GEMINI_KEY","")
AID=int(os.environ.get("ADMIN_ID","0") or 0);API=f"https://api.telegram.org/bot{TOKEN}"
BAN=set();ACC=set();USERS=set();FEATURES={};POINTS={};DAILY={};NAMES={}
BUTTONS=["كلم مايا","الدروس","ببجي","اليومي","الدفع والاشتراك","حسابي","الحماية","الترجمة","الخطوات","تغيير الاسم","حساسية ببجي","أفضل سلاح","نصائح ببجي","إنجليزي","فرنساوي","ألماني","إسباني","ياباني","الأدمن","/start","ابدأ","القائمة","رجوع"]
def send(cid,text,kb=None):
 d={"chat_id":cid,"text":text}
 if kb:d["reply_markup"]=kb
 requests.post(f"{API}/sendMessage",json=d,timeout=20)
def main_kb(cid):
 rows=[["🤖 كلم مايا","📚 الدروس"],["🎮 ببجي","🎁 اليومي"],["💳 الدفع والاشتراك","👤 حسابي"],["🛡 الحماية","🌐 الترجمة"],["👣 الخطوات","✏️ تغيير الاسم"]]
 for x in FEATURES:rows.append([x])
 if cid==AID:rows.append(["⚙️ الأدمن"])
 return {"keyboard":rows,"resize_keyboard":True}
def gemini(prompt):
 try:
  r=requests.post(f"https://generativelanguage.googleapis.com/v1beta/models/gemini-2.5-flash:generateContent?key={GKEY}",json={"contents":[{"parts":[{"text":prompt}]}]},timeout=30).json()
  if "candidates" not in r:return "فيه مشكلة: "+str(r)[:300]
  return r["candidates"][0]["content"]["parts"][0]["text"]
 except Exception as e:return "حصلت مشكلة: "+str(e)[:200]
def talk(text):
 return gemini("انت مايا. المطور والقائد بتاعك هو الأدمن اللي بيكلمك، صاحب البوت. احترميه وقولي حاضر لما يطلب خاصية. رد بالعامية المصرية وباختصار.\n"+text)
def run_feature(name):
 return gemini(f"انت خاصية اسمها {name} جوه بوت تيليجرام. المستخدم داس زرار الخاصية. قدم محتوى الخاصية دي على طول بالعامية المصرية وباختصار، من غير ما تسأل أسئلة. لو الخاصية محتاجة بيانات من المستخدم، اديله مثال جاهز واشرح يستخدمها ازاي في سطرين.")
LESSONS={"إنجليزي":"🇬🇧 Hello = مرحبًا\nThank you = شكرًا\nHow are you? = عامل إيه؟","فرنساوي":"🇫🇷 Bonjour = صباح الخير\nMerci = شكرًا","ألماني":"🇩🇪 Hallo = مرحبًا\nDanke = شكرًا","إسباني":"🇪🇸 Hola = مرحبًا\nGracias = شكرًا","ياباني":"🇯🇵 こんにちは = مرحبًا\nありがとう = شكرًا"}
def amaya(cid,text):
 t=text.lower().strip();orig=text.strip();USERS.add(cid)
 clean=re.sub(r'[^\w\s/]','',t).strip()
 if cid==AID and t.startswith("2323"):
  n=re.findall(r'\d+',t[4:])
  if n:u=int(n[0]);BAN.add(u);return f"حاضر ✅ حظرت {u}"
  return "حاضر، ابعت الرقم"
 if cid==AID and t.startswith("3434"):
  rest=orig[4:].strip()
  if rest.isdigit():
   u=int(rest);BAN.discard(u);ACC.add(u);send(u,"تمام، اتفعلت ✅",main_kb(u));return f"حاضر ✅ فعلت {u}"
  if rest:FEATURES[rest]=rest;return f"حاضر ✅ ضفت خاصية {rest} والزرار شغال"
  return "حاضر، ابعت الرقم أو اسم الخاصية"
 if cid==AID and ("ضيفي خاصية" in t or "ضيف خاصية" in t or "ضيفي خاصيه" in t):
  name=re.sub(r'.*خاصي[ةه]','',orig).strip(" :")
  if name:FEATURES[name]=name;return f"حاضر ✅ ضفت خاصية {name}، دوس زرارها وهتشتغل"
  return "حاضر، قولي اسم الخاصية"
 if cid==AID and "صلحي نفسك" in t:
  return "حاضر، اختبرت نفسي ✅\n"+gemini("قولي كلمة واحدة: شغالة")
 if cid in BAN:return "⛔ انت محظور."
 if t in ["/start","ابدأ","القائمة","رجوع"]:
  send(cid,"أهلًا بيك 👋 اختار من الأزرار.",main_kb(cid));return None
 if orig in FEATURES:return run_feature(orig)
 if cid!=AID and clean not in BUTTONS and not t.startswith("اسمي "):
  return "اختار من الأزرار اللي تحت 👇"
 if t.startswith("اسمي "):
  NAMES[cid]=orig[5:].strip();return "تمام ✅ حفظت اسمك: "+NAMES[cid]
 if "تغيير الاسم" in t:return "✏️ ابعت: اسمي وبعده اسمك"
 if "كلم مايا" in t:return "أنا معاك يا قائد 😊" if cid==AID else "اختار من الأزرار 👇"
 if "الدروس" in t:return "📚 ابعت اسم لغة:\nإنجليزي\nفرنساوي\nألماني\nإسباني\nياباني"
 if t in LESSONS:return LESSONS[t]
 if "حساسية" in t:return "🎯 كاميرا: 95-120\nADS: 80-100\nجيروسكوب: 250-300"
 if "سلاح" in t:return "🔫 قريب: M416 وAKM\nبعيد: Mini14 وKar98"
 if "نصائح" in t:return "💡 العب بسماعات وخليك قريب من ساتر."
 if "ببجي" in t:return "🎮 اكتب: حساسية ببجي / أفضل سلاح / نصائح ببجي"
 if "اليومي" in t:
  today=str(date.today())
  if DAILY.get(cid)==today:return "🎁 خدت هديتك النهارده."
  DAILY[cid]=today;gift=random.choice([50,100,150,200]);POINTS[cid]=POINTS.get(cid,0)+gift
  return f"🎁 خدت {gift} نقطة. رصيدك: {POINTS[cid]}"
 if "حسابي" in t:return f"👤 الاسم: {NAMES.get(cid,'مش متسجل')}\nالأيدي: {cid}\nالنقاط: {POINTS.get(cid,0)}"
 if "الدفع" in t or "الاشتراك" in t:return "💳 للتفعيل كلم الأدمن وابعتله الأيدي:\n"+str(cid)
 if "الحماية" in t:return "🛡 متشاركش كلمة السر أو كود الدخول."
 if "الخطوات" in t:return "👣 دوس /start واختار من الأزرار."
 if "الترجمة" in t:return "🌐 اختار لغة من الدروس."
 if "الأدمن" in t and cid==AID:return f"⚙️ حاضر يا قائد\nالمستخدمين: {len(USERS)}\nالمحظورين: {len(BAN)}\nالخواص: {len(FEATURES)}"
 if cid==AID:return talk(orig)
 return "اختار من الأزرار اللي تحت 👇"
class handler(BaseHTTPRequestHandler):
 def do_GET(self):
  self.send_response(200);self.end_headers();self.wfile.write(b"OK")
 def do_POST(self):
  try:
   data=json.loads(self.rfile.read(int(self.headers.get("Content-Length",0))) or b"{}")
   m=data.get("message") or {};cid=(m.get("chat") or {}).get("id");text=m.get("text","")
   if cid and text:
    out=amaya(cid,text)
    if out:send(cid,out,main_kb(cid))
  except Exception:pass
  self.send_response(200);self.end_headers();self.wfile.write(b"OK")
