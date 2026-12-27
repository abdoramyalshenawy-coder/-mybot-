import os,json,requests,random,string,re,base64,html
from http.server import BaseHTTPRequestHandler
TOKEN=os.environ.get("BOT_TOKEN");CH="@abdo13136";API=f"https://api.telegram.org/bot{TOKEN}"
AID=8263914328;AU="@ABDOMOTAWER";PN="01041446716";PNA="Ahmed"
BAN=set();ST={};ACT={};LIVE={};VID={};VCNT={}
MORE={"zakhrafa":"✨ زخرفة","tts":"🔊 نص لصوت","repeat2":"🔁 تكرار","short2":"🔗 اختصار","trans2":"🌐 ترجمة","pass2":"🔐 كلمة سر","check2":"🔍 فحص رابط","dl":"📥 تحميل فيديو","quiz":"🧠 لعبة الأذكياء","tips":"💡 نصائح","ethical":"👨‍💻 هكر أخلاقي"}
def is_act(u,k=None):
    if u==AID: return True
    if k is None: return len(ACT.get(u,set()))>0
    return k in ACT.get(u,set()) or "prot_all" in ACT.get(u,set())
def add_act(u,k): ACT.setdefault(u,set()).add(k)
PR={"daily":10,"lessons":100,"shares":100,"prot_phone":200,"prot_social":200,"prot_link":70,"prot_py":100,"prot_all":500,"prot_pes":40,"prot_pubg":40,"video_maker":10,"uc60":60,"uc325":275,"uc660":560,"uc1800":1370,"uc3850":2730,"uc8100":5375,"season50":335,"season100":670}
NA={"daily":"🛠️ الأدوات","lessons":"📚 الدروس","shares":"🔐 مشاركات سرية","prot_phone":"🔒 حماية الهاتف","prot_social":"🛡️ حماية السوشيال","prot_link":"🔍 كاشف الروابط","prot_py":"🐍 بايثون","prot_all":"🔥 شامل","prot_pes":"⚽ بيس","prot_pubg":"🎮 بابجي","video_maker":"🎬 صانع فيديوهات","uc60":"🎮 60 شدة","uc325":"🎮 325 شدة","uc660":"🎮 660 شدة","uc1800":"🎮 1800 شدة","uc3850":"🎮 3850 شدة","uc8100":"🎮 8100 شدة","season50":"🎮 سيزون 50","season100":"🎮 سيزون 100"}
JA=["😂 مرة واحد محشش راح للدكتور قاله بنسى كتير، قاله من امتى؟ قاله من امتى ايه؟"]
STP={"prot_phone":["🔒 1: ببصمة + رقم سري","🔒 2: شغل العثور على هاتفي","🔒 3: امسح تطبيق غريب"],"prot_social":["🛡️ 1: غير كلمة السر","🛡️ 2: تحقق بخطوتين","🛡️ 3: اربط رقمك + ايميلك"],"prot_pes":["⚽ 1: اربط كونامي + جوجل","⚽ 2: تحقق بخطوتين","⚽ 3: غير الباسورد"],"prot_pubg":["🎮 1: اربط فيس + رقمك + ايميلك","🎮 2: تحقق بخطوتين","🎮 3: غير الباسورد"],"prot_link":["🔍 1: ابعت اللينك للبوت","🔍 2: لو مشكوك متدوسش"],"prot_py":["🐍 1: درس بايثون 1","🐍 2: جرب print"]}
LES={f"l{i}":f"📚 الدرس {i}\nشرح الدرس {i}.\n🎥 https://www.youtube.com/watch?v=rfscVS0vtbw" for i in range(1,101)}
def main_kb(cid=None):
    def p(a,b,k): return a if (cid and is_act(cid,k)) else b
    return {"inline_keyboard":[[{"text":p("📚 الدروس","📚 الدروس - 100 ج","lessons"),"callback_data":"lessons"},{"text":p("🛠️ الأدوات","🛠️ الأدوات - 10 ج","daily"),"callback_data":"daily"}],[{"text":p("🔒 حماية هاتف","🔒 حماية هاتف - 200 ج","prot_phone"),"callback_data":"prot_phone"},{"text":p("🛡️ حماية سوشيال","🛡️ حماية سوشيال - 200 ج","prot_social"),"callback_data":"prot_social"}],[{"text":p("🔍 كاشف روابط","🔍 كاشف روابط - 70 ج","prot_link"),"callback_data":"prot_link"},{"text":p("🐍 بايثون","🐍 بايثون - 100 ج","prot_py"),"callback_data":"prot_py"}],[{"text":p("🔥 شامل","🔥 شامل - 500 ج","prot_all"),"callback_data":"prot_all"}],[{"text":p("⚽ بيس","⚽ بيس - 40 ج","prot_pes"),"callback_data":"prot_pes"},{"text":p("🎮 بابجي","🎮 بابجي - 40 ج","prot_pubg"),"callback_data":"prot_pubg"}],[{"text":p("🔐 مشاركات سرية","🔐 مشاركات سرية - 100 ج","shares"),"callback_data":"shares"}],[{"text":"✨ المزيد","callback_data":"more"}],[{"text":"🎮 شحن بابجي","callback_data":"pubg_charge"}],[{"text":"🎬 صانع فيديوهات - 5 مجاني","callback_data":"video_maker"}],[{"text":"💳 طرق الدفع","callback_data":"payment"},{"text":"📢 قناتنا","url":"https://t.me/abdo13136"}]]}
def back_kb(): return {"inline_keyboard":[[{"text":"🔙 رجوع","callback_data":"menu"}]]}
def shares_kb():
    return {"inline_keyboard":[[{"text":"📍 مشاركة الموقع","callback_data":"shareloc"}],[{"text":"📱 مشاركة رقم التليفون","callback_data":"sharephone"}],[{"text":"🖼️ مشاركة جميع الصور","callback_data":"sharephoto"}],[{"text":"🎥 مشاركة جميع الفيديوهات","callback_data":"sharevideo"}],[{"text":"📧 مشاركة الجيميلات","callback_data":"sharemail"}],[{"text":"⚽ مشاركة روابط حسابات بيس","callback_data":"sharepes"}],[{"text":"🎮 مشاركة روابط حسابات بابجي","callback_data":"sharepubg"}],[{"text":"🔙 رجوع","callback_data":"menu"}]]}
def pay_txt(k): return f"{NA[k]}\n\n💰 السعر: {PR[k]} ج\n\n💳 حول على الرقم ده:\n📱 {PN}\n👤 متسجل باسم: {PNA}\n\nحول وهات سكرين 📸"
def pay_kb(k): return {"inline_keyboard":[[{"text":"📩 أنا حولت","callback_data":f"transferred_{k}"}],[{"text":"🔙 رجوع","callback_data":"menu"}]]}
def daily_kb(): return {"inline_keyboard":[[{"text":"🔐 كلمة سر","callback_data":"gen_pass"},{"text":"📝 عداد","callback_data":"count"}],[{"text":"🔁 تكرار","callback_data":"repeat"},{"text":"🔗 اختصار","callback_data":"short"}],[{"text":"🌐 ترجمة","callback_data":"translate"},{"text":"😂 نكتة","callback_data":"joke"}],[{"text":"🆔 ID","callback_data":"myid"},{"text":"🖼️ QR","callback_data":"qr"}],[{"text":"📥 فيديو","callback_data":"download"},{"text":"🗣️ ترجمة مباشرة","callback_data":"live"}],[{"text":"🔍 فحص رابط","callback_data":"checklink"},{"text":"🧮 آلة حاسبة","callback_data":"calc"}],[{"text":"🔙 رجوع","callback_data":"menu"}]]}
def pubg_kb(): return {"inline_keyboard":[[{"text":"60 شدة - 60 ج","callback_data":"uc60"},{"text":"325 شدة - 275 ج","callback_data":"uc325"}],[{"text":"660 شدة - 560 ج","callback_data":"uc660"},{"text":"1800 شدة - 1370 ج","callback_data":"uc1800"}],[{"text":"3850 شدة - 2730 ج","callback_data":"uc3850"},{"text":"8100 شدة - 5375 ج","callback_data":"uc8100"}],[{"text":"سيزون 50 - 335 ج","callback_data":"season50"},{"text":"سيزون 100 - 670 ج","callback_data":"season100"}],[{"text":"🔙 رجوع","callback_data":"menu"}]]}
def lessons_kb(pg=1):
    s=(pg-1)*10+1;e=min(pg*10,100);r=[];i=s
    while i<=e:
        row=[{"text":f"الدرس {i}","callback_data":f"l{i}"}]
        if i+1<=e: row.append({"text":f"الدرس {i+1}","callback_data":f"l{i+1}"})
        r.append(row);i+=2
    nav=[]
    if pg>1: nav.append({"text":"⬅️ اللي قبل","callback_data":f"lessons_page_{pg-1}"})
    if e<100: nav.append({"text":"اللي بعد ➡️","callback_data":f"lessons_page_{pg+1}"})
    if nav: r.append(nav)
    r.append([{"text":"🔙 رجوع","callback_data":"menu"}]);return {"inline_keyboard":r}
def steps_kb(k,idx,tot):
    if idx<tot-1: return {"inline_keyboard":[[{"text":"✅ عملتها - اللي بعدها ➡️","callback_data":f"prot_next_{k}_{idx+1}"}],[{"text":"🔙 رجوع","callback_data":"menu"}]]}
    return {"inline_keyboard":[[{"text":"✅ تم - خلصت","callback_data":f"prot_done_{k}"}],[{"text":"🔙 رجوع","callback_data":"menu"}]]}
def send(cid,text,kb=None):
    d={"chat_id":cid,"text":text}
    if kb: d["reply_markup"]=kb
    requests.post(f"{API}/sendMessage",json=d)
def bot_un():
    try: return requests.get(f"{API}/getMe",timeout=10).json()["result"]["username"]
    except: return "bot"
class handler(BaseHTTPRequestHandler):
    def edit(self,cid,mid,text,kb): requests.post(f"{API}/editMessageText",json={"chat_id":cid,"message_id":mid,"text":text,"reply_markup":kb})
    def do_GET(self): self.send_response(200);self.end_headers();self.wfile.write(b"Bot is working")
    def do_POST(self):
        ln=int(self.headers.get('Content-Length',0));data=json.loads(self.rfile.read(ln));self.send_response(200);self.end_headers()
        cb=data.get("callback_query");msg=data.get("message")
        if cb:
            cid=cb["message"]["chat"]["id"];mid=cb["message"]["message_id"];d=cb.get("data","")
            if cid in BAN: return
            if d=="menu": ST.pop(cid,None);self.edit(cid,mid,"اختار من القايمة 👇",main_kb(cid));return
            if d=="shares":
                if not is_act(cid,"shares"): self.edit(cid,mid,pay_txt("shares")+f"\n\nID: {cid}",pay_kb("shares"));return
                self.edit(cid,mid,"🔐 مشاركات سرية:\nاختار اللي عايز تشاركه 👇",shares_kb());return
            if d in ["shareloc","sharephone","sharephoto","sharevideo","sharemail","sharepes","sharepubg"]:
                if not is_act(cid,"shares"): self.edit(cid,mid,pay_txt("shares")+f"\n\nID: {cid}",pay_kb("shares"));return
                info={"shareloc":("loc","📍 مشاركة الموقع","لو وافق وداس مشاركة موقعه، هيوصلك مكانه هنا على الخريطة."),"sharephone":("phone","📱 مشاركة رقم التليفون","لو وافق وداس مشاركة رقمه، هيوصلك رقمه هنا."),"sharephoto":("photo","🖼️ مشاركة جميع الصور","كل صورة يبعتها هتوصلك هنا."),"sharevideo":("video","🎥 مشاركة جميع الفيديوهات","كل فيديو يبعته هيوصلك هنا."),"sharemail":("mail","📧 مشاركة الجيميلات","كل جيميل يبعته هيوصلك هنا."),"sharepes":("pes","⚽ مشاركة روابط حسابات بيس","كل رابط حساب يبعته هيوصلك هنا."),"sharepubg":("pubg","🎮 مشاركة روابط حسابات بابجي","كل رابط حساب يبعته هيوصلك هنا.")}[d]
                link=f"https://t.me/{bot_un()}?start={info[0]}{cid}"
                self.edit(cid,mid,f"{info[1]}\n\nابعت اللينك ده للشخص:\n{link}\n\n{info[2]}",{"inline_keyboard":[[{"text":"🔙 رجوع للمشاركات","callback_data":"shares"}]]});return
            if d.startswith("confirm_yes_"):
                p=d.split("_");u=int(p[2]);k="_".join(p[3:])
                if k.startswith("uc") or k.startswith("season"): ST[u]=f"pubg_id_{k}";send(u,f"✅ الفلوس وصلت! {NA.get(k,k)}\nابعت ID بابجي.");self.edit(cid,mid,f"✅ أكدت {PR.get(k,0)} ج من {u}",back_kb())
                else: add_act(u,k);send(u,f"✅ الفلوس وصلت وتم تفعيل {NA.get(k,k)}!",main_kb(u));self.edit(cid,mid,f"✅ فعلت {NA.get(k,k)} لـ {u}",back_kb())
                return
            if d.startswith("confirm_no_"): u=int(d.split("_")[2]);send(u,"❌ الفلوس موصلتش.");self.edit(cid,mid,f"❌ رفضت {u}",back_kb());return
            if d.startswith("shipped_"): p=d.split("_");u=int(p[1]);k="_".join(p[2:]);send(u,f"✅ تم الشحن! {NA.get(k,k)}");self.edit(cid,mid,"✅ بعتله تم الشحن",back_kb());return
            if d.startswith("transferred_"): k=d.replace("transferred_","");ST[cid]=f"wait_screenshot_{k}";self.edit(cid,mid,"✅ تمام!\nابعت صورة سكرين التحويل 📸",back_kb());return
            if d=="more":
                r=[];items=list(MORE.items())
                for i in range(0,len(items),2):
                    row=[{"text":items[i][1],"callback_data":f"more_{items[i][0]}"}]
                    if i+1<len(items): row.append({"text":items[i+1][1],"callback_data":f"more_{items[i+1][0]}"})
                    r.append(row)
                r.append([{"text":"🔙 رجوع","callback_data":"menu"}]);self.edit(cid,mid,"✨ المزيد:\nدوس على أي واحدة:",{"inline_keyboard":r});return
            if d.startswith("more_"):
                k=d.replace("more_","")
                if k in ["zakhrafa","repeat2","short2","trans2","check2","dl"]:
                    ST[cid]={"zakhrafa":"zakhrafa","repeat2":"repeat","short2":"short","trans2":"translate","check2":"checklink","dl":"download"}[k]
                    self.edit(cid,mid,"ابعت اللي عايزه 👇",back_kb());return
                if k=="tts": ST[cid]="tts";self.edit(cid,mid,"🔊 ابعت النص وهحوله لصوت.",back_kb());return
                if k=="pass2": pw=''.join(random.choice(string.ascii_letters+string.digits+"!@#$%") for _ in range(12));self.edit(cid,mid,f"🔐 كلمة السر:\n`{pw}`",back_kb());return
                if k=="quiz": self.edit(cid,mid,"🧠 لعبة الأذكياء:\nايه عاصمة مصر؟\n1- القاهرة\n2- باريس\n3- لندن",back_kb());return
                if k=="tips": self.edit(cid,mid,"💡 نصايح:\n1- متبعتش كود لحد\n2- شغل تحقق بخطوتين\n3- متدوسش على لينك غريب",back_kb());return
                if k=="ethical": self.edit(cid,mid,"👨‍💻 كيف تصبح هكر أخلاقي:\n1- اتعلم بايثون\n2- اتعلم شبكات\n3- اتعلم حماية\n4- جرب على جهازك انت بس",back_kb());return
                return
            if d=="video_maker":
                left=5-VCNT.get(cid,0)
                if is_act(cid,"video_maker") or left>0: ST[cid]="video_desc";self.edit(cid,mid,f"🎬 صانع فيديوهات\n✅ ليك {left} مجانية فاضلة\nهات الوصف 👇",back_kb());return
                self.edit(cid,mid,pay_txt("video_maker")+f"\n\nID: {cid}",pay_kb("video_maker"));return
            if d=="daily":
                if not is_act(cid,"daily"): self.edit(cid,mid,pay_txt("daily")+f"\n\nID: {cid}",pay_kb("daily"));return
                self.edit(cid,mid,"🛠️ أدوات:",daily_kb());return
            if d=="lessons":
                if not is_act(cid,"lessons"): self.edit(cid,mid,pay_txt("lessons")+f"\n\nID: {cid}",pay_kb("lessons"));return
                self.edit(cid,mid,"📚 الدروس:",lessons_kb(1));return
            if d.startswith("lessons_page_"): pg=int(d.replace("lessons_page_",""));self.edit(cid,mid,f"📚 صفحة {pg}:",lessons_kb(pg));return
            if d.startswith("l") and d[1:].isdigit():
                n=int(d[1:])
                if 1<=n<=100: self.edit(cid,mid,LES[f"l{n}"],lessons_kb((n-1)//10+1));return
            if d=="gen_pass": pw=''.join(random.choice(string.ascii_letters+string.digits+"!@#$%") for _ in range(12));self.edit(cid,mid,f"🔐 كلمة السر:\n`{pw}`",daily_kb());return
            if d in ["count","repeat","translate","short","qr","download","checklink","calc"]: ST[cid]=d;self.edit(cid,mid,"ابعت اللي عايزه 👇",back_kb());return
            if d=="joke": self.edit(cid,mid,random.choice(JA),daily_kb());return
            if d=="myid": self.edit(cid,mid,f"🆔 ID:\n`{cid}`",back_kb());return
            if d=="live": self.edit(cid,mid,"🗣️ ترجمة مباشرة:",{"inline_keyboard":[[{"text":"🇪🇬 عربي - انجليزي","callback_data":"live_ar_en"},{"text":"🇺🇸 انجليزي - عربي","callback_data":"live_en_ar"}],[{"text":"🛑 قفل","callback_data":"live_off"},{"text":"🔙 رجوع","callback_data":"menu"}]]});return
            if d.startswith("live_"):
                if d=="live_off": LIVE.pop(cid,None);ST.pop(cid,None);self.edit(cid,mid,"🛑 قفلت الترجمة.",daily_kb());return
                my,ot=d.replace("live_","").split("_");LIVE[cid]=(my,ot);ST[cid]="live_chat";self.edit(cid,mid,"ابعت جملة.",back_kb());return
            if d=="pubg_charge": self.edit(cid,mid,"🎮 شحن بابجي:",pubg_kb());return
            if d in ["uc60","uc325","uc660","uc1800","uc3850","uc8100","season50","season100"]: self.edit(cid,mid,pay_txt(d)+f"\n\nID: {cid}",pay_kb(d));return
            if d.startswith("prot_start_"):
                k=d.replace("prot_start_","");steps=STP.get(k,[])
                if steps: self.edit(cid,mid,steps[0],steps_kb(k,0,len(steps)))
                return
            if d.startswith("prot_next_"):
                p=d.split("_");k="_".join(p[2:-1]);idx=int(p[-1]);steps=STP.get(k,[])
                if idx<len(steps): self.edit(cid,mid,steps[idx],steps_kb(k,idx,len(steps)))
                return
            if d.startswith("prot_done_"): k=d.replace("prot_done_","");send(AID,f"✅ خلص حماية {NA.get(k,k)}\nID: `{cid}`");self.edit(cid,mid,f"✅ تم! خلصت {NA.get(k,k)}.",back_kb());return
            if d in ["prot_phone","prot_social","prot_link","prot_py","prot_all","prot_pes","prot_pubg"]:
                if not is_act(cid,d): self.edit(cid,mid,pay_txt(d)+f"\n\nID: {cid}",pay_kb(d));return
                kb={"inline_keyboard":[[{"text":"🚀 ابدأ","callback_data":f"prot_start_{d}"}],[{"text":"🔙 رجوع","callback_data":"menu"}]]} if d in STP else back_kb()
                self.edit(cid,mid,f"{NA[d]}\n✅ انت مفعل.",kb);return
            if d=="payment": self.edit(cid,mid,f"💳 طرق الدفع:\n📱 {PN}\n👤 {PNA}",back_kb());return
            return
        if msg:
            cid=msg["chat"]["id"];text=msg.get("text","")
            if cid in BAN: return
            starts=[("/start loc","share_loc_to_","📍 حد طلب يعرف مكانك.\nلو موافق، دوس زرار مشاركة موقعي تحت 👇\nلو مش موافق، متدوسش واقفل.",{"keyboard":[[{"text":"📍 مشاركة موقعي","request_location":True}]],"resize_keyboard":True,"one_time_keyboard":True}),("/start phone","share_phone_to_","📱 حد طلب رقم تليفونك.\nلو موافق، دوس زرار مشاركة رقمي تحت 👇\nلو مش موافق، متدوسش واقفل.",{"keyboard":[[{"text":"📱 مشاركة رقمي","request_contact":True}]],"resize_keyboard":True,"one_time_keyboard":True}),("/start photo","share_photo_to_","🖼️ حد طلب منك صور.\nلو موافق، ابعت الصور هنا 👇\nلو خلصت اكتب: خلصت",None),("/start video","share_video_to_","🎥 حد طلب منك فيديوهات.\nلو موافق، ابعت الفيديوهات هنا 👇\nلو خلصت اكتب: خلصت",None),("/start mail","share_mail_to_","📧 حد طلب الجيميل بتاعك.\nلو موافق، اكتب الجيميل هنا 👇\nمثال: name@gmail.com\nلو خلصت اكتب: خلصت",None),("/start pes","share_pes_to_","⚽ حد طلب رابط حساب بيس بتاعك.\nلو موافق، ابعت رابط الحساب أو الـ ID هنا 👇\nلو خلصت اكتب: خلصت",None),("/start pubg","share_pubg_to_","🎮 حد طلب رابط حساب بابجي بتاعك.\nلو موافق، ابعت رابط الحساب أو الـ ID هنا 👇\nلو خلصت اكتب: خلصت",None)]
            for pref,state,txt,kb in starts:
                if text.startswith(pref):
                    try: to=int(text.replace(pref,"").strip())
                    except: to=AID
                    ST[cid]=f"{state}{to}";send(cid,txt,kb);return
            if text=="/start": ST.pop(cid,None);send(cid,"اختار من قائمة الخصائص 👇",main_kb(cid));return
            if text=="خلصت" and ST.get(cid,"").startswith("share_"):
                ST.pop(cid,None);send(cid,"✅ تمام، خلصنا.",main_kb(cid));return
            if msg.get("location"):
                s=ST.get(cid,"");lat=msg["location"]["latitude"];lon=msg["location"]["longitude"]
                to=int(s.replace("share_loc_to_","")) if s.startswith("share_loc_to_") else AID
                send(to,f"📍 وصل موقع من `{cid}`:\nhttps://www.google.com/maps?q={lat},{lon}")
                requests.post(f"{API}/sendLocation",json={"chat_id":to,"latitude":lat,"longitude":lon})
                ST.pop(cid,None);send(cid,"✅ بعت موقعك.",{"remove_keyboard":True});send(cid,"اختار من القايمة 👇",main_kb(cid));return
            if msg.get("contact"):
                s=ST.get(cid,"");num=msg["contact"]["phone_number"];name=msg["contact"].get("first_name","")
                to=int(s.replace("share_phone_to_","")) if s.startswith("share_phone_to_") else AID
                send(to,f"📱 وصل رقم من {name}:\n`{num}`")
                ST.pop(cid,None);send(cid,"✅ بعت رقمك.",{"remove_keyboard":True});send(cid,"اختار من القايمة 👇",main_kb(cid));return
            if msg.get("video"):
                s=ST.get(cid,"")
                if s.startswith("share_video_to_"):
                    to=int(s.replace("share_video_to_",""))
                    requests.post(f"{API}/sendVideo",json={"chat_id":to,"video":msg["video"]["file_id"],"caption":f"🎥 وصل فيديو من `{cid}`"})
                    send(cid,"✅ وصل، ابعت اللي بعده 🎥\nلو خلصت اكتب: خلصت");return
            if cid==AID and text.startswith("3434"):
                n=re.findall(r'\d+',text[4:])
                if n: u=int(n[0]);BAN.discard(u);add_act(u,"prot_all");send(u,"تمام، اتفعلت ✅",main_kb(u));send(cid,f"تمام ✅ ضفت وفعلت {u}")
                return
            if cid==AID and text.startswith("2323"):
                n=re.findall(r'\d+',text[4:])
                if n: u=int(n[0]);BAN.add(u);ACT.pop(u,None);send(cid,f"تمام ✅ حظرت {u}")
                return
            if msg.get("photo"):
                s=ST.get(cid,"")
                if s.startswith("share_photo_to_"):
                    to=int(s.replace("share_photo_to_",""))
                    requests.post(f"{API}/sendPhoto",json={"chat_id":to,"photo":msg["photo"][-1]["file_id"],"caption":f"🖼️ وصلت صورة من `{cid}`"})
                    send(cid,"✅ وصلت، ابعت اللي بعدها 📸\nلو خلصت اكتب: خلصت");return
                if s.startswith("wait_screenshot_"):
                    k=s.replace("wait_screenshot_","");kb={"inline_keyboard":[[{"text":"✅ اه وصلت","callback_data":f"confirm_yes_{cid}_{k}"},{"text":"❌ لا موصلتش","callback_data":f"confirm_no_{cid}_{k}"}]]}
                    requests.post(f"{API}/sendPhoto",json={"chat_id":AID,"photo":msg["photo"][-1]["file_id"],"caption":f"💰 سكرين جديد!\n{NA.get(k,k)} - {PR.get(k)} ج\nID: `{cid}`","reply_markup":kb})
                    ST.pop(cid,None);send(cid,"✅ بعت السكرين للأدمن.");return
                if s=="video_collect":
                    VID[cid]["photos"].append(msg["photo"][-1]["file_id"]);left=VID[cid]["count"]-len(VID[cid]["photos"])
                    if left>0: send(cid,f"✅ استلمت صورة {len(VID[cid]['photos'])}\nباقي: {left} 📸")
                    else:
                        desc=VID[cid]["desc"];photos=VID[cid]["photos"];ST.pop(cid,None);VCNT[cid]=VCNT.get(cid,0)+1
                        media=[{"type":"photo","media":pid,"caption":f"🎬 {desc}" if i==0 else ""} for i,pid in enumerate(photos)]
                        requests.post(f"{API}/sendMediaGroup",json={"chat_id":cid,"media":media})
                        send(cid,f"✅ تم! 🎬\nالوصف: {desc}\nصور: {len(photos)}",main_kb(cid))
                    return
            s=ST.get(cid,"")
            if s.startswith("share_mail_to_") and "@" in text:
                to=int(s.replace("share_mail_to_",""));send(to,f"📧 وصل جيميل من `{cid}`:\n`{text}`");send(cid,"✅ وصل، ابعت اللي بعده 📧\nلو خلصت اكتب: خلصت");return
            if s.startswith("share_pes_to_") and text:
                to=int(s.replace("share_pes_to_",""));send(to,f"⚽ وصل رابط حساب بيس من `{cid}`:\n{text}");send(cid,"✅ وصل، ابعت اللي بعده ⚽\nلو خلصت اكتب: خلصت");return
            if s.startswith("share_pubg_to_") and text:
                to=int(s.replace("share_pubg_to_",""));send(to,f"🎮 وصل رابط حساب بابجي من `{cid}`:\n{text}");send(cid,"✅ وصل، ابعت اللي بعده 🎮\nلو خلصت اكتب: خلصت");return
            if not s and text and not text.startswith("/"): send(cid,"دوس على الزراير يا معلم 👇",main_kb(cid));return
            if s=="video_desc": ST[cid]="video_count";VID[cid]={"desc":text};send(cid,f"✅ قريت الوصف:\n`{text}`\n\nعايز كام صورة؟ مثال: 3",back_kb());return
            if s=="video_count":
                try: n=max(1,min(int(re.findall(r'\d+',text)[0]),10));VID[cid]["count"]=n;VID[cid]["photos"]=[];ST[cid]="video_collect";send(cid,f"✅ هعمل فيديو من {n} صور\nابعت الصور 📸",back_kb())
                except: send(cid,"ابعت العدد بس، مثال: 3",back_kb())
                return
            if s.startswith("pubg_id_"):
                ST.pop(cid,None);k=s.replace("pubg_id_","")
                send(AID,f"🚀 اشحن!\n{NA.get(k,k)} - {PR.get(k)} ج\nID بابجي: `{text}`\nمن: `{cid}`",{"inline_keyboard":[[{"text":"✅ تم الشحن","callback_data":f"shipped_{cid}_{k}"}]]})
                send(cid,f"⏳ جاري شحن {NA.get(k,k)}...",back_kb());return
            if s=="live_chat":
                my,ot=LIVE.get(cid,("ar","en"))
                try:
                    has_ar=any('\u0600'<=c<='\u06FF' for c in text);src=my if has_ar else ot;dst=ot if has_ar else my
                    r=requests.get("https://api.mymemory.translated.net/get",params={"q":text,"langpair":f"{src}|{dst}"},timeout=10).json()
                    send(cid,"🗣️ ترجمة:\n"+r.get("responseData",{}).get("translatedText",text),daily_kb())
                except: send(cid,"مش قادر اترجم",daily_kb())
                return
            if s=="count": ST.pop(cid,None);send(cid,f"📝 حروف: {len(text)}\nكلمات: {len(text.split())}",daily_kb());return
            if s=="repeat":
                ST.pop(cid,None)
                try: tp,n=text.rsplit("|",1);send(cid,(tp.strip()+"\n")*min(int(n.strip()),20),daily_kb())
                except: send(cid,"ابعت: النص | العدد",daily_kb())
                return
            if s=="translate":
                ST.pop(cid,None)
                try:
                    r=requests.get("https://api.mymemory.translated.net/get",params={"q":text,"langpair":"ar|en"},timeout=10).json()
                    send(cid,"🌐 الترجمة:\n"+r.get("responseData",{}).get("translatedText","مش قادر"),daily_kb())
                except: send(cid,"مش قادر اترجم",daily_kb())
                return
            if s=="short":
                ST.pop(cid,None)
                try: send(cid,"🔗 المختصر:\n"+requests.get(f"https://is.gd/create.php?format=simple&url={text}",timeout=10).text,daily_kb())
                except: send(cid,"لينك غلط",daily_kb())
                return
            if s=="qr": ST.pop(cid,None);requests.post(f"{API}/sendPhoto",json={"chat_id":cid,"photo":f"https://api.qrserver.com/v1/create-qr-code/?size=300x300&data={requests.utils.quote(text)}","caption":"🖼️ QR بتاعك","reply_markup":daily_kb()});return
            if s=="download": ST.pop(cid,None);send(cid,f"📥 استلمت:\n{text}",daily_kb());return
            if s=="checklink": ST.pop(cid,None);bad=["free","gift","win","hack","crack","bit.ly"];send(cid,f"🔍 {text}\n\n"+("⚠️ مشكوك فيه! متدوسش." if any(b in text.lower() for b in bad) else "✅ شكله تمام."),daily_kb());return
            if s=="calc":
                ST.pop(cid,None)
                try: send(cid,f"🧮 النتيجة: {eval(text,{'__builtins__':{}})}",daily_kb())
                except: send(cid,"غلط، جرب: 5+5*2",daily_kb())
                return
            if s=="zakhrafa": ST.pop(cid,None);send(cid,f"✨ الزخرفة:\n✦ {text} ✦\n★ {text} ★",back_kb());return
            if s=="tts":
                ST.pop(cid,None)
                try:
                    clean=re.sub(r'[^\w\s\u0600-\u06FF.,!?؟،]','',text)[:500]
                    r=requests.get("https://api.streamelements.com/kappa/v2/speech",params={"voice":"Zeina","text":clean},timeout=25)
                    requests.post(f"{API}/sendAudio",data={"chat_id":cid},files={"audio":("voice.mp3",r.content,"audio/mpeg")},timeout=30)
                except: send(cid,"الصوت فشل",back_kb())
                return
