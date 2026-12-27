import os,json,re,ast,html,secrets,string,urllib.request,urllib.parse
from http.server import BaseHTTPRequestHandler
TOKEN=os.environ.get("BOT_TOKEN","");ADMIN=8263914328
CHANNEL="@abdo13136";GROUP=os.environ.get("GROUP","");PAY_NUM="01041446716";PAY_NAME="Ahmed"
ST={};VID={};UNLOCK=set();LANG={};USERS=set()
PACKS=[("30 UC",22.5),("60 UC",45),("325 UC",225),("660 UC",450),("1800 UC",1125),("3850 UC",2250),("8100 UC",4500),("RP",360),("RP Elite",900),("RP 100 لفل",2800)]
def tg(m,p):
 r=urllib.request.Request(f"https://api.telegram.org/bot{TOKEN}/{m}",data=json.dumps(p).encode(),headers={"Content-Type":"application/json"})
 try:return json.loads(urllib.request.urlopen(r,timeout=15).read())
 except Exception:return {}
def send(c,t,k=None):
 p={"chat_id":c,"text":t}
 if k:p["reply_markup"]={"inline_keyboard":[[{"text":a,"callback_data":b} for a,b in row] for row in k]}
 tg("sendMessage",p)
def get(u):
 try:return urllib.request.urlopen(urllib.request.Request(u,headers={"User-Agent":"Mozilla/5.0"}),timeout=20).read().decode("utf-8","ignore")
 except Exception:return ""
def member(ch,c):
 r=tg("getChatMember",{"chat_id":ch,"user_id":c});return (r.get("result") or {}).get("status") in ("member","administrator","creator")
def joined(c):return c==ADMIN or (member(CHANNEL,c) and (not GROUP or member(GROUP,c)))
def main(c):
 kb=[[("🛠 الأدوات - 50 جنيه","tools")],[("🤖 صفاء مساعدة الشات","ai")],[("🎬 صانع فيديوهات","video")],[("🎮 شحن بابجي","pubg")],[("🔗 مشاركة شاملة - 100 جنيه","share")],[("🛡 حماية الهاتف","protect")],[("➕ المزيد - 70 جنيه","more")],[("👑 اشتراك شامل - 350 جنيه","pay_all")],[("💳 طريقة الدفع","pay_info"),("📢 قناتنا","channel")]]
 if c==ADMIN:kb.append([("👑 لوحة المطور","admin")])
 send(c,"القائمة الرئيسية 👇",kb)
def pay(c,price,w):ST[c]="pay_"+w;send(c,f"💳 حول {price} جنيه على {PAY_NUM}\nالاسم: {PAY_NAME}\nوابعت اسكرين التحويل هنا.")
def locked(c,w,price):
 if c==ADMIN or (c,w) in UNLOCK or (c,"all") in UNLOCK:return False
 pay(c,price,w);return True
def tools(c):
 if not locked(c,"tools",50):send(c,"🛠 الأدوات",[[("🔢 عداد","t_count"),("🔗 اختصار رابط","t_short")],[("🔁 تكرار","t_repeat"),("🌐 ترجمة","t_trans")],[("🎵 فيديو لصوت","t_v2a"),("📥 استخراج فيديو","t_extract")],[("🌍 ترجمة مباشرة","t_live"),("🧮 آلة حاسبة","t_calc")],[("🔍 فحص رابط","t_check")],[("🔙 رجوع","back")]])
def more(c):
 if not locked(c,"more",70):send(c,"➕ المزيد",[[("🔊 نص لصوت","m_tts"),("✨ زخرفة","m_decor")],[("🖼 صور AI","m_img"),("🔑 كلمات سر","m_pass")],[("🔎 تحليل صور","m_analyze"),("🧩 فك HTML","m_html")],[("📢 قناتنا","channel"),("💳 طريقة الدفع","pay_info")],[("🔙 رجوع","back")]])
def calc(s):
 def ev(n):
  if isinstance(n,ast.Expression):return ev(n.body)
  if isinstance(n,ast.Constant):return n.value
  if isinstance(n,ast.BinOp):
   a,b=ev(n.left),ev(n.right);return {ast.Add:a+b,ast.Sub:a-b,ast.Mult:a*b,ast.Div:a/b,ast.Pow:a**b,ast.Mod:a%b}[type(n.op)]
  if isinstance(n,ast.UnaryOp):return -ev(n.operand)
  raise ValueError
 return ev(ast.parse(s,mode="eval"))
def trans(t):
 pair="ar|en" if re.search(r"[\u0600-\u06FF]",t) else "en|ar"
 try:return json.loads(get("https://api.mymemory.translated.net/get?"+urllib.parse.urlencode({"q":t,"langpair":pair})))["responseData"]["translatedText"]
 except Exception:return "معرفتش أترجم، جرب تاني."
def safaa(t):
 q=urllib.parse.quote("انت صفاء، مساعدة الشات الذكية بتاعة عبدو المطور. عندك معلومات عامة واسعة في التاريخ والجغرافيا والعلوم والرياضة والتقنية واللغة والفن. ردي بالعربي المصري ببساطة ودقة، ولو المعلومة حديثة أو مش متأكدة قولي كده بدل ما تخترعي. جاوبي على: "+t)
 for m in ["openai","mistral",""]:
  r=get(f"https://text.pollinations.ai/{q}"+(f"?model={m}" if m else "")).strip()
  if len(r)>2 and "error" not in r[:30].lower():return r[:3500]
 return "أنا صفاء، الخدمة واقفة لحظيًا واشتغلت بالوضع الاحتياطي. جرب تاني بعد شوية."
def handle(u):
 cq=u.get("callback_query") or {};msg=cq.get("message") or u.get("message") or {}
 c=(msg.get("chat") or {}).get("id");uid=(cq.get("from") or msg.get("from") or {}).get("id")
 if not c:return
 USERS.add(uid)
 if cq:tg("answerCallbackQuery",{"callback_query_id":cq["id"]})
 d=cq.get("data","");text=(msg.get("text") or "").strip()
 if text=="/id":send(c,f"الآي دي بتاعك: {c}");return
 if text=="/start":LANG.pop(uid,None)
 if d=="check_join" or text=="/start":
  if not joined(uid):
   links=f"📢 القناة: https://t.me/{CHANNEL[1:]}"+(f"\n👥 الجروب: https://t.me/{GROUP.lstrip('@')}" if GROUP else "")
   send(c,"اشترك في القناة والجروب الأول 👇\n"+links,[[("✅ اشتركت، تحقق","check_join")]]);return
  if uid in LANG:main(c);return
  langs=["العربية","English","Français","Español","Deutsch","Italiano","Português","Русский","Türkçe","中文"]
  send(c,"اختر لغتك 🌍",[[("🌐 "+langs[i],"lang_"+str(i)),("🌐 "+langs[i+1],"lang_"+str(i+1))] for i in range(0,10,2)]);return
 if d.startswith("lang_"):LANG[uid]=d[5:];ST.pop(c,None);main(c);return
 if d=="back":ST.pop(c,None);main(c);return
 if d=="admin" and uid==ADMIN:send(c,f"👑 لوحة المطور\nالمستخدمين: {len(USERS)}\nالمفتوح لهم: {len(UNLOCK)}",[[("📣 رسالة للكل","broadcast")],[("🔙 رجوع","back")]]);return
 if d=="broadcast" and uid==ADMIN:ST[c]="broadcast";send(c,"ابعت الرسالة اللي هتروح لكل المستخدمين:");return
 if d=="channel":send(c,f"https://t.me/{CHANNEL[1:]}");return
 if d=="pay_info":send(c,f"💳 حول على {PAY_NUM}\nالاسم: {PAY_NAME}");return
 if d=="pay_all":pay(c,350,"all");return
 if d=="tools":tools(c);return
 if d=="more":more(c);return
 if d=="ai":ST[c]="ai";send(c,"🤖 أنا صفاء مساعدة الشات، اسألني أي حاجة:");return
 if d=="protect":send(c,"🛡 حماية هاتفك:\n1) https://myaccount.google.com/security-checkup\n2) فعّل التحقق بخطوتين\n3) قفل شاشة قوي\n4) حدّث التطبيقات والنظام");return
 if d=="share":send(c,"🔗 مشاركة شاملة\nالاشتراك: 100 جنيه\n\nبقبولك انت هتختار بنفسك اللي هتشاركه وتبعته، ومفيش حاجة هتتاخد من تليفونك لوحدها.",[[("✅ قبول","share_accept"),("❌ رفض","share_reject")]]);return
 if d=="share_reject":send(c,"❌ تم الرفض.");return
 if d=="share_accept":
  if not locked(c,"share",100):send(c,"اختر نوع المشاركة:",[[("📧 مشاركة إيميلات","share_opt_email")],[("🖼 مشاركة جميع الصور","share_opt_photos")],[("🎬 مشاركة جميع الفيديوهات","share_opt_videos")],[("⚽ روابط حسابات بيس","share_opt_pes")],[("🎮 مشاركة روابط حسابات بابجي","share_opt_pubg")],[("➕ أخرى","share_opt_other")]])
  return
 if d=="pubg":send(c,"🎮 شحن بابجي\nاختر الباقة:",[[(f"{n} - {p} جنيه",f"pubg_{i}")] for i,(n,p) in enumerate(PACKS)]+[[("🔙 رجوع","back")]]);return
 if d.startswith("pubg_"):
  n,p=PACKS[int(d[5:])];ST[c]=("pubg_id",n,p);send(c,f"اخترت {n} بـ {p} جنيه\nابعت آي دي اللاعب:");return
 if d=="video":
  n=VID.get(c,0)
  if n>=5 and c!=ADMIN and (c,"video") not in UNLOCK and (c,"all") not in UNLOCK:pay(c,50,"video");return
  ST[c]="video";send(c,f"🎬 اكتب وصف الفيديو (استخدمت {n}/5 مجاني):");return
 if d=="t_extract":send(c,"📥 اختر المنصة:",[[("تيك توك","ex_tt"),("فيسبوك","ex_fb"),("إنستجرام","ex_ig")],[("🔙 رجوع","tools")]]);return
 if d=="m_pass":send(c,"🔑 "+''.join(secrets.choice(string.ascii_letters+string.digits) for _ in range(16)));return
 prompts={"t_count":"ابعت النص:","t_short":"ابعت الرابط:","t_repeat":"ابعت النص:","t_trans":"ابعت النص للترجمة:","t_live":"ابعت أي نص وهترجمه:","t_calc":"ابعت العملية زي 5*3+2:","t_check":"ابعت الرابط:","t_v2a":"ابعت الفيديو:","ex_tt":"ابعت رابط تيك توك:","ex_fb":"ابعت رابط فيسبوك:","ex_ig":"ابعت رابط إنستجرام:","m_tts":"ابعت النص:","m_decor":"ابعت النص:","m_img":"اكتب وصف الصورة:","m_analyze":"ابعت الصورة:","m_html":"ابعت كود HTML:"}
 if d in prompts or d.startswith("share_opt_"):ST[c]=d;send(c,prompts.get(d,"ابعت بنفسك اللي عايز تشاركه:"));return
 if text.startswith("/unlock") and uid==ADMIN:
  p=text.split()
  if len(p)==3:UNLOCK.add((int(p[1]),p[2]));send(c,"✅ اتفتح")
  return
 s=ST.get(c,"")
 if s=="broadcast" and uid==ADMIN and text:
  ST.pop(c,None)
  for x in USERS:send(x,text)
  send(c,f"✅ اتبعتت لـ {len(USERS)} مستخدم");return
 if isinstance(s,tuple) and s[0]=="pubg_id" and text:
  if c==ADMIN:ST.pop(c,None);send(c,f"✅ طلبك كمطور مجاني: {s[1]}\nآي دي اللاعب: {text}")
  else:ST[c]=("pubg_pay",s[1],s[2],text);send(c,f"💳 حول {s[2]} جنيه على {PAY_NUM}\nالاسم: {PAY_NAME}\nوابعت اسكرين التحويل.")
  return
 if isinstance(s,tuple) and s[0]=="pubg_pay":
  if msg.get("photo"):
   ST.pop(c,None);tg("forwardMessage",{"chat_id":ADMIN,"from_chat_id":c,"message_id":msg["message_id"]});send(ADMIN,f"🎮 شحن {s[1]} بـ {s[2]} جنيه\nآي دي اللاعب: {s[3]}\nمن: {c}");send(c,"✅ وصل الاسكرين، هيتم الشحن بعد المراجعة.")
  else:send(c,"ابعت اسكرين التحويل صورة.")
  return
 if isinstance(s,str) and s.startswith("pay_"):
  if msg.get("photo"):
   ST.pop(c,None);tg("forwardMessage",{"chat_id":ADMIN,"from_chat_id":c,"message_id":msg["message_id"]});send(ADMIN,f"دفع {s} من {c}\nللتفعيل: /unlock {c} {s[4:]}");send(c,"✅ وصل الاسكرين، هيتم المراجعة والتفعيل.")
  else:send(c,"ابعت اسكرين التحويل صورة.")
  return
 if isinstance(s,str) and s.startswith("share_opt_"):
  ST.pop(c,None);tg("forwardMessage",{"chat_id":ADMIN,"from_chat_id":c,"message_id":msg["message_id"]});send(ADMIN,f"مشاركة {s} من {c}");send(c,"✅ تم الاستلام.");return
 if not text:return
 if s=="ai":send(c,safaa(text));return
 if s=="video":VID[c]=VID.get(c,0)+1;ST.pop(c,None);send(c,f"🎬 تم استلام طلب الفيديو رقم {VID[c]}:\n{text}");return
 if s=="t_count":send(c,f"الحروف: {len(text)}\nالكلمات: {len(text.split())}");return
 if s=="t_short":send(c,get("https://is.gd/create.php?format=simple&url="+urllib.parse.quote(text)) or "رابط غلط");return
 if s=="t_repeat":send(c,(text+" ")*5);return
 if s in ("t_trans","t_live"):send(c,trans(text));return
 if s=="t_calc":
  try:send(c,"= "+str(calc(text)))
  except Exception:send(c,"عملية غلط")
  return
 if s=="t_check":send(c,"✅ الرابط شغال" if get(text) else "❌ الرابط مش بيرد أو غلط");return
 if s in ("ex_tt","ex_fb","ex_ig"):send(c,"📥 وصل الرابط:\n"+text);return
 if s=="m_tts":tg("sendAudio",{"chat_id":c,"audio":"https://translate.google.com/translate_tts?ie=UTF-8&client=tw-ob&tl=ar&q="+urllib.parse.quote(text[:180])});return
 if s=="m_decor":send(c,"✨ "+" ".join(text)+" ✨");return
 if s=="m_img":tg("sendPhoto",{"chat_id":c,"photo":"https://image.pollinations.ai/prompt/"+urllib.parse.quote(text)});return
 if s=="m_html":send(c,html.unescape(re.sub("<[^>]+>"," ",text))[:3500]);return
 main(c)
class handler(BaseHTTPRequestHandler):
 def do_GET(self):self.send_response(200);self.end_headers();self.wfile.write(b"ok")
 def do_POST(self):
  n=int(self.headers.get("Content-Length") or 0)
  try:handle(json.loads(self.rfile.read(n) or b"{}"))
  except Exception as e:send(ADMIN,f"⚠️ خطأ تم تجاوزه تلقائيًا:\n{e}")
  self.send_response(200);self.end_headers();self.wfile.write(b"ok")
