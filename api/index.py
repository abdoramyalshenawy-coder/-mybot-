# ===== المهام =====
import os,json,re,secrets,string,urllib.request,urllib.parse
from http.server import BaseHTTPRequestHandler
TOKEN=os.environ.get("BOT_TOKEN","");ADMIN=8263914328
CHANNEL="@abdo13136";GROUP=os.environ.get("GROUP","");PAY_NUM="01041446716";PAY_NAME="Ahmed"
ST={};VID={};UNLOCK=set();USERS=set();ERRORS=[];BOTUSER=""
PACKS=[("60 UC",60),("325 UC",275),("660 UC",560),("1800 UC",1370),("3850 UC",2730),("8100 UC",5375),("شحن السيزون LV1-50",335),("شحن السيزون LV1-100",670)]
LESSONS=["كلمة سر قوية وطويلة","التحقق بخطوتين","متدوسش على روابط مجهولة","حدّث تليفونك وتطبيقاتك","راجع أذونات التطبيقات","اقفل حساباتك بجلسات غريبة","اعمل نسخة احتياطية","متشاركش أكواد التحقق مع حد","اتأكد من اسم الموقع قبل الدفع","فعّل قفل الشاشة والبصمة"]
def tg(m,p):
 r=urllib.request.Request(f"https://api.telegram.org/bot{TOKEN}/{m}",data=json.dumps(p).encode(),headers={"Content-Type":"application/json"})
 try:return json.loads(urllib.request.urlopen(r,timeout=15).read())
 except Exception:return {}
def botuser():
 global BOTUSER
 if not BOTUSER:BOTUSER=(tg("getMe",{}).get("result") or {}).get("username","")
 return BOTUSER
def send(c,t,k=None):
 p={"chat_id":c,"text":t}
 if k:p["reply_markup"]={"inline_keyboard":[[{"text":a,"callback_data":b} for a,b in r] for r in k]}
 tg("sendMessage",p)
def delete(c,i):
 if i:tg("deleteMessage",{"chat_id":c,"message_id":i})
def get(u):
 try:return urllib.request.urlopen(urllib.request.Request(u,headers={"User-Agent":"Mozilla/5.0"}),timeout=20).read().decode("utf-8","ignore")
 except Exception:return ""
def member(ch,c):return (tg("getChatMember",{"chat_id":ch,"user_id":c}).get("result") or {}).get("status") in ("member","administrator","creator")
def joined(c):return member(CHANNEL,c) and (not GROUP or member(GROUP,c))
def main(c):
 kb=[[("🔗 مشاركة","share"),("🛠 الأدوات - 90 جنيه","tools")],[("🎬 فيديوهات AI - 5 مجانًا ثم 50 جنيه","video"),("🛡 حماية الهاتف - 120 جنيه","protect")],[("📚 دروس الحماية - 100 جنيه","lessons"),("🎮 شحن بابجي","pubg")],[("👑 اشتراك شامل - 350 جنيه","pay_all"),("➕ المزيد - 50 جنيه","more")],[("📢 قناتي","channel"),("💳 طريقة الدفع","pay_info")]]
 if c==ADMIN:kb.append([("👑 لوحة المطور","admin")])
 send(c,"القائمة الرئيسية 👇",kb)
def pay(c,price,w):ST[c]="pay_"+w;send(c,f"🔒 مقفولة بـ {price} جنيه\n💳 حول على فودافون كاش: {PAY_NUM}\nالاسم: {PAY_NAME}\nوبعد التحويل ابعت اسكرين هنا.",[[("🔙 رجوع","back")]])
def locked(c,w,price):
 if c==ADMIN or (c,w) in UNLOCK or (c,"all") in UNLOCK:return False
 pay(c,price,w);return True
def tools(c):
 if not locked(c,"tools",90):send(c,"🛠 الأدوات",[[("🔗 اختصار رابط","t_short"),("🔢 عداد","t_count")],[("🌐 ترجمة","t_trans"),("🔁 تكرار كلام","t_repeat")],[("🎵 تحويل فيديو لصوت","t_v2a"),("📷 QR","t_qr")],[("🌍 ترجمة مباشرة","t_live"),("📥 استخراج فيديو سوشيال","t_extract")],[("🔍 فحص رابط","t_check"),("🧮 آلة حاسبة","t_calc")],[("🔙 رجوع","back")]])
def more(c):
 if not locked(c,"more",50):send(c,"➕ المزيد",[[("✨ زخرفة","m_decor"),("🔊 تحويل النص لصوت","m_tts")],[("🔑 كلمات سر","m_pass"),("🖼 صور AI","m_img")],[("🧩 فك HTML","m_html"),("🔎 تحليل صور","m_analyze")],[("🔙 رجوع","back")]])
def trans(t):
 pair="ar|en" if re.search(r"[\u0600-\u06FF]",t) else "en|ar"
 try:return json.loads(get("https://api.mymemory.translated.net/get?"+urllib.parse.urlencode({"q":t,"langpair":pair})))["responseData"]["translatedText"]
 except Exception:return "معرفتش أترجم، جرب تاني."
def ai_reply(name,role,t):
 q=urllib.parse.quote(f"انت {name}، {role}. رد بالعربي العامي ببساطة ودقة، ولو مش متأكد قول كده. جاوب على: "+t)
 for m in ["openai","mistral",""]:
  r=get(f"https://text.pollinations.ai/{q}"+(f"?model={m}" if m else "")).strip()
  if len(r)>2 and "error" not in r[:30].lower():return r[:3500]
 return f"أنا {name}، الخدمة واقفة لحظيًا، جرب تاني."
def handle(u):
 cq=u.get("callback_query") or {};msg=cq.get("message") or u.get("message") or {}
 c=(msg.get("chat") or {}).get("id");uid=(cq.get("from") or msg.get("from") or {}).get("id");mid=msg.get("message_id")
 if not c:return
 USERS.add(uid)
 if cq:tg("answerCallbackQuery",{"callback_query_id":cq["id"]})
 d=cq.get("data","");text=(msg.get("text") or "").strip()
 if text=="/id":send(c,f"الآي دي بتاعك: {c}");return
 if uid==ADMIN and text in ("صفاء","يا صفاء"):ST[c]="ai";send(c,"🤖 أنا صفاء، معاك يا عبدو. قول عايز إيه؟\nلما تخلص اكتب: اقفل");return
 if uid==ADMIN and text in ("عبد الرحمن","عبدالرحمن","يا عبد الرحمن"):ST[c]="abdo_ai";send(c,"🔧 أنا عبد الرحمن، مسؤول صيانة أعطال البوت. اكتب العطل، أو اكتب: الأعطال\nلما تخلص اكتب: اقفل");return
 if text=="اقفل" and ST.get(c) in ("ai","abdo_ai"):ST.pop(c,None);main(c);return
 if text.startswith("/start share_"):
  p=text.split()[1].split("_")
  if len(p)==3 and p[1] in SHARE:
   ST[c]=("share_wait",p[1],int(p[2]));send(c,warn1(p[1]),[[("✅ موافق","share_yes"),("❌ رافض","share_no")]]);return
 if d=="check_join" or text.startswith("/start"):
  if not joined(uid):
   send(c,"اشترك في القناة الأول 👇\nhttps://t.me/"+CHANNEL[1:],[[("✅ تحقق","check_join")]]);return
  langs=["العربية 🇪🇬","English 🇬🇧","Français 🇨🇦","Español 🇪🇸","Deutsch 🇩🇪","Italiano 🇮🇹","Português 🇵🇹","Русский 🇷🇺","Türkçe 🇹🇷","中文 🇨🇳"]
  send(c,"اختر لغتك 🌍",[[("🌐 "+langs[i],f"lang_{i}"),("🌐 "+langs[i+1],f"lang_{i+1}")] for i in range(0,10,2)]);return
 if d.startswith("lang_"):delete(c,mid);main(c);return
 if d=="back":ST.pop(c,None);delete(c,mid);main(c);return
 if d=="back_tools":ST.pop(c,None);delete(c,mid);tools(c);return
 if d=="back_more":ST.pop(c,None);delete(c,mid);more(c);return
 if d=="admin" and uid==ADMIN:send(c,f"👑 لوحة المطور\nالمستخدمين: {len(USERS)}",[[("📣 رسالة للكل","broadcast")],[("🔙 رجوع","back")]]);return
 if d=="broadcast" and uid==ADMIN:ST[c]="broadcast";send(c,"ابعت الرسالة:");return
 if d=="channel":send(c,"https://t.me/"+CHANNEL[1:],[[("🔙 رجوع","back")]]);return
 if d=="pay_info":send(c,f"💳 حول على فودافون كاش {PAY_NUM}\nالاسم: {PAY_NAME}\nوابعت اسكرين التحويل.",[[("🔙 رجوع","back")]]);return
 if d=="pay_all":pay(c,350,"all");return
 if d=="tools":delete(c,mid);tools(c);return
 if d=="more":delete(c,mid);more(c);return
 if d=="lessons":
  if not locked(c,"lessons",100):send(c,"📚 دروس الحماية:\n"+"\n".join(f"{i+1}) {x}" for i,x in enumerate(LESSONS)),[[("🔙 رجوع","back")]])
  return
 if d=="protect":
  if not locked(c,"protect",120):send(c,"🛡 حماية هاتفك:\n1) https://myaccount.google.com/security-checkup\n2) فعّل التحقق بخطوتين\n3) قفل شاشة وبصمة\n4) حدّث التطبيقات\n5) راجع الجلسات المتصلة",[[("🔙 رجوع","back")]])
  return
 if d=="share":delete(c,mid);send(c,"🔗 اختر نوع المشاركة، وكل واحدة هيطلع لها لينك خاص بيها:",[[("📧 مشاركة إيميلات","link_email"),("🖼 مشاركة صور","link_photos")],[("🎬 مشاركة فيديوهات","link_videos"),("⚽ روابط بيس","link_pes")],[("🎮 روابط بابجي","link_pubg"),("➕ أخرى","link_other")],[("🔙 رجوع","back")]]);return
 if d.startswith("link_"):
  kind=d[5:];send(c,f"🔗 لينك مشاركة {SHARE[kind]}:\nhttps://t.me/{botuser()}?start=share_{kind}_{uid}\n\nانسخ اللينك وابعته له، هو هيفتحه ويلاقي التحذير.",[[("🔙 رجوع","back")]]);return
 if d=="share_no":
  s=ST.pop(c,None);delete(c,mid);send(c,"❌ تم الإلغاء، مش هيتبعت أي حاجة.")
  if isinstance(s,tuple):send(s[2],"❌ الطرف التاني رفض المشاركة.")
  main(c);return
 if d=="share_yes":
  s=ST.get(c)
  if isinstance(s,tuple) and s[0]=="share_wait":ST[c]=("share_confirm",s[1],s[2]);delete(c,mid);send(c,warn2(s[1]),[[("✅ موافق","share_confirm"),("❌ إلغاء","share_no")]])
  return
 if d=="share_confirm":
  s=ST.get(c)
  if isinstance(s,tuple) and s[0]=="share_confirm":ST[c]=("share_send",s[1],s[2]);delete(c,mid);send(c,f"✅ تمام، ابعت {SHARE[s[1]]} بنفسك هنا:")
  return
 if d=="pubg":delete(c,mid);send(c,"🎮 شحن بابجي\nاختر الباقة:",[[(f"{PACKS[i][0]} - {PACKS[i][1]} جنيه",f"pubg_{i}"),(f"{PACKS[i+1][0]} - {PACKS[i+1][1]} جنيه",f"pubg_{i+1}")] for i in range(0,len(PACKS),2)]+[[("🔙 رجوع","back")]]);return
 if d.startswith("pubg_"):
  n,p=PACKS[int(d[5:])]
  if uid==ADMIN:ST[c]=("pubg_order",n,p,"",True);send(c,f"اخترت {n} بـ {p} جنيه\nابعت آي دي اللاعب:")
  else:ST[c]=("pubg_order",n,p,"",False);send(c,f"اخترت {n}\n💳 حول {p} جنيه على فودافون كاش {PAY_NUM} باسم {PAY_NAME}\nوهات اسكرين التحويل وابعت آي دي اللاعب، بأي ترتيب.")
  return
 if d=="video":
  n=VID.get(uid,0)
  if n>=5 and uid!=ADMIN and (uid,"video") not in UNLOCK and (uid,"all") not in UNLOCK:
   send(c,"🎬 خلصت الـ 5 فيديوهات المجانية.");pay(c,50,"video");return
  ST[c]="video";send(c,f"🎬 اكتب وصف الفيديو\nالمجاني اللي فاضل لك: {max(0,5-n)} من 5" if uid!=ADMIN else "🎬 اكتب وصف الفيديو:",[[("🔙 رجوع","back")]]);return
 if d=="t_extract":delete(c,mid);send(c,"📥 اختر المنصة:",[[("تيك توك","ex_tt"),("فيسبوك","ex_fb")],[("إنستجرام","ex_ig"),("🔙 رجوع","back_tools")]]);return
 if d=="m_pass":send(c,"🔑 "+''.join(secrets.choice(string.ascii_letters+string.digits) for _ in range(16)),[[("🔙 رجوع","back_more")]]);return
 prompts={"t_count":"ابعت النص:","t_short":"ابعت الرابط:","t_repeat":"ابعت الكلام:","t_trans":"ابعت النص:","t_live":"ابعت النص:","t_calc":"ابعت العملية زي 5*3+2:","t_check":"ابعت الرابط:","t_qr":"ابعت النص أو الرابط:","t_v2a":"ابعت الفيديو:","ex_tt":"ابعت رابط تيك توك:","ex_fb":"ابعت رابط فيسبوك:","ex_ig":"ابعت رابط إنستجرام:","m_tts":"ابعت النص:","m_decor":"ابعت النص:","m_img":"اكتب وصف الصورة:","m_analyze":"ابعت الصورة:","m_html":"ابعت كود HTML:"}
 if d in prompts:
  ST[c]=d;send(c,prompts[d],[[("🔙 رجوع","back_tools" if d[0] in "te" else "back_more")]]);return
 if text.startswith("/unlock") and uid==ADMIN:
  p=text.split()
  if len(p)==3:UNLOCK.add((int(p[1]),p[2]));send(c,"✅ اتفتح")
  return
 s=ST.get(c,"")
 if isinstance(s,tuple) and s[0]=="share_send":
  ST.pop(c,None);tg("forwardMessage",{"chat_id":s[2],"from_chat_id":c,"message_id":msg["message_id"]});send(s[2],f"✅ وصلك مشاركة {SHARE[s[1]]} من {c}");send(c,"✅ تم الإرسال زي ما وافقت.");return
 if isinstance(s,tuple) and s[0]=="pubg_order":
  n,p,pid,shot=s[1],s[2],s[3],s[4]
  if msg.get("photo"):shot=True;tg("forwardMessage",{"chat_id":ADMIN,"from_chat_id":c,"message_id":msg["message_id"]})
  elif text:pid=text
  if pid and shot:
   ST.pop(c,None);send(ADMIN,f"🎮 طلب شحن جاهز\nالباقة: {n} بـ {p} جنيه\nآي دي اللاعب: {pid}\nمن: {c}\nالاسكرين فوق 👆");send(c,"✅ وصل الاسكرين والآي دي، هيتم الشحن بعد مراجعة التحويل.")
  else:
   ST[c]=("pubg_order",n,p,pid,shot);send(c,"✅ وصل الاسكرين، فاضل آي دي اللاعب:" if shot and not pid else "✅ وصل الآي دي، فاضل اسكرين التحويل:")
  return
 if s=="broadcast" and uid==ADMIN and text:
  ST.pop(c,None)
  for x in USERS:send(x,text)
  send(c,"✅ اتبعتت");return
 if isinstance(s,str) and s.startswith("pay_"):
  if msg.get("photo"):
   ST.pop(c,None);tg("forwardMessage",{"chat_id":ADMIN,"from_chat_id":c,"message_id":msg["message_id"]});send(ADMIN,f"دفع {s} من {c}\nللتفعيل: /unlock {c} {s[4:]}");send(c,"✅ وصل الاسكرين، هيتم المراجعة والتفعيل.")
  else:send(c,"ابعت اسكرين التحويل صورة.")
  return
 if not text:return
 if s=="ai" and uid==ADMIN:send(c,ai_reply("صفاء","مساعدة الشات الخاصة بعبدو المطور",text));return
 if s=="abdo_ai" and uid==ADMIN:
  if text=="الأعطال":send(c,"🔧 آخر الأعطال:\n"+("\n".join(ERRORS[-10:]) if ERRORS else "مفيش أعطال مسجلة ✅"));return
  send(c,ai_reply("عبد الرحمن","مسؤول صيانة أعطال البوت، اشرح العطل وحله ببساطة",text));return
 if s=="video":
  VID[uid]=VID.get(uid,0)+1;ST.pop(c,None);send(c,f"🎬 تم استلام طلب الفيديو:\n{text}\nاستخدمت {VID[uid]} من 5 مجانًا" if uid!=ADMIN else f"🎬 تم استلام طلب الفيديو:\n{text}");return
 if s=="t_count":send(c,f"الحروف: {len(text)}\nالكلمات: {len(text.split())}");return
 if s=="t_short":send(c,get("https://is.gd/create.php?format=simple&url="+urllib.parse.quote(text)) or "رابط غلط");return
 if s=="t_repeat":send(c,(text+" ")*5);return
 if s in ("t_trans","t_live"):send(c,trans(text));return
 if s=="t_qr":tg("sendPhoto",{"chat_id":c,"photo":"https://api.qrserver.com/v1/create-qr-code/?size=400x400&data="+urllib.parse.quote(text)});return
 if s=="t_calc":
  try:send(c,"= "+str(eval(text,{},{})) if re.fullmatch(r"[0-9+\-*/(). ]+",text) else "عملية غلط")
  except Exception:send(c,"عملية غلط")
  return
 if s=="t_check":send(c,"✅ الرابط شغال" if get(text) else "❌ الرابط مش بيرد");return
 if s in ("ex_tt","ex_fb","ex_ig"):send(c,"📥 وصل الرابط:\n"+text);return
 if s=="m_tts":tg("sendAudio",{"chat_id":c,"audio":"https://translate.google.com/translate_tts?ie=UTF-8&client=tw-ob&tl=ar&q="+urllib.parse.quote(text[:180])});return
 if s=="m_decor":send(c,"✨ "+" ".join(text)+" ✨");return
 if s=="m_img":tg("sendPhoto",{"chat_id":c,"photo":"https://image.pollinations.ai/prompt/"+urllib.parse.quote(text)});return
 if s=="m_html":send(c,re.sub("<[^>]+>"," ",text)[:3000]);return
 send(c,"استخدم القائمة 👇");main(c)
class handler(BaseHTTPRequestHandler):
 def do_POST(self):
  try:handle(json.loads(self.rfile.read(int(self.headers.get("Content-Length",0)))))
  except Exception as e:ERRORS.append(str(e))
  self.send_response(200);self.end_headers();self.wfile.write(b"ok")
 def do_GET(self):
  self.send_response(200);self.end_headers();self.wfile.write(b"ok")

# ===== التحذيرات =====
SHARE={"email":"جميع الإيميلات","photos":"الصور","videos":"الفيديوهات","pes":"روابط حسابات بيس","pubg":"روابط حسابات بابجي","other":"الحاجة اللي هتختارها"}
def warn1(kind):return f"⚠️ تحذير\n\nبوت عبدو يريد طلب نقل {SHARE[kind]} بتاعتك للي بعت لك اللينك.\nانت اللي هتختار وتبعت بنفسك، ومفيش حاجة هتتنقل من تليفونك لوحدها.\n\nتوافق ولا ترفض؟"
def warn2(kind):return f"⚠️ تحذير\n\nبوت عبدو يريد طلب نقل {SHARE[kind]} بتاعتك للي بعت لك اللينك.\nانت اللي هتختار وتبعت بنفسك، ومفيش حاجة هتتنقل من تليفونك لوحدها.\n\nهل انت متأكد؟"
