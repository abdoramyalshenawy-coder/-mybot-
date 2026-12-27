import os,json,re,ast,html,secrets,string,urllib.request,urllib.parse
from http.server import BaseHTTPRequestHandler
TOKEN=os.environ.get("BOT_TOKEN","");ADMIN=int(os.environ.get("ADMIN_ID","0") or 0)
CHANNEL="@abdo13136";GROUP=os.environ.get("GROUP","");PAY_NUM="01041446716";PAY_NAME="Ahmed"
ST={};LANG={};VID={};UNLOCK=set()
def tg(m,p):
    r=urllib.request.Request(f"https://api.telegram.org/bot{TOKEN}/{m}",data=json.dumps(p).encode(),headers={"Content-Type":"application/json"})
    try:return json.loads(urllib.request.urlopen(r,timeout=15).read())
    except Exception:return {}
def send(cid,t,kb=None):
    p={"chat_id":cid,"text":t}
    if kb:p["reply_markup"]={"inline_keyboard":[[{"text":a,"callback_data":b} for a,b in row] for row in kb]}
    tg("sendMessage",p)
def geturl(u):
    try:return urllib.request.urlopen(urllib.request.Request(u,headers={"User-Agent":"Mozilla/5.0"}),timeout=20).read().decode("utf-8","ignore")
    except Exception:return ""
def member(chat,cid):
    r=tg("getChatMember",{"chat_id":chat,"user_id":cid})
    return (r.get("result") or {}).get("status") in ("member","administrator","creator")
def joined(cid):
    return member(CHANNEL,cid) and (not GROUP or member(GROUP,cid))
def main(cid):
    send(cid,"القائمة الرئيسية 👇",[[("🛠 الأدوات - 50 جنيه","tools")],[("🤖 صفاء المساعدة الذكية","ai")],[("🎬 صانع فيديوهات","video")],[("🔗 مشاركة شاملة - 100 جنيه","share")],[("🛡 حماية الهاتف","protect")],[("➕ المزيد - 70 جنيه","more")],[("👑 اشتراك شامل - 350 جنيه","pay_all")],[("💳 طريقة الدفع","pay_info"),("📢 قناتنا","channel")]])
def pay(cid,price,what):
    ST[cid]="pay_"+what
    send(cid,f"💳 الدفع: {price} جنيه\nحول على: {PAY_NUM}\nالاسم: {PAY_NAME}\n\nبعد التحويل ابعت اسكرين التحويل هنا.")
def locked(cid,what,price):
    if (cid,what) in UNLOCK or (cid,"all") in UNLOCK:return False
    pay(cid,price,what);return True
def tools(cid):
    if locked(cid,"tools",50):return
    send(cid,"🛠 الأدوات",[[("🔢 عداد","t_count"),("🔗 اختصار رابط","t_short")],[("🔁 تكرار","t_repeat"),("🌐 ترجمة","t_trans")],[("🎵 فيديو لصوت","t_v2a"),("📥 استخراج فيديو","t_extract")],[("🌍 ترجمة مباشرة","t_live"),("🧮 آلة حاسبة","t_calc")],[("🔍 فحص رابط","t_check")],[("🔙 رجوع","back")]])
def more(cid):
    if locked(cid,"more",70):return
    send(cid,"➕ المزيد",[[("🔊 نص لصوت","m_tts"),("✨ زخرفة","m_decor")],[("🖼 صور AI","m_img"),("🔑 كلمات سر","m_pass")],[("🔎 تحليل صور","m_analyze"),("🧩 فك HTML","m_html")],[("📢 قناتنا","channel"),("💳 طريقة الدفع","pay_info")],[("🔙 رجوع","back")]])
def calc(s):
    def ev(n):
        if isinstance(n,ast.Expression):return ev(n.body)
        if isinstance(n,ast.Constant):return n.value
        if isinstance(n,ast.BinOp):
            a,b=ev(n.left),ev(n.right)
            return {ast.Add:a+b,ast.Sub:a-b,ast.Mult:a*b,ast.Div:a/b,ast.Pow:a**b,ast.Mod:a%b}[type(n.op)]
        if isinstance(n,ast.UnaryOp):return -ev(n.operand)
        raise ValueError
    return ev(ast.parse(s,mode="eval"))
def translate(t):
    pair="ar|en" if re.search(r"[\u0600-\u06FF]",t) else "en|ar"
    r=geturl("https://api.mymemory.translated.net/get?"+urllib.parse.urlencode({"q":t,"langpair":pair}))
    try:return json.loads(r)["responseData"]["translatedText"]
    except Exception:return "معرفتش أترجم، جرب تاني."
def safaa(t):
    q=urllib.parse.quote("انت صفاء، مساعدة ذكية عندك معلومات عامة واسعة في التاريخ والجغرافيا والعلوم والرياضة والتقنية واللغة والفن. ردي بالعربي ببساطة ودقة، ولو المعلومة حديثة أو مش متأكدة منها قولي إنك مش متأكدة بدل ما تخترعي إجابة. جاوبي على: "+t)
    for url in [f"https://text.pollinations.ai/{q}?model=openai",f"https://text.pollinations.ai/{q}?model=mistral",f"https://text.pollinations.ai/{q}"]:
        r=geturl(url).strip()
        if len(r)>2 and "error" not in r[:30].lower():return r[:3500]
    return "أنا صفاء، الخدمة الأساسية واقفة لحظيًا واشتغلت بالوضع الاحتياطي. جرب تاني بعد شوية."
def handle(u):
    cq=u.get("callback_query") or {};msg=cq.get("message") or u.get("message") or {}
    cid=(msg.get("chat") or {}).get("id");uid=(cq.get("from") or msg.get("from") or {}).get("id")
    if not cid:return
    if cq:tg("answerCallbackQuery",{"callback_query_id":cq["id"]})
    d=cq.get("data","");text=(msg.get("text") or "").strip()
    if d=="check_join" or text=="/start":
        if not joined(uid):
            links=f"📢 القناة: https://t.me/{CHANNEL[1:]}"
            if GROUP:links+=f"\n👥 الجروب: https://t.me/{GROUP.lstrip('@')}"
            send(cid,"اشترك في القناة والجروب الأول 👇\n"+links,[[("✅ اشتركت، تحقق","check_join")]]);return
        langs=[("العربية","ar"),("English","en"),("Français","fr"),("Español","es"),("Deutsch","de"),("Italiano","it"),("Português","pt"),("Русский","ru"),("Türkçe","tr"),("中文","zh")]
        send(cid,"اختر لغتك 🌍",[[("🌐 "+langs[i][0],"lang_"+langs[i][1]),("🌐 "+langs[i+1][0],"lang_"+langs[i+1][1])] for i in range(0,10,2)]);return
    if d.startswith("lang_"):LANG[cid]=d[5:];main(cid);return
    if d=="back":ST.pop(cid,None);main(cid);return
    if d=="channel":send(cid,f"https://t.me/{CHANNEL[1:]}");return
    if d=="pay_info":send(cid,f"💳 حول على {PAY_NUM}\nالاسم: {PAY_NAME}\nوابعت الاسكرين بعد اختيار الخدمة.");return
    if d=="pay_all":pay(cid,350,"all");return
    if d=="tools":tools(cid);return
    if d=="more":more(cid);return
    if d=="ai":ST[cid]="ai";send(cid,"🤖 أنا صفاء، اسألني أي حاجة:");return
    if d=="protect":
        send(cid,"🛡 حماية هاتفك بجد:\n1) افتح فحص أمان جوجل الرسمي:\nhttps://myaccount.google.com/security-checkup\n2) فعّل التحقق بخطوتين\n3) حط قفل شاشة قوي\n4) حدّث التطبيقات والنظام\n5) متدوسش على روابط متعرفهاش");return
    if d=="share":
        send(cid,"🔗 مشاركة شاملة\nالاشتراك: 100 جنيه\n\nبقبولك انت هتختار بنفسك اللي هتشاركه وتبعته، ومفيش حاجة هتتاخد من تليفونك لوحدها.",[[("✅ قبول","share_accept"),("❌ رفض","share_reject")]]);return
    if d=="share_reject":send(cid,"❌ تم الرفض.");return
    if d=="share_accept":
        if locked(cid,"share",100):return
        send(cid,"اختر نوع المشاركة:",[[("📧 مشاركة إيميلات","share_opt_email")],[("🖼 مشاركة جميع الصور","share_opt_photos")],[("🎬 مشاركة جميع الفيديوهات","share_opt_videos")],[("⚽ روابط حسابات بيس","share_opt_pes")],[("🎮 مشاركة روابط حسابات بابجي","share_opt_pubg")],[("➕ أخرى","share_opt_other")]]);return
    if d=="video":
        n=VID.get(cid,0)
        if n>=5 and (cid,"video") not in UNLOCK and (cid,"all") not in UNLOCK:pay(cid,50,"video");return
        ST[cid]="video";send(cid,f"🎬 اكتب وصف الفيديو (استخدمت {n}/5 مجاني):");return
    if d=="t_extract":
        send(cid,"📥 اختر المنصة:",[[("تيك توك","ex_tt"),("فيسبوك","ex_fb"),("إنستجرام","ex_ig")],[("🔙 رجوع","tools")]]);return
    if d=="m_pass":
        send(cid,"🔑 "+''.join(secrets.choice(string.ascii_letters+string.digits) for _ in range(16)));return
    prompts={"t_count":"ابعت النص وأنا أعده:","t_short":"ابعت الرابط:","t_repeat":"ابعت النص اللي يتكرر:","t_trans":"ابعت النص للترجمة:","t_live":"ابعت أي نص وهترجمه على طول:","t_calc":"ابعت العملية زي 5*3+2:","t_check":"ابعت الرابط للفحص:","t_v2a":"ابعت الفيديو:","ex_tt":"ابعت رابط تيك توك:","ex_fb":"ابعت رابط فيسبوك:","ex_ig":"ابعت رابط إنستجرام:","m_tts":"ابعت النص لتحويله لصوت:","m_decor":"ابعت النص للزخرفة:","m_img":"اكتب وصف الصورة:","m_analyze":"ابعت الصورة:","m_html":"ابعت كود HTML:"}
    if d in prompts or d.startswith("share_opt_"):
        ST[cid]=d;send(cid,prompts.get(d,"ابعت بنفسك اللي عايز تشاركه:"));return
    if text.startswith("/unlock") and uid==ADMIN:
        p=text.split()
        if len(p)==3:UNLOCK.add((int(p[1]),p[2]));send(cid,"✅ اتفتح")
        return
    s=ST.get(cid,"")
    if s.startswith("pay_"):
        if msg.get("photo"):
            if ADMIN:tg("forwardMessage",{"chat_id":ADMIN,"from_chat_id":cid,"message_id":msg["message_id"]});send(ADMIN,f"دفع {s} من {cid}\nللتفعيل: /unlock {cid} {s[4:]}")
            ST.pop(cid,None);send(cid,"✅ وصل الاسكرين، هيتم المراجعة والتفعيل.")
        else:send(cid,"ابعت اسكرين التحويل صورة.")
        return
    if s.startswith("share_opt_"):
        ST.pop(cid,None)
        if ADMIN:tg("forwardMessage",{"chat_id":ADMIN,"from_chat_id":cid,"message_id":msg["message_id"]});send(ADMIN,f"مشاركة {s} من {cid}")
        send(cid,"✅ تم الاستلام.");return
    if not text:return
    if s=="ai":send(cid,safaa(text));return
    if s=="video":VID[cid]=VID.get(cid,0)+1;ST.pop(cid,None);send(cid,f"🎬 تم استلام طلب الفيديو رقم {VID[cid]}:\n{text}");return
    if s=="t_count":send(cid,f"الحروف: {len(text)}\nالكلمات: {len(text.split())}");return
    if s=="t_short":send(cid,geturl("https://is.gd/create.php?format=simple&url="+urllib.parse.quote(text)) or "رابط غلط");return
    if s=="t_repeat":send(cid,(text+" ")*5);return
    if s in ("t_trans","t_live"):send(cid,translate(text));return
    if s=="t_calc":
        try:send(cid,"= "+str(calc(text)))
        except Exception:send(cid,"عملية غلط")
        return
    if s=="t_check":send(cid,"✅ الرابط شغال" if geturl(text) else "❌ الرابط مش بيرد أو غلط");return
    if s in ("ex_tt","ex_fb","ex_ig"):send(cid,"📥 وصل الرابط، جاري المعالجة:\n"+text);return
    if s=="t_v2a":send(cid,"وصل الفيديو.");return
    if s=="m_tts":tg("sendAudio",{"chat_id":cid,"audio":"https://translate.google.com/translate_tts?ie=UTF-8&client=tw-ob&tl=ar&q="+urllib.parse.quote(text[:180])});return
    if s=="m_decor":send(cid,"✨ "+" ".join(text)+" ✨");return
    if s=="m_img":tg("sendPhoto",{"chat_id":cid,"photo":"https://image.pollinations.ai/prompt/"+urllib.parse.quote(text)});return
    if s=="m_analyze":send(cid,"وصلت الصورة ✅");return
    if s=="m_html":send(cid,html.unescape(re.sub("<[^>]+>"," ",text))[:3500]);return
    main(cid)
class handler(BaseHTTPRequestHandler):
    def do_GET(self):self.send_response(200);self.end_headers();self.wfile.write(b"ok")
    def do_POST(self):
        n=int(self.headers.get("Content-Length") or 0)
        try:handle(json.loads(self.rfile.read(n) or b"{}"))
        except Exception as e:
            if ADMIN:send(ADMIN,f"⚠️ خطأ تم تجاوزه تلقائيًا:\n{e}")
        self.send_response(200);self.end_headers();self.wfile.write(b"ok")
