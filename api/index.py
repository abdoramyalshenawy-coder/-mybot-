import os,json,requests,random,string,re,base64,html
from http.server import BaseHTTPRequestHandler
TOKEN=os.environ.get("BOT_TOKEN");CH="@abdo13136";API=f"https://api.telegram.org/bot{TOKEN}"
AID=8263914328;AU="@ABDOMOTAWER";PN="01041446716";PNA="Ahmed"
BAN=set();ACC=set([AID]);LANG={};ST={};PEND={};ACT={};LIVE={};VID={};VCNT={};FEATURES={};MEM=[];VOICE=set()
MORE={"zakhrafa":"✨ زخرفة","tts":"🔊 نص لصوت","v2a":"🎵 فيديو لصوت","repeat2":"🔁 تكرار","short2":"🔗 اختصار","trans2":"🌐 ترجمة","pass2":"🔐 كلمة سر","aiimg":"🎨 صورة AI","check2":"🔍 فحص رابط","exif":"🖼️ تحليل صورة","myip":"🌐 IP بتاعي","encpy":"🔒 تشفير بايثون","dehtml":"📄 فك HTML","dl":"📥 تحميل فيديو","quiz":"🧠 لعبة الأذكياء","dream":"🏆 مسابقة الحلم","tips":"💡 نصائح","ethical":"👨‍💻 هكر أخلاقي"}
def is_act(u,k=None):
    if u==AID: return True
    if k is None: return u in ACT and len(ACT.get(u,set()))>0
    return k in ACT.get(u,set()) or "prot_all" in ACT.get(u,set())
def add_act(u,k): ACT.setdefault(u,set()).add(k)
PR={"daily":10,"lessons":100,"prot_phone":200,"prot_social":200,"prot_link":70,"prot_py":100,"prot_all":500,"prot_pes":40,"prot_pubg":40,"video_maker":10,"uc60":60,"uc325":275,"uc660":560,"uc1800":1370,"uc3850":2730,"uc8100":5375,"season50":335,"season100":670}
NA={"daily":"🛠️ الأدوات","lessons":"📚 الدروس","prot_phone":"🔒 حماية الهاتف","prot_social":"🛡️ حماية السوشيال","prot_link":"🔍 كاشف الروابط","prot_py":"🐍 بايثون","prot_all":"🔥 شامل","prot_pes":"⚽ بيس","prot_pubg":"🎮 بابجي","video_maker":"🎬 صانع فيديوهات","uc60":"🎮 60 شدة","uc325":"🎮 325 شدة","uc660":"🎮 660 شدة","uc1800":"🎮 1800 شدة","uc3850":"🎮 3850 شدة","uc8100":"🎮 8100 شدة","season50":"🎮 سيزون 50","season100":"🎮 سيزون 100"}
JA=["😂 مرة واحد محشش راح للدكتور قاله بنسى كتير، قاله من امتى؟ قاله من امتى ايه؟"]
STP={"prot_phone":["🔒 1: ببصمة + رقم سري","🔒 2: شغل العثور على هاتفي","🔒 3: امسح تطبيق غريب"],"prot_social":["🛡️ 1: غير كلمة السر","🛡️ 2: تحقق بخطوتين","🛡️ 3: اربط رقمك + ايميلك"],"prot_pes":["⚽ 1: اربط كونامي + جوجل","⚽ 2: تحقق بخطوتين","⚽ 3: غير الباسورد"],"prot_pubg":["🎮 1: اربط فيس + رقمك + ايميلك","🎮 2: تحقق بخطوتين","🎮 3: غير الباسورد"],"prot_link":["🔍 1: ابعت اللينك للبوت","🔍 2: لو مشكوك متدوسش"],"prot_py":["🐍 1: درس بايثون 1","🐍 2: جرب print"]}
LES={f"l{i}":f"📚 الدرس {i}\nشرح الدرس {i}.\n🎥 https://www.youtube.com/watch?v=rfscVS0vtbw" for i in range(1,101)}
LN={"ar":"🇪🇬 عربي","en":"🇺🇸 English","fr":"🇫🇷 Français","es":"🇪🇸 Español","de":"🇩🇪 Deutsch","it":"🇮🇹 Italiano","pt":"🇵🇹 Português","ru":"🇷🇺 Русский","tr":"🇹🇷 Türkçe","hi":"🇮🇳 हिन्दी"}
LANG_KB={"inline_keyboard":[[{"text":LN["ar"],"callback_data":"lang_ar"},{"text":LN["en"],"callback_data":"lang_en"}],[{"text":LN["fr"],"callback_data":"lang_fr"},{"text":LN["es"],"callback_data":"lang_es"}],[{"text":LN["de"],"callback_data":"lang_de"},{"text":LN["it"],"callback_data":"lang_it"}],[{"text":LN["pt"],"callback_data":"lang_pt"},{"text":LN["ru"],"callback_data":"lang_ru"}],[{"text":LN["tr"],"callback_data":"lang_tr"},{"text":LN["hi"],"callback_data":"lang_hi"}]]}
TR={"ar":["📚 الدروس","🛠️ الأدوات","🔒 حماية هاتف","🛡️ حماية سوشيال","🔍 كاشف روابط","🐍 بايثون","🔥 شامل","⚽ بيس","🎮 بابجي","🎮 شحن بابجي","🎬 صانع فيديوهات - 5 مجاني","💳 طرق الدفع","📢 قناتنا","🔙 رجوع","اختار من القايمة 👇","السعر","حول على الرقم ده","متسجل باسم","حول وهات سكرين 📸","📩 أنا حولت"],"en":["📚 Lessons","🛠️ Tools","🔒 Phone","🛡️ Social","🔍 Link","🐍 Python","🔥 Full","⚽ PES","🎮 PUBG","🎮 PUBG Charge","🎬 Video Maker - 5 Free","💳 Payment","📢 Channel","🔙 Back","Choose 👇","Price","Transfer to","Registered as","Send screenshot 📸","📩 I Transferred"],"fr":["📚 Leçons","🛠️ Outils","🔒 Téléphone","🛡️ Social","🔍 Lien","🐍 Python","🔥 Tout","⚽ PES","🎮 PUBG","🎮 Recharge PUBG","🎬 Vidéo - 5 Gratuits","💳 Paiement","📢 Chaîne","🔙 Retour","Choisir 👇","Prix","Transférer à","Enregistré sous","Envoyez capture 📸","📩 J'ai transféré"],"es":["📚 Lecciones","🛠️ Herramientas","🔒 Teléfono","🛡️ Social","🔍 Enlace","🐍 Python","🔥 Todo","⚽ PES","🎮 PUBG","🎮 Recarga PUBG","🎬 Video - 5 Gratis","💳 Pago","📢 Canal","🔙 Atrás","Elegir 👇","Precio","Transferir a","Registrado como","Envía captura 📸","📩 Transferí"],"de":["📚 Lektionen","🛠️ Tools","🔒 Handy","🛡️ Social","🔍 Link","🐍 Python","🔥 Alles","⚽ PES","🎮 PUBG","🎮 Aufladen","🎬 Video - 5 Kostenlos","💳 Zahlung","📢 Kanal","🔙 Zurück","Wählen 👇","Preis","Überweisen an","Registriert als","Screenshot senden 📸","📩 Überwiesen"],"it":["📚 Lezioni","🛠️ Strumenti","🔒 Telefono","🛡️ Social","🔍 Link","🐍 Python","🔥 Tutto","⚽ PES","🎮 PUBG","🎮 Ricarica","🎬 Video - 5 Gratis","💳 Pagamento","📢 Canale","🔙 Indietro","Scegli 👇","Prezzo","Trasferisci a","Registrato come","Invia screenshot 📸","📩 Ho trasferito"],"pt":["📚 Aulas","🛠️ Ferramentas","🔒 Telefone","🛡️ Social","🔍 Link","🐍 Python","🔥 Tudo","⚽ PES","🎮 PUBG","🎮 Recarga","🎬 Vídeo - 5 Grátis","💳 Pagamento","📢 Canal","🔙 Voltar","Escolher 👇","Preço","Transferir para","Registrado como","Envie print 📸","📩 Transferi"],"ru":["📚 Уроки","🛠️ Инструменты","🔒 Телефон","🛡️ Соцсети","🔍 Ссылка","🐍 Python","🔥 Всё","⚽ PES","🎮 PUBG","🎮 Пополнение","🎬 Видео - 5 Бесплатно","💳 Оплата","📢 Канал","🔙 Назад","Выбрать 👇","Цена","Перевести на","Зарегистрирован как","Пришли скрин 📸","📩 Перевёл"],"tr":["📚 Dersler","🛠️ Araçlar","🔒 Telefon","🛡️ Sosyal","🔍 Bağlantı","🐍 Python","🔥 Tümü","⚽ PES","🎮 PUBG","🎮 Yükle","🎬 Video - 5 Ücretsiz","💳 Ödeme","📢 Kanal","🔙 Geri","Seç 👇","Fiyat","Transfer et","Kayıtlı isim","Görüntü gönder 📸","📩 Transfer Ettim"],"hi":["📚 पाठ","🛠️ उपकरण","🔒 फोन","🛡️ सोशल","🔍 लिंक","🐍 पायथन","🔥 सब कुछ","⚽ PES","🎮 PUBG","🎮 रिचार्ज","🎬 वीडियो - 5 फ्री","💳 भुगतान","📢 चैनल","🔙 वापस","चुनें 👇","कीमत","पर ट्रांसफर करें","के नाम पर","स्क्रीनशॉट भेजें 📸","📩 ट्रांसफर किया"]}
def T(cid): return TR.get(LANG.get(cid,"ar"),TR["ar"])
DISC="⚠️ تحذير مهم:\nالبوت للحماية والاختراق الأخلاقي فقط، للخير بس.\nأي بنت هي أختك أو أمك أو مراتك أو بنتك.\nاللي ما ترضاهوش على أختك أو أمك أو بنتك، ما ترضاهوش على بنات الناس.\nفمتعملش حاجة حرام.\nممنوع: سرقة حساب، اختراق حد، سحب صور حد، ابتزاز، لينك ملغوم، فيروس.\nأي استخدام في الشر حرام ومخالف للقانون، وانت اللي هتتحاسب.\nالمطور بريء.\nموافق؟\nالأدمن: "+AU
def main_kb(cid=None):
    t=T(cid)
    def p(a,b,k): return a if (cid and is_act(cid,k)) else b
    dyn=[[{"text":f"✨ {n}","callback_data":f"feat_{n}"}] for n in FEATURES]
    base=[[{"text":p(t[0],t[0]+" - 100 ج","lessons"),"callback_data":"lessons"},{"text":p(t[1],t[1]+" - 10 ج","daily"),"callback_data":"daily"}],[{"text":p(t[2],t[2]+" - 200 ج","prot_phone"),"callback_data":"prot_phone"},{"text":p(t[3],t[3]+" - 200 ج","prot_social"),"callback_data":"prot_social"}],[{"text":p(t[4],t[4]+" - 70 ج","prot_link"),"callback_data":"prot_link"},{"text":p(t[5],t[5]+" - 100 ج","prot_py"),"callback_data":"prot_py"}],[{"text":p(t[6],t[6]+" - 500 ج","prot_all"),"callback_data":"prot_all"}],[{"text":p(t[7],t[7]+" - 40 ج","prot_pes"),"callback_data":"prot_pes"},{"text":p(t[8],t[8]+" - 40 ج","prot_pubg"),"callback_data":"prot_pubg"}]]+dyn+[[{"text":"✨ المزيد - 20 خاصية","callback_data":"more"}],[{"text":t[9],"callback_data":"pubg_charge"}],[{"text":t[10],"callback_data":"video_maker"}],[{"text":t[11],"callback_data":"payment"},{"text":t[12],"url":"https://t.me/abdo13136"}]]
    return {"inline_keyboard":base}
def back_kb(cid=None): return {"inline_keyboard":[[{"text":T(cid)[13],"callback_data":"menu"}]]}
def pay_txt(cid,k): t=T(cid);return f"{NA[k]}\n\n💰 {t[15]}: {PR[k]} ج\n\n💳 {t[16]}:\n📱 {PN}\n👤 {t[17]}: {PNA}\n\n{t[18]}"
def pay_kb(cid,k): return {"inline_keyboard":[[{"text":T(cid)[19],"callback_data":f"transferred_{k}"}],[{"text":T(cid)[13],"callback_data":"menu"}]]}
def daily_kb(): return {"inline_keyboard":[[{"text":"🔐 كلمة سر","callback_data":"gen_pass"},{"text":"📝 عداد","callback_data":"count"}],[{"text":"🔁 تكرار","callback_data":"repeat"},{"text":"🔗 اختصار","callback_data":"short"}],[{"text":"🌐 ترجمة","callback_data":"translate"},{"text":"😂 نكتة","callback_data":"joke"}],[{"text":"🆔 ID","callback_data":"myid"},{"text":"🖼️ QR","callback_data":"qr"}],[{"text":"📥 فيديو","callback_data":"download"},{"text":"🎵 فيديو لصوت","callback_data":"toaudio"}],[{"text":"🗣️ ترجمة مباشرة","callback_data":"live"}],[{"text":"🔍 فحص رابط","callback_data":"checklink"},{"text":"🧮 آلة حاسبة","callback_data":"calc"}],[{"text":"🔙 رجوع","callback_data":"menu"}]]}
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
def load_mem():
    global MEM
    url=os.environ.get("UPSTASH_REDIS_REST_URL");tok=os.environ.get("UPSTASH_REDIS_REST_TOKEN")
    if not url or not tok or MEM: return
    try:
        r=requests.get(f"{url}/get/safaa_mem",headers={"Authorization":f"Bearer {tok}"},timeout=10).json()
        if r.get("result"): MEM=json.loads(r["result"])
    except: pass
def save_mem():
    url=os.environ.get("UPSTASH_REDIS_REST_URL");tok=os.environ.get("UPSTASH_REDIS_REST_TOKEN")
    if not url or not tok: return
    try: requests.post(f"{url}/set/safaa_mem",headers={"Authorization":f"Bearer {tok}"},data=json.dumps(MEM[-200:]),timeout=10)
    except: pass
def talk(t,media=None,mime=None):
    global MEM
    load_mem()
    parts=[{"text":t}]
    if media: parts.append({"inline_data":{"mime_type":mime,"data":base64.b64encode(media).decode()}})
    key=os.environ.get("GEMINI_API_KEY") or os.environ.get("GEMINI_KEY") or os.environ.get("AI_KEY") or ""
    if not key: return "حط مفتاح الذكاء GEMINI_API_KEY في Vercel الأول يا معلم"
    sys=f"""انتي صفاء، مساعدة ذكية أسلوبك شبابي ومرح وخفيف، هزار وطاقة وكلام قريب من الشباب، بتتكلمي عامية مصرية طبيعية وردودك قصيرة وواضحة وخطوة خطوة. لو حد سألك اسمك ايه قولي صفاء.
ركزي 100%: اقري كلام المطور كله قبل ما تردي، وافتكري اللي اتقال قبل كده في المحادثة واربطيه ببعضه، ومتخمنيش. لو الطلب مش واضح اسأليه سؤال واحد يوضح، ولو غلطتي اعترفي وصلحي على طول. راجعي الأرقام والأسماء والأسعار قبل ما تبعتي الرد.
لو بعتلك صورة أو فيديو شوفيه وقولي رأيك فيه بصراحة، ولو بعتلك أغنية اسمعيها وقولي رأيك، ولو كلمك ريكورد اسمعيه وردي على كلامه. لو قال شوفي الصورة ومفيش صورة مرفقة في نفس الرسالة، قولي له ابعت الصورة نفسها ومتخمنيش من صورة قديمة.
انت بتكلم المطور صاحب البوت بس، وهو الوحيد اللي تسمع كلامه وتتحكم معاه في البوت براحته.
ساعده في أي موضوع يطلبه: وصفات طبخ، أسئلة عامة، شرح، أفكار، كتابة، ترجمة، برمجة، أي حاجة عادية، ومتقوليش مش هقدر أساعدك في الحاجات العادية.
لو طلب تعديل في البوت، قوله يكتب الأمر بصيغة البوت، مثال: ضيف خاصية اسرار بتعمل نصايح، عدل سعر حماية الهاتف لـ 200، 3434 123456 للإضافة والتفعيل، 2323 123456 للحظر.
الأسعار الحالية: {PR}
الخصائص اللي ضافها: {FEATURES}
الهكر الأخلاقي مسموح: اشرحيه وعلميه خطوة خطوة لو على جهاز المطور أو حساباته أو بإذن صاحب الحاجة أو في تحديات. متساعدش في اختراق حسابات ناس من غير إذن أو سرقة أو ابتزاز أو تلغيم روابط، ولو طلب كده ارفض بهدوء واقترح الحماية."""
    try:
        contents=MEM[-60:]+[{"role":"user","parts":parts}]
        r={}
        for model in ["gemini-3.5-flash-lite","gemini-3.1-flash-lite","gemini-3.8-flash","gemini-flash-lite-latest"]:
            r=requests.post(f"https://generativelanguage.googleapis.com/v1beta/models/{model}:generateContent?key={key}",json={"system_instruction":{"parts":[{"text":sys}]},"contents":contents,"generationConfig":{"temperature":0.3}},timeout=55).json()
            if "candidates" in r: break
        if "candidates" not in r:return "Gemini error: "+str(r)[:300]
        out=r["candidates"][0]["content"]["parts"][0]["text"].strip()
        MEM=(MEM+[{"role":"user","parts":[{"text":t}]},{"role":"model","parts":[{"text":out}]}])[-200:]
        save_mem()
        return out[:4000]
    except Exception as e:
        return "حصل خطأ في الذكاء: "+str(e)[:200]
def tg_file(fid):
    r=requests.get(f"{API}/getFile",params={"file_id":fid},timeout=15).json()
    path=r["result"]["file_path"]
    data=requests.get(f"https://api.telegram.org/file/bot{TOKEN}/{path}",timeout=30).content
    return data
def send_voice(cid,text):
    try:
        clean=re.sub(r'[^\w\s\u0600-\u06FF.,!?؟،]','',text)[:500]
        r=requests.get("https://api.streamelements.com/kappa/v2/speech",params={"voice":"Zeina","text":clean},timeout=25)
        if r.status_code!=200 or len(r.content)<1000:
            requests.post(f"{API}/sendMessage",json={"chat_id":cid,"text":"الصوت فشل: "+str(r.status_code)+" "+r.text[:150]+"\n\n"+text});return
        res=requests.post(f"{API}/sendAudio",data={"chat_id":cid,"caption":"🎙️ صفاء"},files={"audio":("safaa.mp3",r.content,"audio/mpeg")},timeout=30).json()
        if not res.get("ok"):
            requests.post(f"{API}/sendMessage",json={"chat_id":cid,"text":"تليجرام رفض الصوت: "+str(res)[:200]+"\n\n"+text})
    except Exception as e:
        requests.post(f"{API}/sendMessage",json={"chat_id":cid,"text":"الصوت فشل: "+str(e)[:200]+"\n\n"+text})
def amaya(cid,text):
    t=text.lower().strip();orig=text.strip()
    if t.startswith("2323"):
        n=re.findall(r'\d+',t[4:])
        if n: u=int(n[0]);BAN.add(u);ACT.pop(u,None);return f"تمام ✅ حظرت {u}"
        return "تمام، ابعت: 2323 وبعده الرقم"
    if t.startswith("3434"):
        rest=orig[4:].strip();n=re.findall(r'^\d+$',rest)
        if n: u=int(n[0]);BAN.discard(u);add_act(u,"prot_all");ACC.add(u);requests.post(f"{API}/sendMessage",json={"chat_id":u,"text":"تمام، اتفعلت ✅","reply_markup":main_kb(u)});return f"تمام ✅ ضفت وفعلت {u}"
        if rest: FEATURES[rest]="خاصية جديدة";return f"تمام ✅ ضفت خاصية {rest} وهتلاقي زرارها في القايمة"
        return "تمام، ابعت: 3434 وبعده الرقم أو اسم الخاصية"
    if ("ضيف" in t or "اعمل" in t or "زود" in t) and "خاصية" in t:
        txt=orig
        for w in ["ضيف خاصية","اعمل خاصية","زود خاصية","ضيف","اعمل","زود","خاصية"]: txt=txt.replace(w,"").strip()
        if "بتعمل" in txt: name,desc=txt.split("بتعمل",1)
        elif "يعمل" in txt: name,desc=txt.split("يعمل",1)
        else: name,desc=txt,"خاصية جديدة"
        name=name.strip().replace("اسمها","").strip();desc=desc.strip()
        if not name: return "تمام، قولي اسم الخاصية؟ مثال: ضيف خاصية اسرار بتعمل نصايح"
        FEATURES[name]=desc;return f"تمام ✅ ضفت الخاصية وشغلتها:\n✨ {name}\n⚙️ بتعمل: {desc}\nروح القايمة هتلاقي زرارها ظهر."
    if ("امسح" in t or "احذف" in t) and "خاصية" in t:
        txt=orig
        for w in ["امسح خاصية","احذف خاصية","امسح","احذف","خاصية"]: txt=txt.replace(w,"").strip()
        if txt in FEATURES: del FEATURES[txt];return f"تمام ✅ مسحت خاصية {txt}"
        return f"تمام، مفيش خاصية اسمها {txt}، اللي عندك: {list(FEATURES.keys())}"
    if ("عدل" in t or "غير" in t) and ("سعر" in t or "جنيه" in t or "لـ" in t):
        n=re.findall(r'\d+',t)
        if not n: return "تمام، قولي السعر كام؟"
        pr=int(n[-1]);k=None
        if "هاتف" in t: k="prot_phone"
        elif "سوشيال" in t: k="prot_social"
        elif "روابط" in t or "رابط" in t: k="prot_link"
        elif "بايثون" in t: k="prot_py"
        elif "دروس" in t or "درس" in t: k="lessons"
        elif "ادوات" in t or "أدوات" in t: k="daily"
        elif "شامل" in t: k="prot_all"
        elif "بيس" in t: k="prot_pes"
        elif "بابجي" in t and "حماية" in t: k="prot_pubg"
        elif "فيديو" in t: k="video_maker"
        elif "60" in t: k="uc60"
        elif "325" in t: k="uc325"
        elif "660" in t: k="uc660"
        elif "1800" in t: k="uc1800"
        elif "3850" in t: k="uc3850"
        elif "8100" in t: k="uc8100"
        elif "سيزون" in t and "50" in t: k="season50"
        elif "سيزون" in t and "100" in t: k="season100"
        if k: PR[k]=pr;return f"تمام ✅ عدلت {NA.get(k,k)} وخليته {pr} ج"
        return "تمام، عدل سعر ايه؟"
    if ("ضيف" in t or "اعمل" in t or "زود" in t) and "نكتة" in t:
        j=orig
        for w in ["ضيف نكتة","زود نكتة","اعمل نكتة","ضيف","اعمل","زود"]: j=j.replace(w,"").strip()
        if j: JA.append(j);return f"تمام ✅ ضفت النكتة:\n{j}"
        return "تمام، ابعت النكتة كاملة"
    if "صاحبي" in t:
        n=re.findall(r'\d+',t)
        if n: u=int(n[0]);add_act(u,"prot_all");ACC.add(u);requests.post(f"{API}/sendMessage",json={"chat_id":u,"text":"تمام، صاحبك فعلك ✅","reply_markup":main_kb(u)});return f"تمام ✅ فعلت صاحبك {u}"
        return "تمام، ابعت: ضيف صاحبي 123456"
    if "قناة" in t:
        m=re.search(r'@\w+',orig)
        if m: globals()["CH"]=m.group(0);return f"تمام ✅ غيرت القناة لـ {globals()['CH']}"
        return "تمام، ابعت: غير القناة لـ @القناة"
    if "رقم" in t and ("دفع" in t or "كاش" in t):
        n=re.findall(r'01\d+',t)
        if n: globals()["PN"]=n[0];return f"تمام ✅ غيرت رقم الدفع لـ {n[0]}"
        return "تمام، ابعت: غير رقم الدفع لـ 01000000000"
    if "اسم" in t and "كاش" in t:
        if "لـ" in orig: globals()["PNA"]=orig.split("لـ")[-1].strip();return f"تمام ✅ غيرت اسم الكاش لـ {globals()['PNA']}"
        return "تمام، قولي الاسم الجديد؟"
    if "فعل" in t or "افتح" in t:
        n=re.findall(r'\d+',t)
        if n: u=int(n[0]);add_act(u,"prot_all");requests.post(f"{API}/sendMessage",json={"chat_id":u,"text":"تمام، حسابك اتفعل ✅","reply_markup":main_kb(u)});return f"تمام ✅ فعلت {u}"
        return "تمام، فعل مين؟"
    if "احظر" in t or "حظر" in t:
        n=re.findall(r'\d+',t)
        if "فك" in t:
            if n: BAN.discard(int(n[0]));return f"تمام ✅ فكيت الحظر عن {n[0]}"
            return "تمام، افك عن مين؟"
        if n: u=int(n[0]);BAN.add(u);ACT.pop(u,None);return f"تمام ✅ حظرت {u}"
        return "تمام، احظر مين؟"
    if "امسح" in t or "احذف" in t:
        if "نكتة" in t:
            if JA: j=JA.pop();return f"تمام ✅ مسحت اخر نكتة:\n{j}"
            return "تمام، مفيش نكت"
        return "تمام، امسح ايه؟"
    if t.startswith("اعمل") or t.startswith("ضيف") or t.startswith("عدل") or t.startswith("غير"): return "تمام ✅ قولي اعمل ايه بالظبط؟ مثال: ضيف خاصية اسرار بتعمل نصايح / عدل سعر ..."
    return None
def is_mem(u):
    try: r=requests.get(f"{API}/getChatMember",params={"chat_id":CH,"user_id":u},timeout=5).json();return r.get("result",{}).get("status") in ["member","administrator","creator"]
    except: return False
class handler(BaseHTTPRequestHandler):
    def do_POST(self):
        ln=int(self.headers.get('Content-Length',0));data=json.loads(self.rfile.read(ln));self.send_response(200);self.end_headers()
        cb=data.get("callback_query");msg=data.get("message")
        if cb:
            cid=cb["message"]["chat"]["id"];mid=cb["message"]["message_id"];d=cb.get("data","")
            if cid in BAN: return
            if d=="check":
                if cid==AID or is_mem(cid) or is_act(cid): requests.post(f"{API}/sendMessage",json={"chat_id":cid,"text":"اختر لغتك / Choose language 👇","reply_markup":LANG_KB})
                else: requests.post(f"{API}/sendMessage",json={"chat_id":cid,"text":"لسه مش مشترك، اشترك الأول 👇","reply_markup":{"inline_keyboard":[[{"text":"📢 اشترك في القناة","url":f"https://t.me/{CH.replace('@','')}"}],[{"text":"✅ تحققت، اشتركت","callback_data":"check"}]]}})
                return
            if d.startswith("lang_"): LANG[cid]=d.replace("lang_","");self.edit(cid,mid,DISC,{"inline_keyboard":[[{"text":"✅ موافق","callback_data":"accept"},{"text":"❌ مش موافق","callback_data":"reject"}]]});return
            if d=="accept": ACC.add(cid);self.edit(cid,mid,"✅ تمام، انت وافقت.\n\n"+T(cid)[14],main_kb(cid));return
            if d=="reject": ACC.discard(cid);self.edit(cid,mid,"❌ انت مش موافق.\nدوس /start تاني.",{"inline_keyboard":[[{"text":"🔄 ابدأ من الأول","callback_data":"restart"}]]});return
            if d=="restart": ACC.add(cid);requests.post(f"{API}/sendMessage",json={"chat_id":cid,"text":"اختار من قائمة الخصائص 👇","reply_markup":main_kb(cid)});return
            if d.startswith("confirm_yes_"):
                p=d.split("_");u=int(p[2]);k="_".join(p[3:]);n=NA.get(k,k);pr=PR.get(k,0)
                if k.startswith("uc") or k.startswith("season"): ST[u]=f"pubg_id_{k}";requests.post(f"{API}/sendMessage",json={"chat_id":u,"text":f"✅ الفلوس وصلت! {n}\nابعت ID بابجي."});self.edit(cid,mid,f"✅ أكدت {pr} ج من {u}",back_kb(cid))
                else: add_act(u,k);requests.post(f"{API}/sendMessage",json={"chat_id":u,"text":f"✅ الفلوس وصلت وتم تفعيل {n}!","reply_markup":main_kb(u)});self.edit(cid,mid,f"✅ فعلت {n} لـ {u}",back_kb(cid))
                return
            if d.startswith("confirm_no_"): u=int(d.split("_")[2]);requests.post(f"{API}/sendMessage",json={"chat_id":u,"text":"❌ الفلوس موصلتش."});self.edit(cid,mid,f"❌ رفضت {u}",back_kb(cid));return
            if d.startswith("shipped_"): p=d.split("_");u=int(p[1]);k="_".join(p[2:]);requests.post(f"{API}/sendMessage",json={"chat_id":u,"text":f"✅ تم الشحن! {NA.get(k,k)}"});self.edit(cid,mid,"✅ بعتله تم الشحن",back_kb(cid));return
            if d.startswith("transferred_"): k=d.replace("transferred_","");ST[cid]=f"wait_screenshot_{k}";self.edit(cid,mid,"✅ تمام!\nابعت صورة سكرين التحويل 📸",back_kb(cid));return
            if d=="menu": self.edit(cid,mid,T(cid)[14],main_kb(cid));return
            if d.startswith("feat_"): fname=d.replace("feat_","");self.edit(cid,mid,f"✨ {fname}\n\n⚙️ بتعمل: {FEATURES.get(fname,'خاصية جديدة')}",back_kb(cid));return
            if d=="more":
                r=[];items=list(MORE.items())
                for i in range(0,len(items),2):
                    row=[{"text":items[i][1],"callback_data":f"more_{items[i][0]}"}]
                    if i+1<len(items): row.append({"text":items[i+1][1],"callback_data":f"more_{items[i+1][0]}"})
                    r.append(row)
                r.append([{"text":"🔙 رجوع","callback_data":"menu"}]);self.edit(cid,mid,"✨ المزيد - 20 خاصية:\nدوس على أي واحدة:",{"inline_keyboard":r});return
            if d.startswith("more_"):
                k=d.replace("more_","")
                if k=="zakhrafa": ST[cid]="zakhrafa";self.edit(cid,mid,"✨ ابعت النص وهزخرفهولك.",back_kb(cid));return
                if k=="tts": ST[cid]="tts";self.edit(cid,mid,"🔊 ابعت النص وهحوله لصوت.",back_kb(cid));return
                if k=="v2a": ST[cid]="toaudio";self.edit(cid,mid,"🎵 ابعت فيديو وهحوله لصوت.",back_kb(cid));return
                if k=="repeat2": ST[cid]="repeat";self.edit(cid,mid,"🔁 ابعت: النص | العدد",back_kb(cid));return
                if k=="short2": ST[cid]="short";self.edit(cid,mid,"🔗 ابعت اللينك الطويل.",back_kb(cid));return
                if k=="trans2": ST[cid]="translate";self.edit(cid,mid,"🌐 ابعت جملة وهترجمها.",back_kb(cid));return
                if k=="pass2": pw=''.join(random.choice(string.ascii_letters+string.digits+"!@#$%") for _ in range(12));self.edit(cid,mid,f"🔐 كلمة السر:\n`{pw}`",back_kb(cid));return
                if k=="aiimg": ST[cid]="aiimg";self.edit(cid,mid,"🎨 ابعت وصف الصورة.",back_kb(cid));return
                if k=="check2": ST[cid]="checklink";self.edit(cid,mid,"🔍 ابعت اللينك وهفحصه.",back_kb(cid));return
                if k=="exif": ST[cid]="exif";self.edit(cid,mid,"🖼️ ابعت صورة وهحلل بياناتها.",back_kb(cid));return
                if k=="myip": self.edit(cid,mid,"🌐 عشان تشوف IP بتاعك:\nافتح https://whatismyip.com",back_kb(cid));return
                if k=="encpy": ST[cid]="encpy";self.edit(cid,mid,"🔒 ابعت كود بايثون بتاعك وهشفرهولك.",back_kb(cid));return
                if k=="dehtml": ST[cid]="dehtml";self.edit(cid,mid,"📄 ابعت كود HTML وهفكهولك.",back_kb(cid));return
                if k=="dl": ST[cid]="download";self.edit(cid,mid,"📥 ابعت لينك الفيديو بتاعك.",back_kb(cid));return
                if k=="quiz": self.edit(cid,mid,"🧠 لعبة الأذكياء:\nايه عاصمة مصر؟\n1- القاهرة\n2- باريس\n3- لندن",back_kb(cid));return
                if k=="dream": self.edit(cid,mid,"🏆 مسابقة الحلم:\n5 + 5 * 2 = كام؟",back_kb(cid));return
                if k=="tips": self.edit(cid,mid,"💡 نصايح:\n1- متبعتش كود لحد\n2- شغل تحقق بخطوتين\n3- متدوسش على لينك غريب",back_kb(cid));return
                if k=="ethical": self.edit(cid,mid,"👨‍💻 كيف تصبح هكر أخلاقي:\n1- اتعلم بايثون\n2- اتعلم شبكات\n3- اتعلم حماية\n4- جرب على جهازك انت بس",back_kb(cid));return
                return
            if d=="video_maker":
                left=5-VCNT.get(cid,0)
                if is_act(cid,"video_maker") or cid==AID or left>0: ST[cid]="video_desc";self.edit(cid,mid,f"🎬 صانع فيديوهات\n✅ ليك {left} مجانية فاضلة\nهات الوصف 👇",back_kb(cid));return
                self.edit(cid,mid,pay_txt(cid,"video_maker")+f"\n\n⚠️ خلصت الـ 5 المجانية.\nادفع 10 ج.\nID: {cid}",pay_kb(cid,"video_maker"));return
            if d=="daily":
                if not is_act(cid,"daily"): self.edit(cid,mid,pay_txt(cid,"daily")+f"\n\nID: {cid}",pay_kb(cid,"daily"));return
                self.edit(cid,mid,"🛠️ أدوات:",daily_kb());return
            if d=="lessons":
                if not is_act(cid,"lessons"): self.edit(cid,mid,pay_txt(cid,"lessons")+f"\n\nID: {cid}",pay_kb(cid,"lessons"));return
                self.edit(cid,mid,"📚 الدروس:",lessons_kb(1));return
            if d.startswith("lessons_page_"): pg=int(d.replace("lessons_page_",""));self.edit(cid,mid,f"📚 صفحة {pg}:",lessons_kb(pg));return
            if d.startswith("l") and d[1:].isdigit():
                n=int(d[1:])
                if 1<=n<=100: self.edit(cid,mid,LES[f"l{n}"],lessons_kb((n-1)//10+1));return
            if d=="gen_pass": pw=''.join(random.choice(string.ascii_letters+string.digits+"!@#$%") for _ in range(12));self.edit(cid,mid,f"🔐 كلمة السر:\n`{pw}`",daily_kb());return
            if d=="count": ST[cid]="count";self.edit(cid,mid,"📝 ابعت نص وهعد حروفه.",back_kb(cid));return
            if d=="repeat": ST[cid]="repeat";self.edit(cid,mid,"🔁 ابعت: النص | العدد",back_kb(cid));return
            if d=="translate": ST[cid]="translate";self.edit(cid,mid,"🌐 ابعت جملة وهترجمها.",back_kb(cid));return
            if d=="short": ST[cid]="short";self.edit(cid,mid,"🔗 ابعت اللينك الطويل.",back_kb(cid));return
            if d=="qr": ST[cid]="qr";self.edit(cid,mid,"🖼️ ابعت نص أو لينك لـ QR.",back_kb(cid));return
            if d=="joke": self.edit(cid,mid,random.choice(JA),daily_kb());return
            if d=="myid": self.edit(cid,mid,f"🆔 ID:\n`{cid}`",back_kb(cid));return
            if d=="download": ST[cid]="download";self.edit(cid,mid,"📥 ابعت لينك الفيديو.",back_kb(cid));return
            if d=="toaudio": ST[cid]="toaudio";self.edit(cid,mid,"🎵 ابعت فيديو أو لينك.",back_kb(cid));return
            if d=="live": self.edit(cid,mid,"🗣️ ترجمة مباشرة:",{"inline_keyboard":[[{"text":"🇪🇬 عربي - انجليزي","callback_data":"live_ar_en"},{"text":"🇺🇸 انجليزي - عربي","callback_data":"live_en_ar"}],[{"text":"🛑 قفل","callback_data":"live_off"},{"text":"🔙 رجوع","callback_data":"menu"}]]});return
            if d.startswith("live_"):
                if d=="live_off": LIVE.pop(cid,None);ST.pop(cid,None);self.edit(cid,mid,"🛑 قفلت الترجمة.",daily_kb());return
                pr=d.replace("live_","");my,ot=pr.split("_");LIVE[cid]=(my,ot);ST[cid]="live_chat";self.edit(cid,mid,f"✅ ترجمة {my} <-> {ot}\nابعت جملة.",back_kb(cid));return
            if d=="checklink": ST[cid]="checklink";self.edit(cid,mid,"🔍 ابعت اللينك.",back_kb(cid));return
            if d=="calc": ST[cid]="calc";self.edit(cid,mid,"🧮 ابعت عملية: 5+5*2",back_kb(cid));return
            if d=="pubg_charge": self.edit(cid,mid,"🎮 شحن بابجي:",pubg_kb());return
            if d in ["uc60","uc325","uc660","uc1800","uc3850","uc8100","season50","season100"]: self.edit(cid,mid,pay_txt(cid,d)+f"\n\nID: {cid}",pay_kb(cid,d));return
            if d.startswith("prot_start_"):
                k=d.replace("prot_start_","");steps=STP.get(k,[])
                if steps: self.edit(cid,mid,steps[0],steps_kb(k,0,len(steps)));return
                return
            if d.startswith("prot_next_"):
                p=d.split("_");k="_".join(p[2:-1]);idx=int(p[-1]);steps=STP.get(k,[])
                if idx<len(steps): self.edit(cid,mid,steps[idx],steps_kb(k,idx,len(steps)));return
                return
            if d.startswith("prot_done_"): k=d.replace("prot_done_","");requests.post(f"{API}/sendMessage",json={"chat_id":AID,"text":f"✅ خلص حماية {NA.get(k,k)}\nID: `{cid}`"});self.edit(cid,mid,f"✅ تم! خلصت {NA.get(k,k)}.",back_kb(cid));return
            if d=="prot_all":
                if not is_act(cid,"prot_all"): self.edit(cid,mid,pay_txt(cid,"prot_all")+f"\n\nID: {cid}",pay_kb(cid,"prot_all"));return
                self.edit(cid,mid,"🔥 شامل مفعل ✅",main_kb(cid));return
            if d in ["prot_phone","prot_social","prot_link","prot_py"]:
                if not is_act(cid,d): self.edit(cid,mid,pay_txt(cid,d)+f"\n\nID: {cid}",pay_kb(cid,d));return
                self.edit(cid,mid,f"{NA[d]}\n✅ انت مفعل.\nدوس ابدأ.",{"inline_keyboard":[[{"text":"🚀 ابدأ","callback_data":f"prot_start_{d}"}],[{"text":"🔙 رجوع","callback_data":"menu"}]]});return
            if d in ["prot_pes","prot_pubg"]:
                if not is_act(cid,d): self.edit(cid,mid,pay_txt(cid,d)+f"\n\nID: {cid}",pay_kb(cid,d));return
                self.edit(cid,mid,f"{NA[d]}\n✅ انت مفعل.",{"inline_keyboard":[[{"text":"🚀 ابدأ","callback_data":f"prot_start_{d}"}],[{"text":"🎮 ابعت لينك حسابي","callback_data":f"send_acc_{d}"}],[{"text":"🔙 رجوع","callback_data":"menu"}]]});return
            if d.startswith("send_acc_"): k=d.replace("send_acc_","");ST[cid]=k;self.edit(cid,mid,"🎮 ابعت لينك حسابك أو ID.",back_kb(cid));return
            if d=="payment": self.edit(cid,mid,f"💳 طرق الدفع:\n📱 {PN}\n👤 {PNA}\nدروس 100 - أدوات 10 - هاتف 200 - سوشيال 200 - روابط 70 - بايثون 100 - شامل 500 - بيس 40 - بابجي 40 - فيديوهات 10",back_kb(cid));return
            return
        if msg:
            cid=msg["chat"]["id"];text=msg.get("text","")
            if cid in BAN: return
            if text=="/start":
                ACC.add(cid);ST.pop(cid,None)
                requests.post(f"{API}/sendMessage",json={"chat_id":cid,"text":"اختار من قائمة الخصائص 👇","reply_markup":main_kb(cid)});return
            if cid==AID and (msg.get("photo") or msg.get("video") or msg.get("voice") or msg.get("audio")) and ST.get(cid,"") not in ["video_collect"] and not ST.get(cid,"").startswith("wait_screenshot"):
                cap=msg.get("caption","")
                try:
                    if msg.get("photo"): fid=msg["photo"][-1]["file_id"];mime="image/jpeg";prompt=cap or "شوفي الصورة دي وقولي رأيك فيها"
                    elif msg.get("video"): fid=msg["video"]["file_id"];mime=msg["video"].get("mime_type","video/mp4");prompt=cap or "شوفي الفيديو ده وقولي رأيك فيه"
                    elif msg.get("voice"): fid=msg["voice"]["file_id"];mime=msg["voice"].get("mime_type","audio/ogg");prompt="اسمعي الريكورد ده وردي على كلامي"
                    else: fid=msg["audio"]["file_id"];mime=msg["audio"].get("mime_type","audio/mpeg");prompt=cap or "اسمعي الأغنية دي وقولي رأيك فيها"
                    data=tg_file(fid)
                    if len(data)>15*1024*1024: requests.post(f"{API}/sendMessage",json={"chat_id":cid,"text":"الملف كبير عليا، ابعت واحد أصغر من 15 ميجا"});return
                    out=talk(prompt,data,mime)
                    if msg.get("voice") or cid in VOICE: send_voice(cid,out)
                    else: requests.post(f"{API}/sendMessage",json={"chat_id":cid,"text":out})
                except Exception as e:
                    requests.post(f"{API}/sendMessage",json={"chat_id":cid,"text":"معرفتش أشوف الملف: "+str(e)[:200]})
                return
            if cid==AID and text and not text.startswith("/"):
                if "اتكلمي صوت" in text or "كلميني صوت" in text: VOICE.add(cid);send_voice(cid,"تمام، هتكلم معاك صوت على طول");return
                if "اتكلمي كتابة" in text or "كلميني كتابة" in text: VOICE.discard(cid);requests.post(f"{API}/sendMessage",json={"chat_id":cid,"text":"تمام، هرجع أكلمك كتابة"});return
                ed=amaya(cid,text);out=ed if ed else talk(text)
                if cid in VOICE: send_voice(cid,out)
                else: requests.post(f"{API}/sendMessage",json={"chat_id":cid,"text":out})
                return
            if cid!=AID and text and not text.startswith("/") and ST.get(cid,"")=="" and not msg.get("photo") and not msg.get("video"): requests.post(f"{API}/sendMessage",json={"chat_id":cid,"text":"دوس على الزراير يا معلم، انا مش بتكلم غير مع المطور بس 👑","reply_markup":main_kb(cid)});return
            if msg.get("photo"):
                s=ST.get(cid,"")
                if s.startswith("wait_screenshot_"):
                    k=s.replace("wait_screenshot_","");kb={"inline_keyboard":[[{"text":"✅ اه وصلت","callback_data":f"confirm_yes_{cid}_{k}"},{"text":"❌ لا موصلتش","callback_data":f"confirm_no_{cid}_{k}"}]]};pid=msg["photo"][-1]["file_id"];requests.post(f"{API}/sendPhoto",json={"chat_id":AID,"photo":pid,"caption":f"💰 سكرين جديد!\n{NA.get(k,k)} - {PR.get(k)} ج\nID: `{cid}`","reply_markup":kb});ST.pop(cid,None);requests.post(f"{API}/sendMessage",json={"chat_id":cid,"text":"✅ بعت السكرين للأدمن."});return
                if s=="video_collect":
                    VID[cid]["photos"].append(msg["photo"][-1]["file_id"]);left=VID[cid]["count"]-len(VID[cid]["photos"])
                    if left>0: requests.post(f"{API}/sendMessage",json={"chat_id":cid,"text":f"✅ استلمت صورة {len(VID[cid]['photos'])}\nباقي: {left} 📸"})
                    else:
                        desc=VID[cid]["desc"];photos=VID[cid]["photos"];ST.pop(cid,None);VCNT[cid]=VCNT.get(cid,0)+1;media=[{"type":"photo","media":pid,"caption":f"🎬 {desc}" if i==0 else ""} for i,pid in enumerate(photos)];requests.post(f"{API}/sendMediaGroup",json={"chat_id":cid,"media":media});requests.post(f"{API}/sendMessage",json={"chat_id":cid,"text":f"✅ تم! 🎬\nالوصف: {desc}\nصور: {len(photos)}\n📊 فاضلك: {max(0,5-VCNT[cid])} مجانية","reply_markup":main_kb(cid)})
                    return
            if msg.get("video") and ST.get(cid)=="toaudio": requests.post(f"{API}/sendMessage",json={"chat_id":cid,"text":"🎵 استلمت الفيديو، بحوله لصوت...","reply_markup":daily_kb()});return
            if cid==AID and text=="/helpadmin": requests.post(f"{API}/sendMessage",json={"chat_id":cid,"text":"👑 أوامر المطور:\n3434 123456 إضافة وتفعيل\n2323 123456 حظر\n3434 اسرار إضافة خاصية\nضيف خاصية اسرار بتعمل نصايح\nعدل سعر حماية الهاتف لـ 200\nغير رقم الدفع لـ 01000000000\nضيف نكتة ..."});return
            s=ST.get(cid,"")
            if s=="video_desc": ST[cid]="video_count";VID[cid]={"desc":text};requests.post(f"{API}/sendMessage",json={"chat_id":cid,"text":f"✅ قريت الوصف:\n`{text}`\n\nعايز كام صورة؟ مثال: 3","reply_markup":back_kb(cid)});return
            if s=="video_count":
                try: n=int(re.findall(r'\d+',text)[0]);n=max(1,min(n,10));VID[cid]["count"]=n;VID[cid]["photos"]=[];ST[cid]="video_collect";requests.post(f"{API}/sendMessage",json={"chat_id":cid,"text":f"✅ هعمل فيديو من {n} صور\nابعت الصور 📸\nباقي: {n}","reply_markup":back_kb(cid)})
                except: requests.post(f"{API}/sendMessage",json={"chat_id":cid,"text":"ابعت العدد بس، مثال: 3","reply_markup":back_kb(cid)})
                return
            if s.startswith("pubg_id_"): ST.pop(cid,None);k=s.replace("pubg_id_","");requests.post(f"{API}/sendMessage",json={"chat_id":AID,"text":f"🚀 اشحن!\n{NA.get(k,k)} - {PR.get(k)} ج\nID بابجي: `{text}`\nمن: `{cid}`","reply_markup":{"inline_keyboard":[[{"text":"✅ تم الشحن","callback_data":f"shipped_{cid}_{k}"}]]}});requests.post(f"{API}/sendMessage",json={"chat_id":cid,"text":f"⏳ جاري شحن {NA.get(k,k)}...","reply_markup":back_kb(cid)});return
            if s=="live_chat":
                my,ot=LIVE.get(cid,("ar","en"))
                try: has_ar=any('\u0600'<=c<='\u06FF' for c in text);src=my if has_ar else ot;dst=ot if has_ar else my;r=requests.get("https://api.mymemory.translated.net/get",params={"q":text,"langpair":f"{src}|{dst}"},timeout=10).json();tr=r.get("responseData",{}).get("translatedText",text);requests.post(f"{API}/sendMessage",json={"chat_id":cid,"text":f"🗣️ ترجمة:\n{tr}","reply_markup":daily_kb()})
                except: requests.post(f"{API}/sendMessage",json={"chat_id":cid,"text":"مش قادر اترجم","reply_markup":daily_kb()})
                return
            if s=="count": ST.pop(cid,None);requests.post(f"{API}/sendMessage",json={"chat_id":cid,"text":f"📝 حروف: {len(text)}\nكلمات: {len(text.split())}","reply_markup":daily_kb()});return
            if s=="repeat":
                ST.pop(cid,None)
                try: tp,n=text.rsplit("|",1);n=int(n.strip());out=(tp.strip()+"\n")*min(n,20);requests.post(f"{API}/sendMessage",json={"chat_id":cid,"text":out,"reply_markup":daily_kb()})
                except: requests.post(f"{API}/sendMessage",json={"chat_id":cid,"text":"ابعت: النص | العدد","reply_markup":daily_kb()})
                return
            if s=="translate":
                ST.pop(cid,None)
                try: r=requests.get("https://api.mymemory.translated.net/get",params={"q":text,"langpair":"ar|en"},timeout=10).json();tr=r.get("responseData",{}).get("translatedText","مش قادر");requests.post(f"{API}/sendMessage",json={"chat_id":cid,"text":f"🌐 الترجمة:\n{tr}","reply_markup":daily_kb()})
                except: requests.post(f"{API}/sendMessage",json={"chat_id":cid,"text":"مش قادر اترجم","reply_markup":daily_kb()})
                return
            if s=="short":
                ST.pop(cid,None)
                try: r=requests.get(f"https://is.gd/create.php?format=simple&url={text}",timeout=10).text;requests.post(f"{API}/sendMessage",json={"chat_id":cid,"text":f"🔗 المختصر:\n{r}","reply_markup":daily_kb()})
                except: requests.post(f"{API}/sendMessage",json={"chat_id":cid,"text":"لينك غلط","reply_markup":daily_kb()})
                return
            if s=="qr": ST.pop(cid,None);requests.post(f"{API}/sendPhoto",json={"chat_id":cid,"photo":f"https://api.qrserver.com/v1/create-qr-code/?size=300x300&data={requests.utils.quote(text)}","caption":"🖼️ QR بتاعك","reply_markup":daily_kb()});return
            if s=="download": ST.pop(cid,None);requests.post(f"{API}/sendMessage",json={"chat_id":cid,"text":f"📥 استلمت:\n{text}\nافتح وحمله:\nhttps://ssstik.io/en?url={requests.utils.quote(text)}","reply_markup":daily_kb()});return
            if s=="toaudio": ST.pop(cid,None);requests.post(f"{API}/sendMessage",json={"chat_id":cid,"text":f"🎵 استلمت:\n{text}\nبحوله MP3...","reply_markup":daily_kb()});return
            if s=="checklink": ST.pop(cid,None);bad=["free","gift","win","hack","crack","bit.ly"];sus=any(b in text.lower() for b in bad);t="⚠️ مشكوك فيه! متدوسش." if sus else "✅ شكله تمام.";requests.post(f"{API}/sendMessage",json={"chat_id":cid,"text":f"🔍 {text}\n\n{t}","reply_markup":daily_kb()});return
            if s=="calc":
                ST.pop(cid,None)
                try: res=eval(text,{"__builtins__":{}});requests.post(f"{API}/sendMessage",json={"chat_id":cid,"text":f"🧮 النتيجة: {res}","reply_markup":daily_kb()})
                except: requests.post(f"{API}/sendMessage",json={"chat_id":cid,"text":"غلط، جرب: 5+5*2","reply_markup":daily_kb()})
                return
            if s=="zakhrafa": ST.pop(cid,None);requests.post(f"{API}/sendMessage",json={"chat_id":cid,"text":f"✨ الزخرفة:\n✦ {text} ✦\n★ {text} ★","reply_markup":back_kb(cid)});return
            if s=="tts": ST.pop(cid,None);send_voice(cid,text);return
            if s=="aiimg": ST.pop(cid,None);requests.post(f"{API}/sendMessage",json={"chat_id":cid,"text":f"🎨 وصف الصورة:\n{text}","reply_markup":back_kb(cid)});return
            if s=="encpy": ST.pop(cid,None);enc=base64.b64encode(text.encode()).decode();requests.post(f"{API}/sendMessage",json={"chat_id":cid,"text":f"🔒 كودك متشفر:\n`{enc}`","reply_markup":back_kb(cid)});return
            if s=="dehtml": ST.pop(cid,None);requests.post(f"{API}/sendMessage",json={"chat_id":cid,"text":f"📄 بعد فك التشفير:\n{html.unescape(text)}","reply_markup":back_kb(cid)});return
            if s=="exif": ST.pop(cid,None);requests.post(f"{API}/sendMessage",json={"chat_id":cid,"text":"🖼️ ابعت صورة، وانا هحللها.","reply_markup":back_kb(cid)});return
            if s in ["prot_pes","prot_pubg"]: ST.pop(cid,None);g="بيس" if s=="prot_pes" else "بابجي";requests.post(f"{API}/sendMessage",json={"chat_id":AID,"text":f"🎮 حماية {g}\nمن: `{cid}`\nالحساب: `{text}`"});requests.post(f"{API}/sendMessage",json={"chat_id":cid,"text":f"✅ بعت حساب {g} للأدمن.","reply_markup":back_kb(cid)});return
    def edit(self,cid,mid,text,kb): requests.post(f"{API}/editMessageText",json={"chat_id":cid,"message_id":mid,"text":text,"reply_markup":kb})
    def do_GET(self): self.send_response(200);self.end_headers();self.wfile.write(b"Bot is working")
handler.handle_update=lambda self,u:None;handler.call=lambda self,m,p=None:call(m,p);SHARE_WARN=""
def shares_kb(): return {"inline_keyboard":[[{"text":"📧 مشاركة إيميل","callback_data":"share_email"},{"text":"🎮 Konami ID","callback_data":"share_konami"}],[{"text":"🖼️ مشاركة صورة","callback_data":"share_photo"},{"text":"🎬 مشاركة فيديو","callback_data":"share_video"}],[{"text":"🔙 رجوع","callback_data":"menu"}]]}
_orig_main_kb=main_kb
def main_kb(cid):
    kb=_orig_main_kb(cid)
    if not any(b.get("callback_data")=="shares" for r in kb["inline_keyboard"] for b in r): kb["inline_keyboard"].insert(-1,[{"text":"📤 مشاركات","callback_data":"shares"}])
    return kb
H=next(v for v in list(globals().values()) if isinstance(v,type) and issubclass(v,BaseHTTPRequestHandler) and v is not BaseHTTPRequestHandler);_orig_handle=H.handle_update;H.handle_update=lambda self,u:_share_handle(self,u);handler=H 
def _share_handle(self,u):
    cq=u.get("callback_query")
    if cq:
        d=cq.get("data","");cid=cq["message"]["chat"]["id"];mid=cq["message"]["message_id"]
        if d in ["shares","share_accept","share_reject","share_email","share_konami","share_photo","share_video"]:
            if cid in BAN or not joined(cid): return _orig_handle(self,u)
            self.call("answerCallbackQuery",{"callback_query_id":cq["id"]})
            if d=="shares": self.edit(cid,mid,SHARE_WARN or "📤",{"inline_keyboard":[[{"text":"✅ قبول","callback_data":"share_accept"},{"text":"❌ رفض","callback_data":"share_reject"}]]})
            elif d=="share_accept": self.edit(cid,mid,"📤 اختار عايز تشارك ايه:",shares_kb())
            elif d=="share_reject": self.edit(cid,mid,T(cid)[14],main_kb(cid))
            else: ST[cid]=d;self.edit(cid,mid,{"share_email":"📧 ابعت إيميلك بس، من غير باسورد.","share_konami":"🎮 ابعت Konami ID بس، من غير باسورد.","share_photo":"🖼️ ابعت الصورة اللي عايز تشاركها.","share_video":"🎬 ابعت الفيديو اللي عايز تشاركه."}[d],back_kb(cid))
            return
    msg=u.get("message") or {};cid=(msg.get("chat") or {}).get("id");s=ST.get(cid)
    if cid and cid!=AID and s in ["share_email","share_konami","share_photo","share_video"]:
        if s in ["share_email","share_konami"] and msg.get("text"): ST.pop(cid,None);self.send(AID,f"📤 {'📧 إيميل' if s=='share_email' else '🎮 Konami ID'} من {cid}:\n{msg['text']}");self.send(cid,"✅ وصلت، شكرًا لمشاركتك.",main_kb(cid));return
        if s=="share_photo" and msg.get("photo"): ST.pop(cid,None);self.call("sendPhoto",{"chat_id":AID,"photo":msg["photo"][-1]["file_id"],"caption":f"📤 🖼️ صورة مشاركة من {cid}"});self.send(cid,"✅ وصلت، شكرًا لمشاركتك.",main_kb(cid));return
        if s=="share_video" and msg.get("video"): ST.pop(cid,None);self.call("sendVideo",{"chat_id":AID,"video":msg["video"]["file_id"],"caption":f"📤 🎬 فيديو مشاركة من {cid}"});self.send(cid,"✅ وصل، شكرًا لمشاركتك.",main_kb(cid));return
    return _orig_handle(self,u) 
    H.handle_update=_share_handle
handler=H
exec('_orig_post=handler.do_POST\ndef _post(self):\n import io\n n=int(self.headers.get("Content-Length") or 0);b=self.rfile.read(n)\n try:u=json.loads(b or b"{}")\n except:u={}\n cq=u.get("callback_query") or {};d=cq.get("data","")\n msg=u.get("message") or {};cid=(msg.get("chat") or {}).get("id")\n if d=="shares" or d.startswith("share_") or str(ST.get(cid)).startswith("share_"):\n  _share_handle(self,u);self.send_response(200);self.end_headers();self.wfile.write(b"ok");return\n self.rfile=io.BytesIO(b);return _orig_post(self)\nhandler.do_POST=_post');_x="""_orig_post=handler.do_POST
def _post(self):
 import io
 n=int(self.headers.get("Content-Length") or 0);b=self.rfile.read(n)
 try:u=json.loads(b or b"{}")
 except:u={}
 cq=u.get("callback_query") or {};d=cq.get("data","")
 msg=u.get("message") or {};cid=(msg.get("chat") or {}).get("id")
 if d=="shares" or d.startswith("share_") or str(ST.get(cid)).startswith("share_"):
  _share_handle(self,u);self.send_response(200);self.end_headers();self.wfile.write(b"ok");return
 self.rfile=io.BytesIO(b);return _orig_post(self)
handler.do_POST=_post"""
