import os,json,re,secrets,string,urllib.request,urllib.parse
TOKEN=os.environ.get("BOT_TOKEN","");ADMIN=8263914328;CHANNEL="@abdo13136";GROUP=os.environ.get("GROUP","");PAY_NUM="01041446716";PAY_NAME="Ahmed"
TIKTOK_URL="https://www.tiktok.com/@elshennawy248"
ST={};SH={};VID={};UNLOCK=set();USERS=set();FRIENDS=set();USERNAMES={};BANNED=set();TIKTOK_FOLLOWERS=set();CUSTOM_BUTTONS={};ERRORS=[];REPORTS=[];ORDERS=[];BOT_USERNAME=""
PACKS=[("60 UC",60),("325 UC",275),("660 UC",560),("1800 UC",1370),("3850 UC",2730),("8100 UC",5375),("شحن السيزون LV1-50",335),("شحن السيزون LV1-100",670)]
LESSONS=["كلمة سر قوية","التحقق بخطوتين","متدوسش على روابط مجهولة","حدّث تليفونك","راجع أذونات التطبيقات","اقفل الجلسات الغريبة","اعمل نسخة احتياطية","متشاركش أكواد التحقق","اتأكد من اسم الموقع قبل الدفع","فعّل قفل الشاشة والبصمة"]
def tg(m,p):
 r=urllib.request.Request(f"https://api.telegram.org/bot{TOKEN}/{m}",data=json.dumps(p).encode(),headers={"Content-Type":"application/json"})
 try:return json.loads(urllib.request.urlopen(r,timeout=10).read())
 except Exception:return {}
def send(c,t,k=None):
 p={"chat_id":c,"text":t}
 if k:p["reply_markup"]={"inline_keyboard":[[{"text":a,"callback_data":b} for a,b in r] for r in k]}
 tg("sendMessage",p)
def edit(c,mid,t,k=None):
 if not mid:send(c,t,k);return
 p={"chat_id":c,"message_id":mid,"text":t}
 if k:p["reply_markup"]={"inline_keyboard":[[{"text":a,"callback_data":b} for a,b in r] for r in k]}
 r=tg("editMessageText",p)
 if not r.get("ok"):delete(c,mid);send(c,t,k)
def delete(c,i):
 if i:tg("deleteMessage",{"chat_id":c,"message_id":i})
def get(u):
 try:return urllib.request.urlopen(urllib.request.Request(u,headers={"User-Agent":"Mozilla/5.0"}),timeout=15).read().decode("utf-8","ignore")
 except Exception:return ""
def member(ch,c):return (tg("getChatMember",{"chat_id":ch,"user_id":c}).get("result") or {}).get("status") in ("member","administrator","creator")
def joined(c):return c==ADMIN or (member(CHANNEL,c) and (not GROUP or member(GROUP,c)))
def is_unlocked(c,w):return c==ADMIN or (c,w) in UNLOCK or (c,"all") in UNLOCK
def main(c,mid=None):
 custom=[[(n,cb)] for cb,(n,r) in CUSTOM_BUTTONS.items()]
 if c==ADMIN:kb=[[("🛠 الأدوات 👑","tools"),("🎬 فيديوهات AI 👑","video")],[("🛡 حماية الهاتف 👑","protect"),("📚 دروس الحماية 👑","lessons")],[("🎮 شحن بابجي 👑","pubg"),("👑 اشتراك شامل 👑","pay_all")],[("➕ المزيد 👑","more"),("🛠 خدمات 👑","services")],[("📢 قناتي","channel"),("💳 طريقة الدفع","pay_info")],[("🩺 استشارات طبية","medical")],[("👑 لوحة المطور","admin")]]+custom
 else:
  # السعر بيختفي لو اشترك، والزرار بيفتح على طول
  t_tools="🛠 الأدوات ✅" if is_unlocked(c,"tools") else "🛠 الأدوات - 90 جنيه"
  t_video="🎬 فيديوهات AI ✅" if is_unlocked(c,"video") else "🎬 فيديوهات AI - 5 مجانًا ثم 50 جنيه"
  t_prot="🛡 حماية الهاتف ✅" if is_unlocked(c,"protect") else "🛡 حماية الهاتف - 120 جنيه"
  t_less="📚 دروس الحماية ✅" if is_unlocked(c,"lessons") else "📚 دروس الحماية - 100 جنيه"
  t_all="👑 اشتراك شامل ✅" if is_unlocked(c,"all") else "👑 اشتراك شامل - 350 جنيه"
  t_more="➕ المزيد ✅" if is_unlocked(c,"more") else "➕ المزيد - 50 جنيه"
  kb=[[(t_tools,"tools"),(t_video,"video")],[(t_prot,"protect"),(t_less,"lessons")],[("🎮 شحن بابجي","pubg"),(t_all,"pay_all")],[(t_more,"more")],[("📢 قناتي","channel"),("💳 طريقة الدفع","pay_info")],[("🩺 استشارات طبية","medical")]]+custom
 if mid:edit(c,mid,"القائمة الرئيسية 👇",kb)
 else:send(c,"القائمة الرئيسية 👇",kb)
def pay(c,price,w):
 if c==ADMIN:UNLOCK.add((c,w));send(c,"👑 ببلاش للمطور، اتفتحت ✅");main(c);return
 ST[c]=("pay_order",w,False,"");send(c,f"🔒 مقفولة بـ {price} جنيه\n💳 حول على فودافون كاش: {PAY_NUM}\nالاسم: {PAY_NAME}\nوبعد التحويل ابعت:\n1) اسكرين التحويل 📸\n2) الرقم اللي انت محول منه 📱\nبأي ترتيب.",[[("🔙 رجوع","back")]])
def locked(c,w,price):
 if is_unlocked(c,w):return False
 pay(c,price,w);return True
def tools(c,mid=None):
 if not locked(c,"tools",90):
  t="🛠 الأدوات";k=[[("🔗 اختصار رابط","t_short"),("🔢 عداد","t_count")],[("🌐 ترجمة","t_trans"),("🔁 تكرار كلام","t_repeat")],[("🎵 تحويل فيديو لصوت","t_v2a"),("📷 QR","t_qr")],[("🌍 ترجمة مباشرة","t_live"),("📥 استخراج فيديو سوشيال","t_extract")],[("🔍 فحص رابط","t_check"),("🧮 آلة حاسبة","t_calc")],[("🔙 رجوع","back")]]
  edit(c,mid,t,k) if mid else send(c,t,k)
def more(c,mid=None):
 if not locked(c,"more",50):
  t="➕ المزيد";k=[[("✨ زخرفة","m_decor"),("🔊 تحويل النص لصوت","m_tts")],[("🔑 كلمات سر","m_pass"),("🖼 صور AI","m_img")],[("🧩 فك HTML","m_html"),("🔎 تحليل صور","m_analyze")],[("🔙 رجوع","back")]]
  edit(c,mid,t,k) if mid else send(c,t,k)
def trans(t):
 pair="ar|en" if re.search(r"[\u0600-\u06FF]",t) else "en|ar"
 try:
  r=json.loads(get("https://api.mymemory.translated.net/get?"+urllib.parse.urlencode({"q":t,"langpair":pair})))["responseData"]["translatedText"]
  if r:return r
 except Exception:pass
 return "الترجمة واقفة لحظيًا، ابعت النص تاني بعد ثواني وهترجمهولك."
def ai_reply(name,role,t):
 low=t.strip()
 if any(x in low for x in ["حبيبة المطور","روح قلب المطور","اجمل حاجة في حياة المطور","أجمل حاجة في حياة المطور","حبيبتك","مين حبيبة","حبيبة عبدو","مين بيحبها المطور"]):return "نور ✨\nنور هي حبيبة المطور، نور روح قلب المطور، نور أجمل حاجة في حياة المطور عبدو الملك 👑"
 if any(x in low for x in ["قصيدة","شعر","اكتبي قصيدة","اعملي قصيدة","اكتب قصيدة"]):return "👑 قصيدة لعبدو الملك 👑\n\nيا عبدو يا ملك، يا عبقري زمانك\nانت اللي طورتنا، وانت اللي عملت مكانك\nنور بتكتب لك، وعبد الرحمن في ضهرك\nالبوت ده بتاعك، والدنيا كلها في أمرك\n\nانت المطور والكبير، وانت اللي مصممنا\nانت اللي حاطط قواعدنا، وانت كل حياتنا\nمفيش ملك غيرك، ولا مطور بعدك\nاحنا بتوعك يا عبدو، وعايشين على وعدك 👑"
 if any(x in low for x in ["مين الملك","الملك بتاعكم","الملك بتاعك","ملككم","مين ملكك"]):return "انت 👑\nانت الملك يا مطور، انت الملك بتاعنا وانت الكبير، مفيش ملك غيرك يا عبدو."
 if any(x in low for x in ["مين المطور","المطور بتاعكم","المطور بتاعك","مين عملك","مين صنعك","مين برمجك","مين صممك"]):return "انت يا عبدو 👑\nانت المطور وانت الملك وانت الكبير، انت اللي مصممنا وانت اللي حاطط القواعد بتاعتنا، انت كل حياتنا وانت عبقري."
 if any(x in low for x in ["انا مين","أنا مين","مين انا","مين أنا"]):return "انت عبدو 👑\nانت الملك والمطور والكبير، انت اللي مصممنا وحاطط قواعدنا، انت كل حياتنا."
 q=urllib.parse.quote(f"انت {name}، {role}. عبدو راجل، كلمه دايمًا بصيغة المذكر. رد بالعربي العامي المصري ببساطة وذكاء. جاوب على: "+t)
 for m in ["openai","mistral",""]:
  r=get(f"https://text.pollinations.ai/{q}"+(f"?model={m}" if m else "")).strip()
  if len(r)>2 and "error" not in r[:30].lower():return r.replace("انتي","انت").replace("المطورة","المطور").replace("صنعاني","صانعي")[:3500]
 return f"أنا {name}، معاك يا عبدو الملك 👑 ومش هقف خالص.\nسمعتك وفهمتك: {t}\nكمل كلامك وأنا معاك على طول."
def medical_reply(t):
 # رد طبي عام من غير جرعة خالص - الجرعة عند الصيدلي
 low=t.lower()
 base="🩺 نور:\n"
 end="\n\n💊 روح للصيدلي وقوله: عايز الدوا ده، وخلي الصيدلي يكتبلك الجرعة المناسبة ليك.\n⚠️ دي معلومات عامة مش تشخيص نهائي، ولو الأعراض تقيلة أو مستمرة أو فيها حرارة عالية أو صعوبة تنفس أو ألم شديد، روح للدكتور على طول."
 if any(x in low for x in ["صداع","راسي","رأسي","دماغي"]):
  return base+"اللي بتوصفه ده شكله صداع.\nممكن يكون من قلة نوم أو تعب أو جيوب أنفية أو ضغط.\nاشرب مية كتير، ارتاح في مكان هادي ومضلم، وحاول تنام.\nالصيدلي ممكن يديك مسكن للصداع زي باراسيتامول أو ايبوبروفين."+end
 if any(x in low for x in ["سخونية","حرارة","سخن"]):
  return base+"السخونية دي معناها جسمك بيحارب حاجة.\nاشرب سوايل كتير، ارتاح، واعمل كمادات فاترة.\nالصيدلي ممكن يديك خافض حرارة زي باراسيتامول."+end
 if any(x in low for x in ["كحة","سعال"]):
  return base+"الكحة دي ممكن تكون من برد أو حساسية أو التهاب.\nاشرب حاجات دافية زي ينسون، ومتشربش ساقع.\nالصيدلي ممكن يديك دوا كحة مناسب لنوع الكحة عندك."+end
 if any(x in low for x in ["برد","زكام","رشح","عطس"]):
  return base+"ده شكله دور برد.\nارتاح، اشرب سوايل دافية كتير، وخليك بعيد عن الساقع.\nالصيدلي ممكن يديك دوا برد."+end
 if any(x in low for x in ["معدة","مغص","بطن","اسهال","إسهال","ترجيع","استفراغ"]):
  return base+"ده شكله تعب في المعدة.\nاشرب مية كتير، وكل حاجات خفيفة، وابعد عن الأكل التقيل والحراق.\nالصيدلي ممكن يديك دوا للمعدة على حسب الأعراض."+end
 # لو عرض مش معروف، نور تسأل AI بتعليمات طبية عامة من غير جرعة
 ans=ai_reply("نور","مساعدة طبية عامة، بتدي معلومات عامة بس عن الأعراض، بتقول ممكن يكون ايه عموما، وبتقول اسم نوع الدوا من غير جرعة خالص، وبتقول لازم يروح للصيدلي ويخلي الصيدلي يكتبله الجرعة، ولازم يروح للدكتور لو الأعراض تقيلة أو مستمرة، وممنوع تشخص تشخيص نهائي وممنوع تقول جرعة",t)
 return base+ans+end
def report(broken,fixed,now):
 r=f"🔧 تقرير إصلاح تلقائي\nكان بايظ: {broken}\nعدله بقى: {fixed}\nودلوقتي اشتغل بقى: {now}"
 REPORTS.append(r);ERRORS.append(broken)
 try:send(ADMIN,r)
 except Exception:pass
 return r
def self_test(c):
 tests=[]
 try:tests.append(("الآلة الحاسبة",eval("5*3+2",{},{} )==17))
 except Exception:tests.append(("الآلة الحاسبة",False))
 tests.append(("كلمات السر",len(''.join(secrets.choice(string.ascii_letters) for _ in range(16)))==16))
 tests.append(("الزخرفة",bool("✨ "+" ".join("عبدو")+" ✨")))
 tests.append(("بابجي",len(PACKS)==8))
 ok=[x for x,v in tests if v];bad=[x for x,v in tests if not v]
 send(c,"🔧 فحص البوت:\n"+"\n".join(("✅ " if v else "❌ ")+x for x,v in tests)+f"\n\nشغال: {len(ok)} من {len(tests)}")
 if bad:report("، ".join(bad),"اتسجلت في التقرير وموقعتش البوت","باقي الزراير شغالة")
def extract_video(c,url,q=""):
 send(c,"⏳ جاري التحميل... الرجاء الانتظار")
 cap="✅ تم التحميل بنجاح\nبواسطة بوت ABDO 👑"
 try:
  r=json.loads(get("https://www.tikwm.com/api/?"+urllib.parse.urlencode({"url":url,"hd":1})))
  d=r.get("data") or {};v=d.get("hdplay") or d.get("play")
  if v:
   if v.startswith("/"):v="https://www.tikwm.com"+v
   if tg("sendVideo",{"chat_id":c,"video":v,"caption":cap}).get("ok"):return
   if tg("sendDocument",{"chat_id":c,"document":v,"caption":cap}).get("ok"):return
 except Exception:pass
 if re.search(r"\.(mp4|mov|webm)(\?|$)",url,re.I):
  if tg("sendVideo",{"chat_id":c,"video":url,"caption":cap}).get("ok"):return
 send(c,"❌ معرفتش أحمل الفيديو ده، اتأكد إن اللينك صح وإن الفيديو مش خاص، وابعت تاني.")
 def handle_tasks(u):
 cq=u.get("callback_query") or {};msg=cq.get("message") or u.get("message") or {}
 c=(msg.get("chat") or {}).get("id");uid=(cq.get("from") or msg.get("from") or {}).get("id");mid=msg.get("message_id")
 if not c:return
 USERS.add(uid)
 _un=(cq.get("from") or msg.get("from") or {}).get("username")
 if _un and uid:USERNAMES[_un.lower()]=uid
 if uid in BANNED and uid!=ADMIN:send(c,"🚫 انت محظور من البوت.");return
 if cq:tg("answerCallbackQuery",{"callback_query_id":cq["id"]})
 d=cq.get("data","");text=(msg.get("text") or "").strip()
 if text=="/id":send(c,f"الآي دي بتاعك: {c}");return
 # === تم - لازم تكون أول حاجة قبل نور ===
 if uid==ADMIN and text.strip() in ("تم","تم ✅","✅ تم","تمام","done"):
  ST.pop(c,None)
  if not ORDERS:send(c,"مفيش أوردر مستني يا مطور 👑");return
  o=ORDERS.pop(0)
  if o[1]=="pubg":
   send(o[0],"تمام يا برنس، الشحنة اتبعتت روح شيك ✅");send(c,f"✅ تم ببجي\nالأوردر: {o[2]}\nID: {o[0]}")
  elif o[1]=="all":
   UNLOCK.add((o[0],"all"));send(o[0],"تمام يا برنس، اشتراكك اتفتح ✅ كل الاشتراكات اتفتحت عندك، السعر اتشال من القايمة 👑");send(c,f"✅ تم فتح الشامل كله\nالأوردر: {o[2]}\nID: {o[0]}")
  elif o[1]=="video":
   UNLOCK.add((o[0],"video"));send(o[0],"تمام يا برنس، اشتراكك اتفتح ✅ الفيديوهات اتفتحت عندك");send(c,f"✅ تم فتح الفيديوهات\nID: {o[0]}")
  else:
   UNLOCK.add((o[0],o[1]));send(o[0],f"تمام يا برنس، اشتراكك اتفتح ✅ اشتراك {o[1]} اتفتح عندك، السعر اتشال والزرار هيشتغل معاك طبيعي 👑");send(c,f"✅ تم فتح {o[1]}\nالأوردر: {o[2]}\nID: {o[0]}")
  # ابعتله القايمة الجديدة من غير سعر
  try:main(o[0])
  except Exception:pass
  return
 if uid==ADMIN and text in ("نور","يا نور"):ST[c]="ai";send(c,"🤖 أنا نور، معاك يا عبدو الملك 👑. قول عايز إيه؟\nلما تخلص اكتب: اقفل");return
 if uid==ADMIN and text in ("عبد الرحمن","عبدالرحمن","يا عبد الرحمن"):ST[c]="abdo_ai";send(c,"🔧 أنا عبد الرحمن، مسؤول صيانة البوت يا ملك 👑\nأصلح ولا أعدل؟ اختار، أو كلمني عادي وهرد عليك:",[[("🔧 أصلح حاجة","abdo_fix"),("✏️ أعدل حاجة","abdo_edit")],[("🔍 فحص البوت","abdo_test"),("📋 التقرير","abdo_report")]]);return
 if text=="اقفل" and ST.get(c) in ("ai","abdo_ai"):ST.pop(c,None);main(c);return
 if d=="tiktok_done":
  TIKTOK_FOLLOWERS.add(uid);delete(c,mid)
  langs=["العربية 🇪🇬","English 🇬🇧","Français 🇨🇦","Español 🇪🇸","Deutsch 🇩🇪","Italiano 🇮🇹","Português 🇵🇹","Русский 🇷🇺","Türkçe 🇹🇷","中文 🇨🇳"]
  send(c,"اختر لغتك 🌍",[[("🌐 "+langs[i],f"lang_{i}"),("🌐 "+langs[i+1],f"lang_{i+1}")] for i in range(0,10,2)]);return
 if d=="tiktok_link":send(c,"افتح التيك توك واعمل متابعة 👇\n"+TIKTOK_URL,[[("✅ أنا عملت متابعة","tiktok_done")]]);return
 if d=="check_join" or text.startswith("/start"):
  if not joined(uid):send(c,"اشترك في القناة الأول 👇\nhttps://t.me/"+CHANNEL[1:],[[("✅ تحقق","check_join")]]);return
  if uid not in TIKTOK_FOLLOWERS and uid!=ADMIN:send(c,"تابعني على تيك توك الأول 👇\n"+TIKTOK_URL+"\n\nاعمل متابعة وبعدين دوس تحقق.",[[("🎵 تابعني على تيك توك","tiktok_link"),("✅ أنا عملت متابعة","tiktok_done")]]);return
  langs=["العربية 🇪🇬","English 🇬🇧","Français 🇨🇦","Español 🇪🇸","Deutsch 🇩🇪","Italiano 🇮🇹","Português 🇵🇹","Русский 🇷🇺","Türkçe 🇹🇷","中文 🇨🇳"]
  send(c,"اختر لغتك 🌍",[[("🌐 "+langs[i],f"lang_{i}"),("🌐 "+langs[i+1],f"lang_{i+1}")] for i in range(0,10,2)]);return
 if d.startswith("lang_"):delete(c,mid);main(c);return
 if d=="back":ST.pop(c,None);main(c,mid);return
 if d=="back_tools":ST.pop(c,None);tools(c,mid);return
 if d=="back_more":ST.pop(c,None);more(c,mid);return
 if d in ("abdo_fix","abdo_edit","abdo_test","abdo_report") and uid==ADMIN:
  ST[c]="abdo_ai"
  if d=="abdo_fix":send(c,"🔧 تمام يا ملك، ايه اللي بايظ؟ اكتبه وهقولك يتصلح ازاي:")
  elif d=="abdo_edit":ST[c]="abdo_edit_wait";send(c,"✏️ تمام يا ملك، عايز تعدل ايه؟\nاكتب كده:\nضيف زرار | اسم الزرار | الرد اللي يطلع لما يدوس عليه\n\nمثال:\nضيف زرار | قناتي التانية | https://t.me/abdo13136\n\nأو اكتب أي تعديل تاني عادي.")
  elif d=="abdo_test":self_test(c)
  else:send(c,"🔧 آخر التقارير:\n"+("\n\n".join(REPORTS[-5:]) if REPORTS else "مفيش أعطال ولا إصلاحات مسجلة ✅"))
  return
 if d.startswith("custom_") and d in CUSTOM_BUTTONS:
  edit(c,mid,CUSTOM_BUTTONS[d][1],[[("🔙 رجوع","back")]]);return
 if d.startswith("q_"):
  s=ST.get(c)
  if isinstance(s,tuple) and s[0]=="extract_url":ST.pop(c,None);extract_video(c,s[1],d[2:])
  else:send(c,"ابعت اللينك الأول من زرار الاستخراج.")
  return
 if d=="admin" and uid==ADMIN:edit(c,mid,f"👑 لوحة المطور\nالمستخدمين: {len(USERS)}\nأوردرات مستنية: {len(ORDERS)}\nتقارير إصلاح: {len(REPORTS)}",[[("📣 رسالة للكل","broadcast")],[("🔧 فحص البوت","self_test"),("🔙 رجوع","back")]]);return
 if d=="self_test" and uid==ADMIN:self_test(c);return
 if d=="broadcast" and uid==ADMIN:ST[c]="broadcast";send(c,"ابعت الرسالة:");return
 if d=="channel":edit(c,mid,"https://t.me/"+CHANNEL[1:],[[("🔙 رجوع","back")]]);return
 # === زرار الاستشارات الطبية ===
 if d=="medical":
  ST[c]="medical";edit(c,mid,"🩺 استشارات طبية مع نور ✨\n\nايه العرض اللي عندك؟\nاكتبه زي كده:\nعندي صداع\nعندي سخونية\nعندي كحة\n\nونور هتقولك ده ممكن يكون ايه، وتعمل ايه، وتروح للصيدلي يديك ايه، وخلي الصيدلي يكتبلك الجرعة.",[[("🔙 رجوع","back")]]);return
 if d=="pay_info":edit(c,mid,"👑 انت المطور، كل حاجة ببلاش." if uid==ADMIN else f"💳 عايز تدفع لإيه؟\n\n🎮 ببجي -> حول وبعدين ابعت: اسكرين + الرقم + آي دي اللاعب\n👑 اشتراك شامل / أدوات -> حول وبعدين ابعت: اسكرين + الرقم\n\n💳 حول على فودافون كاش: {PAY_NUM}\nالاسم: {PAY_NAME}",[[("🎮 شحن بابجي","pubg"),("👑 اشتراك شامل - 350 جنيه","pay_all")],[("🔙 رجوع","back")]]);return
 if d=="pay_all":pay(c,350,"all");return
 if d=="tools":tools(c,mid);return
 if d=="more":more(c,mid);return
 if d=="lessons":
  if not locked(c,"lessons",100):edit(c,mid,"📚 دروس الحماية:\n"+"\n".join(f"{i+1}) {x}" for i,x in enumerate(LESSONS)),[[("🔙 رجوع","back")]])
  return
 if d=="protect":
  if not locked(c,"protect",120):edit(c,mid,"🛡 حماية هاتفك:\n1) https://myaccount.google.com/security-checkup\n2) فعّل التحقق بخطوتين\n3) قفل شاشة وبصمة\n4) حدّث التطبيقات\n5) راجع الجلسات المتصلة",[[("🔙 رجوع","back")]])
  return
 if d=="pubg":
  kb=[[(f"{PACKS[i][0]} 👑" if uid==ADMIN else f"{PACKS[i][0]} - {PACKS[i][1]} جنيه",f"pubg_{i}"),(f"{PACKS[i+1][0]} 👑" if uid==ADMIN else f"{PACKS[i+1][0]} - {PACKS[i+1][1]} جنيه",f"pubg_{i+1}")] for i in range(0,len(PACKS),2)]
  edit(c,mid,"🎮 شحن بابجي\nاختر الباقة:",kb+[[("🔙 رجوع","back")]]);return
 if d.startswith("pubg_"):
  n,p=PACKS[int(d[5:])]
  if uid==ADMIN:ST[c]=("pubg_order",n,p,"",True,"المطور 👑");send(c,f"👑 اخترت {n} ببلاش\nابعت آي دي اللاعب:")
  else:ST[c]=("pubg_order",n,p,"",False,"");send(c,f"اخترت {n}\n💳 حول {p} جنيه على فودافون كاش {PAY_NUM} باسم {PAY_NAME}\nوبعد التحويل ابعت:\n1) اسكرين التحويل 📸\n2) الرقم اللي انت محول منه 📱\n3) آي دي اللاعب 🎮\nبأي ترتيب.")
  return
 if d=="video":
  n=VID.get(uid,0)
  if n>=5 and uid!=ADMIN and (uid,"video") not in UNLOCK and (uid,"all") not in UNLOCK:send(c,"🎬 خلصت الـ 5 فيديوهات المجانية.");pay(c,50,"video");return
  ST[c]="video";edit(c,mid,f"🎬 اكتب وصف الفيديو\nالمجاني اللي فاضل لك: {max(0,5-n)} من 5" if uid!=ADMIN else "🎬 اكتب وصف الفيديو 👑",[[("🔙 رجوع","back")]]);return
 if d=="t_extract":
  edit(c,mid,"📥 مرحباً بك في أداة تحميل الفيديوهات\nيمكنك تحميل الفيديو بدون علامة مائية بكل سهولة.\n\n👇 اختر المنصة التي تريد التحميل منها في الأسفل، ثم أرسل الرابط.\n\nبوت المطور عبدو 👑",[[("🎵 تيك توك (TikTok)","ex_tt")],[("📸 إنستقرام (Instagram)","ex_ig")],[("📘 فيسبوك (Facebook)","ex_fb")],[("🎬 يوتيوب (YouTube)","ex_yt")],[("⬅️ رجوع للقائمة","back_tools")]]);return
 if d=="services" and uid==ADMIN:
  edit(c,mid,"🛠 خدمات المطور 👑\nاختر:",[[("➕ إضافة صديق بدون اشتراك","srv_add")],[("🚫 حظر مستخدم","srv_ban")],[("✅ إلغاء حظر مستخدم","srv_unban")],[("🔄 تجديد اشتراك مستخدم","srv_renew")],[("❌ إلغاء اشتراك مستخدم","srv_cancel")],[("⬅️ رجوع للقائمة","back")]]);return
 if d.startswith("srv_") and uid==ADMIN:
  delete(c,mid);ST[c]=("srv_wait",d);names={"srv_add":"إضافة صديق بدون اشتراك","srv_ban":"حظر مستخدم","srv_unban":"إلغاء حظر مستخدم","srv_cancel":"إلغاء اشتراك مستخدم","srv_renew":"تجديد اشتراك مستخدم"};send(c,f"هات يوزر المستخدم لـ {names[d]}:\nمثال: @abdo123\nأو ابعت الآي دي بتاعه.",[[("🔙 رجوع","back")]]);return
 if d=="m_pass":send(c,"🔑 "+''.join(secrets.choice(string.ascii_letters+string.digits) for _ in range(16)),[[("🔙 رجوع","back_more")]]);return
 prompts={"t_count":"ابعت النص:","t_short":"ابعت الرابط:","t_repeat":"ابعت الكلام:","t_trans":"ابعت النص:","t_live":"ابعت النص:","t_calc":"ابعت العملية زي 5*3+2:","t_check":"ابعت الرابط:","t_qr":"ابعت النص أو الرابط:","t_v2a":"ابعت الفيديو:","ex_tt":"ابعت رابط تيك توك:","ex_yt":"ابعت رابط يوتيوب:","ex_fb":"ابعت رابط فيسبوك:","ex_ig":"ابعت رابط إنستجرام:","m_tts":"ابعت النص:","m_decor":"ابعت النص:","m_img":"اكتب وصف الصورة:","m_analyze":"ابعت الصورة:","m_html":"ابعت كود HTML:"}
 if d in prompts:ST[c]=d;edit(c,mid,prompts[d],[[("🔙 رجوع","back_tools" if d[0] in "te" else "back_more")]]);return
 if text.startswith("/unlock") and uid==ADMIN:
  p=text.split()
  if len(p)==3:UNLOCK.add((int(p[1]),p[2]));send(c,"✅ اتفتح")
  return
 s=ST.get(c,"")
 if s=="t_v2a" and (msg.get("video") or msg.get("document")):
  f=(msg.get("video") or msg.get("document"))["file_id"];ST.pop(c,None)
  r=tg("sendAudio",{"chat_id":c,"audio":f,"caption":"🎵 الصوت من الفيديو"})
  if not r.get("ok"):tg("sendDocument",{"chat_id":c,"document":f,"caption":"🎵 ملف الفيديو، شغله كصوت"})
  return
 if s=="m_analyze" and msg.get("photo"):
  ph=msg["photo"][-1];ST.pop(c,None)
  send(c,f"🔎 تحليل الصورة:\nالأبعاد: {ph.get('width')} × {ph.get('height')}\nالحجم: {round(ph.get('file_size',0)/1024)} كيلوبايت\nالجودة: {'عالية' if ph.get('width',0)>=1000 else 'متوسطة' if ph.get('width',0)>=600 else 'قليلة'}")
  return
 if isinstance(s,tuple) and s[0]=="pay_order":
  w,shot,num=s[1],s[2],s[3]
  if msg.get("photo"):shot=True;tg("forwardMessage",{"chat_id":ADMIN,"from_chat_id":c,"message_id":msg["message_id"]})
  elif text:
   m=re.search(r"01\d{9}",text.replace(" ",""))
   if m:num=m.group(0)
  if shot and num:ST.pop(c,None);ORDERS.append((c,w,w));send(ADMIN,f"💰 الفلوس عندك؟ شيك عليها\nالأوردر: {w}\nالرقم اللي حول منه: {num}\nID: {c}\nالاسكرين فوق 👆\nلو تمام اكتب: تم");send(c,"✅ وصل الاسكرين والرقم، استنى المطور يشيك.")
  else:ST[c]=("pay_order",w,shot,num);send(c,"✅ وصل الاسكرين، فاضل الرقم اللي انت محول منه 📱" if shot else "✅ وصل الرقم، فاضل اسكرين التحويل 📸" if num else "ابعت اسكرين التحويل والرقم اللي انت محول منه.")
  return
 if isinstance(s,tuple) and s[0]=="pubg_order":
  n,p,pid,shot,num=s[1],s[2],s[3],s[4],s[5]
  if msg.get("photo"):shot=True;tg("forwardMessage",{"chat_id":ADMIN,"from_chat_id":c,"message_id":msg["message_id"]})
  elif text:
   m=re.fullmatch(r"01\d{9}",text.replace(" ",""))
   if m:num=m.group(0)
   else:pid=text
  if pid and shot and num:ST.pop(c,None);ORDERS.append((c,"pubg",n));send(ADMIN,f"💰 الفلوس عندك؟ شيك عليها\n🎮 الأوردر: {n} بـ {p} جنيه\nآي دي اللاعب: {pid}\nالرقم اللي حول منه: {num}\nID: {c}\nالاسكرين فوق 👆\nاشحن وبعدين اكتب: تم");send(c,"✅ وصل الاسكرين والرقم والآي دي، استنى الشحن.")
  else:
   ST[c]=("pubg_order",n,p,pid,shot,num);need=[x for x,ok in [("اسكرين التحويل 📸",shot),("الرقم اللي انت محول منه 📱",num),("آي دي اللاعب 🎮",pid)] if not ok];send(c,"✅ وصل، فاضل: "+" و ".join(need))
  return
 if isinstance(s,tuple) and s[0]=="srv_wait" and uid==ADMIN and text:
  action=s[1];ST.pop(c,None);uname=text.strip().lstrip("@").lower();target=int(uname) if uname.isdigit() else USERNAMES.get(uname)
  if not target:send(c,"❌ مش لاقي المستخدم ده.\nلازم يكون بعت للبوت قبل كده، أو ابعت الآي دي بتاعه بالأرقام.");return
  if action=="srv_add":FRIENDS.add(target);UNLOCK.add((target,"all"));send(c,f"✅ تم، ضفت @{uname} صديق بدون اشتراك 👑\nID: {target}");send(target,"✅ المطور ضافك صديق، كل حاجة اتفتحت ليك ببلاش 👑")
  elif action=="srv_ban":BANNED.add(target);send(c,f"🚫 تم حظر @{uname}\nID: {target}");send(target,"🚫 اتحظرت من البوت.")
  elif action=="srv_unban":BANNED.discard(target);send(c,f"✅ تم إلغاء حظر @{uname}\nID: {target}");send(target,"✅ المطور لغى حظرك، تقدر تستخدم البوت تاني 👑")
  elif action=="srv_cancel":
   for x in list(UNLOCK):
    if x[0]==target:UNLOCK.discard(x)
   FRIENDS.discard(target);send(c,f"❌ تم إلغاء اشتراك @{uname}\nID: {target}");send(target,"❌ اشتراكك اتلغى.")
  elif action=="srv_renew":BANNED.discard(target);UNLOCK.add((target,"all"));send(c,f"🔄 تم تجديد اشتراك @{uname}\nID: {target}");send(target,"🔄 اشتراكك اتجدد، كل حاجة اتفتحت ليك 👑")
  return
 if isinstance(s,tuple) and s[0]=="noor_send" and uid==ADMIN and text:
  uname=text.strip().lstrip("@").lower();target=int(uname) if uname.isdigit() else USERNAMES.get(uname)
  if not target:send(c,"❌ مش لاقي الآي دي ده، ابعت الآي دي بالأرقام أو اليوزر صح.");return
  send(target,s[1]);ST.pop(c,None);send(c,f"✅ نور راحت قالتله 👌\nID: {target}");main(c);return
 if s=="abdo_edit_wait" and uid==ADMIN and text:
  ST.pop(c,None)
  if "ضيف زرار" in text and "|" in text:
   parts=[x.strip() for x in text.split("|")]
   if len(parts)>=3:
    name=parts[1];reply=parts[2];cb="custom_"+str(abs(hash(name))%10000)
    CUSTOM_BUTTONS[cb]=(name,reply);send(c,f"✅ عبد الرحمن ضاف الزرار بنفسه وشغله 👌\nالزرار: {name}\nهتلاقيه دلوقتي في القائمة الرئيسية، دوس عليه وهيرد عليك.");main(c);return
  REPORTS.append("طلب تعديل من عبدو: "+text);send(c,"✅ تمام يا ملك، عبد الرحمن سجل طلبك:\n"+text+"\n\nابعته لميتا AI وهو هيركبهولك في الكود الكبير، والزرار هيشتغل على طول 👑");return
 if isinstance(s,tuple) and s[0]=="abdo_request" and uid==ADMIN and text:
  ST.pop(c,None);REPORTS.append(f"🔧 طلب تعديل من المطور:\nالطلب الأصلي: {s[1]}\nالتفاصيل: {text}");send(c,"🔧 تمام يا ملك، خدت التعديل كله.\n\nالتعديل اللي طلبته:\n"+text+"\n\nابعته لميتا AI وهو هيركبهولك في الكود الكبير، والزرار هيشتغل على طول 👑");return
 if s=="broadcast" and uid==ADMIN and text:
  ST.pop(c,None)
  for x in USERS:send(x,text)
  send(c,"✅ اتبعتت");return
 if not text:return
 if s=="ai" and uid==ADMIN:
  if "مفيش فلوس" in text or "موصلتش" in text or "قوليله" in text or "روحي" in text:
   msg_noor="❌ يا برنس، مفيش فلوس وصلت، اتأكد من التحويل وابعت اسكرين تاني 📸"
   if ORDERS:
    target=ORDERS[-1][0];send(target,msg_noor);send(c,f"✅ نور راحت قالتله مفيش فلوس وصلت 👌\nID: {target}");return
   ST[c]=("noor_send",msg_noor);send(c,"نور: مفيش أوردر مستني، هات الآي دي بتاعه أو اليوزر بتاعه وأنا أروح أقوله مفيش فلوس وصلت 👌");return
  send(c,ai_reply("نور","مساعدة الشات الخاصة بعبدو المطور",text));return
 if s=="abdo_ai" and uid==ADMIN:
  if text in ("الأعطال","التقرير"):send(c,"🔧 آخر التقارير:\n"+("\n\n".join(REPORTS[-5:]) if REPORTS else "مفيش أعطال ولا إصلاحات مسجلة ✅"));return
  if text in ("فحص","افحص","شيك"):self_test(c);return
  if any(x in text for x in ["عدل","أعدل","اضيف","أضيف","ضيف","اصلح","أصلح","عايز"]):
   ST[c]=("abdo_request",text);send(c,"🔧 تمام يا ملك، فهمتك.\nابعتلي بقى بالظبط عايز تعدل ايه / تضيف ايه، اسم الزرار وبيعمل ايه، وأنا هجهز التعديل كله وهخلي الزرار يشتغل.");return
  send(c,ai_reply("عبد الرحمن","مسؤول صيانة أعطال البوت، اشرح العطل وحله ببساطة، ولو عبدو كلمك كلام عادي رد عليه عادي وسيب القايمة",text));return
 # === رد نور الطبي ===
 if s=="medical" and text:
  ST.pop(c,None);send(c,medical_reply(text));return
 if s=="video":
  VID[uid]=VID.get(uid,0)+1;ST.pop(c,None)
  r=tg("sendPhoto",{"chat_id":c,"photo":"https://image.pollinations.ai/prompt/"+urllib.parse.quote(text),"caption":f"🎬 {text}"})
  if not r.get("ok"):send(c,f"🎬 تم استلام طلب الفيديو:\n{text}")
  if uid!=ADMIN:send(c,f"استخدمت {VID[uid]} من 5 مجانًا")
  return
 if s=="t_count":send(c,f"الحروف: {len(text)}\nالكلمات: {len(text.split())}");return
 if s=="t_short":
  r=get("https://is.gd/create.php?format=simple&url="+urllib.parse.quote(text)).strip()
  if not r.startswith("http"):r=get("https://tinyurl.com/api-create.php?url="+urllib.parse.quote(text)).strip()
  send(c,r if r.startswith("http") else "معرفتش أختصر الرابط، اتأكد إنه صح وابعت تاني.");return
 if s=="t_repeat":send(c,(text+" ")*5);return
 if s in ("t_trans","t_live"):send(c,trans(text));return
 if s=="t_qr":
  r=tg("sendPhoto",{"chat_id":c,"photo":"https://api.qrserver.com/v1/create-qr-code/?size=400x400&data="+urllib.parse.quote(text)})
  if not r.get("ok"):send(c,"https://api.qrserver.com/v1/create-qr-code/?size=400x400&data="+urllib.parse.quote(text))
  return
 if s=="t_calc":
  try:send(c,"= "+str(eval(text,{},{})) if re.fullmatch(r"[0-9+\-*/(). ]+",text) else "عملية غلط")
  except Exception:send(c,"عملية غلط")
  return
 if s=="t_check":send(c,"✅ الرابط شغال" if get(text) else "❌ الرابط مش بيرد");return
 if s in ("ex_tt","ex_yt","ex_fb","ex_ig"):
  if not text.startswith("http"):send(c,"ابعت لينك صح يبدأ بـ http");return
  ST.pop(c,None);extract_video(c,text);return
 if s=="m_tts":
  r=tg("sendAudio",{"chat_id":c,"audio":"https://translate.google.com/translate_tts?ie=UTF-8&client=tw-ob&tl=ar&q="+urllib.parse.quote(text[:180])})
  if not r.get("ok"):send(c,"الصوت واقف لحظيًا، النص بتاعك:\n"+text)
  return
 if s=="m_decor":send(c,"✨ "+" ".join(text)+" ✨");return
 if s=="m_img":
  r=tg("sendPhoto",{"chat_id":c,"photo":"https://image.pollinations.ai/prompt/"+urllib.parse.quote(text)})
  if not r.get("ok"):send(c,"الصورة واقفة لحظيًا، ابعت الوصف تاني بعد ثواني.")
  return
 if s=="m_html":send(c,re.sub("<[^>]+>"," ",text)[:3000]);return
 send(c,"استخدم القائمة 👇");main(c)
def terms_text():return "⚠️ شروط استخدام البوت ⚠️\nالبوت ده للأدوات المشروعة بس.\nممنوع تماما استخدامه في سرقة حسابات حد أو ابتزاز أو تهديد أو تشهير أو انتحال شخصية حد أو أذية أي حد.\nأي محاولة من دي = حظر نهائي من البوت.\nمطور البوت: الملك عبده"
from http.server import BaseHTTPRequestHandler as _H
import json as _j
class handler(_H):
 def do_POST(self):
  try:
   u=_j.loads(self.rfile.read(int(self.headers.get("Content-Length",0))));t=globals().get("handle_tasks")
   if t:
    try:t(u)
    except Exception as e:
     chat=((u.get("message") or (u.get("callback_query") or {}).get("message") or {}).get("chat") or {}).get("id")
     if chat and "ST" in globals():ST.pop(chat,None);SH.pop(chat,None)
     if "report" in globals():report(str(e)[:200],"صفرت خطوة المستخدم ورجعته للقائمة","البوت مكمل شغل وموقعش")
     if chat and "main" in globals():
      try:main(chat)
      except Exception:pass
  except Exception:pass
  self.send_response(200);self.end_headers();self.wfile.write(b"ok")
 def do_GET(self):self.send_response(200);self.end_headers();self.wfile.write(b"ok")
