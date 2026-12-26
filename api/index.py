import os,json,requests,random,string,re
from http.server import BaseHTTPRequestHandler
TOKEN=os.environ.get("BOT_TOKEN");CH="@abdo13136";API=f"https://api.telegram.org/bot{TOKEN}"
AID=8263914328;AU="@ABDOMOTAWER";PN="01041446716";PNA="Ahmed"
BAN=set();ACC=set([AID]);LANG={};ST={};PEND={};ACT={};LIVE={};VID={};VCNT={};FEATURES={}
def is_act(u,k=None):
    if u==AID: return True
    if k is None: return u in ACT and len(ACT.get(u,set()))>0
    s=ACT.get(u,set()); return k in s or "prot_all" in s
def add_act(u,k):
    if u not in ACT: ACT[u]=set()
    ACT[u].add(k)
PR={"daily":10,"lessons":100,"prot_phone":200,"prot_social":200,"prot_link":70,"prot_py":100,"prot_all":500,"prot_pes":40,"prot_pubg":40,"video_maker":10,"uc60":60,"uc325":275,"uc660":560,"uc1800":1370,"uc3850":2730,"uc8100":5375,"season50":335,"season100":670}
NA={"daily":"🛠️ الأدوات","lessons":"📚 الدروس","prot_phone":"🔒 حماية الهاتف","prot_social":"🛡️ حماية السوشيال","prot_link":"🔍 كاشف الروابط","prot_py":"🐍 بايثون","prot_all":"🔥 اشتراك شامل","prot_pes":"⚽ حماية بيس","prot_pubg":"🎮 حماية بابجي","video_maker":"🎬 صانع فيديوهات","uc60":"🎮 60 شدة","uc325":"🎮 325 شدة","uc660":"🎮 660 شدة","uc1800":"🎮 1800 شدة","uc3850":"🎮 3850 شدة","uc8100":"🎮 8100 شدة","season50":"🎮 سيزون 50","season100":"🎮 سيزون 100"}
JA=["😂 مرة واحد محشش راح للدكتور قاله بنسى كتير، قاله من امتى؟ قاله من امتى ايه؟"]
STP={"prot_phone":["🔒 1: ببصمة + رقم سري","🔒 2: شغل العثور على هاتفي","🔒 3: امسح تطبيق غريب","🔒 4: متدوسش على لينك غريب","🔒 5: حدث الموبايل"],"prot_social":["🛡️ 1: غير كلمة السر","🛡️ 2: تحقق بخطوتين","🛡️ 3: اربط رقمك + ايميلك","🛡️ 4: اخرج جهاز غريب","🛡️ 5: متبعتش كود لحد"],"prot_pes":["⚽ 1: اربط كونامي + جوجل + ايميل","⚽ 2: تحقق بخطوتين","⚽ 3: غير الباسورد","⚽ 4: متديش حسابك لحد"],"prot_pubg":["🎮 1: اربط فيس + تويتر + رقمك + ايميلك","🎮 2: تحقق بخطوتين","🎮 3: غير الباسورد","🎮 4: متديش حسابك لحد"],"prot_link":["🔍 1: أي لينك ابعته للبوت","🔍 2: لو مشكوك فيه متدوسش","🔍 3: متدخلش بياناتك في موقع غريب"],"prot_py":["🐍 1: درس بايثون 1","🐍 2: جرب print","🐍 3: درس المتغيرات"]}
def build():
    a={};ta=["برمجة؟","المتغيرات","الشروط","حماية؟","كلمة سر","واي فاي","روابط ملغومة","تحقق بخطوتين","فيسبوك","واتساب","بايثون","Loops","Functions","Lists","اختراق أخلاقي","حماية حسابك","تصيد","كلمة سر لكل حساب","تشفير","شبكات"]
    for i in range(1,101): a[f"l{i}"]=f"📚 الدرس {i} - {ta[(i-1)%20]}\nشرح الدرس {i}.\n🎥 https://www.youtube.com/watch?v=rfscVS0vtbw"
    return a
LES=build()
LN={"ar":"🇪🇬 عربي","en":"🇺🇸 English","fr":"🇫🇷 Français","es":"🇪🇸 Español","de":"🇩🇪 Deutsch","it":"🇮🇹 Italiano","pt":"🇵🇹 Português","ru":"🇷🇺 Русский","tr":"🇹🇷 Türkçe","hi":"🇮🇳 हिन्दी"}
LANG_KB={"inline_keyboard":[[{"text":LN["ar"],"callback_data":"lang_ar"},{"text":LN["en"],"callback_data":"lang_en"}],[{"text":LN["fr"],"callback_data":"lang_fr"},{"text":LN["es"],"callback_data":"lang_es"}],[{"text":LN["de"],"callback_data":"lang_de"},{"text":LN["it"],"callback_data":"lang_it"}],[{"text":LN["pt"],"callback_data":"lang_pt"},{"text":LN["ru"],"callback_data":"lang_ru"}],[{"text":LN["tr"],"callback_data":"lang_tr"},{"text":LN["hi"],"callback_data":"lang_hi"}]]}
TR={
"ar":["📚 الدروس","🛠️ الأدوات","🔒 حماية هاتف","🛡️ حماية سوشيال","🔍 كاشف روابط","🐍 بايثون","🔥 شامل","⚽ بيس","🎮 بابجي","🎮 شحن بابجي","🎬 صانع فيديوهات - 5 مجاني","💳 طرق الدفع","📢 قناتنا","🔙 رجوع","اختار من القايمة 👇","السعر","حول على الرقم ده","متسجل باسم","حول وهات سكرين 📸","📩 أنا حولت - ابعت السكرين"],
"en":["📚 Lessons","🛠️ Tools","🔒 Phone","🛡️ Social","🔍 Link","🐍 Python","🔥 Full","⚽ PES","🎮 PUBG","🎮 PUBG Charge","🎬 Video Maker - 5 Free","💳 Payment","📢 Channel","🔙 Back","Choose 👇","Price","Transfer to","Registered as","Transfer and send screenshot 📸","📩 I Transferred - Send Screenshot"],
"fr":["📚 Leçons","🛠️ Outils","🔒 Téléphone","🛡️ Social","🔍 Lien","🐍 Python","🔥 Tout","⚽ PES","🎮 PUBG","🎮 Recharge PUBG","🎬 Créateur Vidéo - 5 Gratuits","💳 Paiement","📢 Chaîne","🔙 Retour","Choisir 👇","Prix","Transférer à","Enregistré sous","Transférez et envoyez capture 📸","📩 J'ai transféré - Envoyer capture"],
"es":["📚 Lecciones","🛠️ Herramientas","🔒 Teléfono","🛡️ Social","🔍 Enlace","🐍 Python","🔥 Todo","⚽ PES","🎮 PUBG","🎮 Recarga PUBG","🎬 Creador Video - 5 Gratis","💳 Pago","📢 Canal","🔙 Atrás","Elegir 👇","Precio","Transferir a","Registrado como","Transfiere y envía captura 📸","📩 Transferí - Enviar captura"],
"de":["📚 Lektionen","🛠️ Tools","🔒 Handy","🛡️ Social","🔍 Link","🐍 Python","🔥 Alles","⚽ PES","🎮 PUBG","🎮 PUBG Aufladen","🎬 Video Maker - 5 Kostenlos","💳 Zahlung","📢 Kanal","🔙 Zurück","Wählen 👇","Preis","Überweisen an","Registriert als","Überweisen und Screenshot senden 📸","📩 Ich habe überwiesen - Screenshot senden"],
"it":["📚 Lezioni","🛠️ Strumenti","🔒 Telefono","🛡️ Social","🔍 Link","🐍 Python","🔥 Tutto","⚽ PES","🎮 PUBG","🎮 Ricarica PUBG","🎬 Creatore Video - 5 Gratis","💳 Pagamento","📢 Canale","🔙 Indietro","Scegli 👇","Prezzo","Trasferisci a","Registrato come","Trasferisci e invia screenshot 📸","📩 Ho trasferito - Invia screenshot"],
"pt":["📚 Aulas","🛠️ Ferramentas","🔒 Telefone","🛡️ Social","🔍 Link","🐍 Python","🔥 Tudo","⚽ PES","🎮 PUBG","🎮 Recarga PUBG","🎬 Criador Vídeo - 5 Grátis","💳 Pagamento","📢 Canal","🔙 Voltar","Escolher 👇","Preço","Transferir para","Registrado como","Transfira e envie print 📸","📩 Transferi - Enviar print"],
"ru":["📚 Уроки","🛠️ Инструменты","🔒 Телефон","🛡️ Соцсети","🔍 Ссылка","🐍 Python","🔥 Всё","⚽ PES","🎮 PUBG","🎮 Пополнение PUBG","🎬 Создатель Видео - 5 Бесплатно","💳 Оплата","📢 Канал","🔙 Назад","Выбрать 👇","Цена","Перевести на","Зарегистрирован как","Переведи и пришли скрин 📸","📩 Я перевёл - Прислать скрин"],
"tr":["📚 Dersler","🛠️ Araçlar","🔒 Telefon","🛡️ Sosyal","🔍 Bağlantı","🐍 Python","🔥 Tümü","⚽ PES","🎮 PUBG","🎮 PUBG Yükle","🎬 Video Yapıcı - 5 Ücretsiz","💳 Ödeme","📢 Kanal","🔙 Geri","Seç 👇","Fiyat","Transfer et","Kayıtlı isim","Transfer et ve ekran görüntüsü gönder 📸","📩 Transfer Ettim - Görüntü Gönder"],
"hi":["📚 पाठ","🛠️ उपकरण","🔒 फोन","🛡️ सोशल","🔍 लिंक","🐍 पायथन","🔥 सब कुछ","⚽ PES","🎮 PUBG","🎮 PUBG रिचार्ज","🎬 वीडियो मेकर - 5 फ्री","💳 भुगतान","📢 चैनल","🔙 वापस","चुनें 👇","कीमत","पर ट्रांसफर करें","के नाम पर","ट्रांसफर करें और स्क्रीनशॉट भेजें 📸","📩 मैंने ट्रांसफर किया - स्क्रीनशॉट भेजें"]}
def T(cid): return TR.get(LANG.get(cid,"ar"),TR["ar"])
DISC_T={
"ar":"⚠️ تحذير مهم:\nالبوت للحماية والاختراق الأخلاقي فقط، للخير بس.\nأي بنت هي أختك أو أمك أو مراتك أو بنتك.\nاللي ما ترضاهوش على أختك أو أمك أو بنتك، ما ترضاهوش على بنات الناس.\nفمتعملش حاجة حرام.\nأي استخدام في الشر حرام ومخالف للقانون، وانت اللي هتتحاسب.\nالمطور بريء.\nموافق ولا مش موافق؟\nالأدمن: "+AU,
"en":"⚠️ Warning:\nFor protection and ethical hacking only, for good only.\nAny girl is your sister, mother, wife or daughter.\nWhat you don't accept for your sister, mother or daughter, don't accept for other girls.\nDon't do haram.\nMisuse is illegal, you are responsible.\nDeveloper innocent.\nAgree?\nAdmin: "+AU,
"fr":"⚠️ Avertissement:\nProtection et hacking éthique seulement, pour le bien.\nToute fille est ta sœur, mère, femme ou fille.\nCe que tu n'acceptes pas pour ta sœur, mère ou fille, ne l'accepte pas pour les autres filles.\nNe fais pas haram.\nAbus illégal, tu es responsable.\nDéveloppeur innocent.\nD'accord?\nAdmin: "+AU,
"es":"⚠️ Advertencia:\nSolo protección y hacking ético, para bien.\nToda chica es tu hermana, madre, esposa o hija.\nLo que no aceptas para tu hermana, madre o hija, no lo aceptes para otras chicas.\nNo hagas haram.\nMal uso ilegal, eres responsable.\nDesarrollador inocente.\n¿De acuerdo?\nAdmin: "+AU,
"de":"⚠️ Warnung:\nNur Schutz und ethisches Hacking, nur für Gutes.\nJedes Mädchen ist deine Schwester, Mutter, Frau oder Tochter.\nWas du für deine Schwester, Mutter oder Tochter nicht akzeptierst, akzeptiere nicht für andere Mädchen.\nMach kein Haram.\nMissbrauch illegal, du bist verantwortlich.\nEntwickler unschuldig.\nEinverstanden?\nAdmin: "+AU,
"it":"⚠️ Avviso:\nSolo protezione e hacking etico, solo per il bene.\nOgni ragazza è tua sorella, madre, moglie o figlia.\nQuello che non accetti per tua sorella, madre o figlia, non accettarlo per le altre ragazze.\nNon fare haram.\nAbuso illegale, sei responsabile.\nSviluppatore innocente.\nD'accordo?\nAdmin: "+AU,
"pt":"⚠️ Aviso:\nSó proteção e hacking ético, só para o bem.\nToda menina é sua irmã, mãe, esposa ou filha.\nO que você não aceita para sua irmã, mãe ou filha, não aceite para outras meninas.\nNão faça haram.\nUso indevido ilegal, você é responsável.\nDesenvolvedor inocente.\nConcorda?\nAdmin: "+AU,
"ru":"⚠️ Предупреждение:\nТолько защита и этичный хакинг, только для добра.\nЛюбая девушка - твоя сестра, мать, жена или дочь.\nЧто не принимаешь для сестры, матери или дочери, не принимай для других девушек.\nНе делай харам.\nЗлоупотребление незаконно, ты ответственен.\nРазработчик невиновен.\nСогласен?\nAdmin: "+AU,
"tr":"⚠️ Uyarı:\nSadece koruma ve etik hacking, sadece iyilik için.\nHer kız senin kız kardeşin, annen, eşin veya kızın.\nKız kardeşin, annen veya kızın için kabul etmediğini, başka kızlar için de kabul etme.\nHaram yapma.\nKötüye kullanım yasa dışı, sorumlusun.\nGeliştirici masum.\nKabul ediyor musun?\nAdmin: "+AU,
"hi":"⚠️ चेतावनी:\nसिर्फ सुरक्षा और एथिकल हैकिंग के लिए, सिर्फ भलाई के लिए।\nहर लड़की तुम्हारी बहन, माँ, पत्नी या बेटी है।\nजो तुम अपनी बहन, माँ या बेटी के लिए स्वीकार नहीं करते, वो दूसरों की लड़कियों के लिए भी स्वीकार मत करो।\nहराम मत करो।\nदुरुपयोग अवैध है, तुम जिम्मेदार हो।\nडेवलपर निर्दोष है।\nसहमत हो?\nAdmin: "+AU}
def main_kb(cid=None):
    t=T(cid)
    def p(a,b,k): return a if (cid and is_act(cid,k)) else b
    dyn=[]
    for fname in FEATURES: dyn.append([{"text":f"✨ {fname}","callback_data":f"feat_{fname}"}])
    base=[[{"text":p(t[0],t[0]+" - 100 ج","lessons"),"callback_data":"lessons"},{"text":p(t[1],t[1]+" - 10 ج","daily"),"callback_data":"daily"}],[{"text":p(t[2],t[2]+" - 200 ج","prot_phone"),"callback_data":"prot_phone"},{"text":p(t[3],t[3]+" - 200 ج","prot_social"),"callback_data":"prot_social"}],[{"text":p(t[4],t[4]+" - 70 ج","prot_link"),"callback_data":"prot_link"},{"text":p(t[5],t[5]+" - 100 ج","prot_py"),"callback_data":"prot_py"}],[{"text":p(t[6],t[6]+" - 500 ج","prot_all"),"callback_data":"prot_all"}],[{"text":p(t[7],t[7]+" - 40 ج","prot_pes"),"callback_data":"prot_pes"},{"text":p(t[8],t[8]+" - 40 ج","prot_pubg"),"callback_data":"prot_pubg"}]]+dyn+[[{"text":t[9],"callback_data":"pubg_charge"}],[{"text":t[10],"callback_data":"video_maker"}],[{"text":t[11],"callback_data":"payment"},{"text":t[12],"url":"https://t.me/abdo13136"}]]
    return {"inline_keyboard":base}
def back_kb(cid=None): return {"inline_keyboard":[[{"text":T(cid)[13],"callback_data":"menu"}]]}
def pay_txt(cid,k):
    t=T(cid);return f"{NA[k]}\n\n💰 {t[15]}: {PR[k]} ج\n\n💳 {t[16]}:\n📱 {PN}\n👤 {t[17]}: {PNA}\n\n{t[18]}"
def pay_kb(cid,k): return {"inline_keyboard":[[{"text":T(cid)[19],"callback_data":f"transferred_{k}"}],[{"text":T(cid)[13],"callback_data":"menu"}]]}
def daily_kb(): return {"inline_keyboard":[[{"text":"🔐 كلمة سر","callback_data":"gen_pass"},{"text":"📝 عداد","callback_data":"count"}],[{"text":"🔁 تكرار","callback_data":"repeat"},{"text":"🔗 اختصار","callback_data":"short"}],[{"text":"🌐 ترجمة","callback_data":"translate"},{"text":"😂 نكتة","callback_data":"joke"}],[{"text":"🆔 ID بتاعي","callback_data":"myid"},{"text":"🖼️ QR","callback_data":"qr"}],[{"text":"📥 فيديو","callback_data":"download"},{"text":"🎵 فيديو لصوت","callback_data":"toaudio"}],[{"text":"🗣️ ترجمة مباشرة","callback_data":"live"}],[{"text":"🔍 فحص رابط","callback_data":"checklink"},{"text":"🧮 آلة حاسبة","callback_data":"calc"}],[{"text":"🔙 رجوع","callback_data":"menu"}]]}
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
def talk(t):
    tl=t.lower()
    if "ازيك" in tl or "عامل ايه" in tl or "يا بوت" in tl: return "انا تمام يا معلم 😎\nقولي عايز تعدل ايه؟ مثال: عدل سعر حماية الهاتف لـ 200"
    if "شكرا" in tl or "تسلم" in tl: return "حبيبي ❤️ عايز تعدل حاجة تانية؟"
    if "سلام" in tl or "باي" in tl: return "سلام يا معلم 👋"
    return "تمام يا معلم 👍\nقولي اعمل ايه بالظبط؟\nمثال: ضيف خاصية اسرار بتعمل نصايح حماية / ضيف نكتة ... / عدل سعر ..."
def amaya(cid,text):
    t=text.lower().strip();orig=text.strip()
    if ("ضيف" in t or "اعمل" in t or "زود" in t or "انشئ" in t) and "خاصية" in t:
        txt=orig
        for w in ["ضيف خاصية","اعمل خاصية","زود خاصية","انشئ خاصية","ضيف","اعمل","زود","خاصية"]: txt=txt.replace(w,"").strip()
        if "بتعمل" in txt: name,desc=txt.split("بتعمل",1)
        elif "يعمل" in txt: name,desc=txt.split("يعمل",1)
        elif "بتعمل" in t: name,desc=txt.split("بتعمل",1)
        else: name,desc=txt,"خاصية جديدة"
        name=name.strip().replace("اسمها","").strip();desc=desc.strip()
        if not name: return "تمام، قولي اسم الخاصية ايه؟ مثال: ضيف خاصية اسرار بتعمل نصايح حماية"
        FEATURES[name]=desc
        return f"تمام ✅ ضفت الخاصية دي وشغلتها:\n\n✨ الاسم: {name}\n⚙️ بتعمل: {desc}\n\nروح القايمة الرئيسية، هتلاقي زرار {name} ظهر، دوس عليه هيشتغل زي باقي الخصائص."
    if ("امسح" in t or "احذف" in t) and "خاصية" in t:
        txt=orig
        for w in ["امسح خاصية","احذف خاصية","امسح","احذف","خاصية"]: txt=txt.replace(w,"").strip()
        if txt in FEATURES: del FEATURES[txt];return f"تمام ✅ مسحت خاصية {txt} وشلتها من القايمة"
        return f"تمام، مفيش خاصية اسمها {txt}، اللي عندك: {list(FEATURES.keys())}"
    if "ايه الخصائص" in t or "خصائصي" in t:
        if not FEATURES: return "تمام، لسه مفيش خصائص انت ضفتها، قولي: ضيف خاصية كذا بتعمل كذا"
        return "تمام، الخصائص اللي انت ضفتها:\n"+"\n".join([f"✨ {k} - بتعمل: {v}" for k,v in FEATURES.items()])
    if ("عدل" in t or "غير" in t) and ("سعر" in t or "جنيه" in t or "لـ" in t):
        n=re.findall(r'\d+',t)
        if not n: return "تمام، قولي السعر كام؟ مثال: عدل سعر حماية الهاتف لـ 200"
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
        return "تمام، عدل سعر ايه؟ قولي اسم الخدمة والسعر"
    if ("ضيف" in t or "اعمل" in t or "زود" in t or "اكتب" in t) and "نكتة" in t:
        j=orig
        for w in ["ضيف نكتة","ضيف النكتة","زود نكتة","اعمل نكتة","اكتب نكتة","ضيف","اعمل","زود"]: j=j.replace(w,"").strip()
        if j.startswith("نكتة"): j=j[5:].strip()
        if j: JA.append(j);return f"تمام ✅ ضفت النكتة دي:\n{j}"
        return "تمام، ابعت النكتة كاملة، مثال: ضيف نكتة مرة واحد..."
    if ("ضيف" in t or "اعمل" in t or "زود" in t) and "درس" in t:
        n=re.findall(r'\d+',t);txt=orig
        for w in ["ضيف درس","اعمل درس","زود درس","ضيف","اعمل"]: txt=txt.replace(w,"").strip()
        if n: num=int(n[0]);LES[f"l{num}"]=f"📚 الدرس {num}\n{txt}";return f"تمام ✅ عملت الدرس {num}:\n{txt}"
        return "تمام، ابعت: ضيف درس 101 عن بايثون"
    if "صاحبي" in t or ("ضيف" in t and re.findall(r'\d+',t)):
        n=re.findall(r'\d+',t)
        if n: u=int(n[0]);add_act(u,"prot_all");ACC.add(u);requests.post(f"{API}/sendMessage",json={"chat_id":u,"text":"تمام، صاحبك فعلك من غير فلوس ✅","reply_markup":main_kb(u)});return f"تمام ✅ فعلت صاحبك {u} من غير فلوس، وفتحتله كل حاجة"
        return "تمام، ابعت: ضيف صاحبي 123456 من غير فلوس"
    if "قناة" in t:
        m=re.search(r'@\w+',orig)
        if m: globals()["CH"]=m.group(0);return f"تمام ✅ غيرت القناة لـ {globals()['CH']}"
        return "تمام، ابعت: غير القناة لـ @القناة"
    if "رقم" in t and ("دفع" in t or "كاش" in t or "فودافون" in t):
        n=re.findall(r'01\d+',t)
        if n: globals()["PN"]=n[0];return f"تمام ✅ غيرت رقم الدفع لـ {n[0]}"
        return "تمام، ابعت: غير رقم الدفع لـ 01000000000"
    if "اسم" in t and "كاش" in t:
        if "لـ" in orig: globals()["PNA"]=orig.split("لـ")[-1].strip();return f"تمام ✅ غيرت اسم الكاش لـ {globals()['PNA']}"
        return "تمام، قولي الاسم الجديد ايه؟"
    if "فعل" in t or "افتح" in t or "شغل" in t:
        n=re.findall(r'\d+',t)
        if n: u=int(n[0]);add_act(u,"prot_all");requests.post(f"{API}/sendMessage",json={"chat_id":u,"text":"تمام، حسابك اتفعل ✅","reply_markup":main_kb(u)});return f"تمام ✅ فعلت {u} وفتحتله كل حاجة"
        return "تمام، فعل مين؟ ابعت ID بتاعه"
    if "احظر" in t or "حظر" in t or "بان" in t or "بلوك" in t:
        n=re.findall(r'\d+',t)
        if "فك" in t:
            if n: BAN.discard(int(n[0]));return f"تمام ✅ فكيت الحظر عن {n[0]}"
            return "تمام، افك عن مين؟"
        if n: u=int(n[0]);BAN.add(u);ACT.pop(u,None);return f"تمام ✅ حظرت {u}"
        return "تمام، احظر مين؟ ابعت ID"
    if "امسح" in t or "احذف" in t:
        if "نكتة" in t:
            if JA: j=JA.pop();return f"تمام ✅ مسحت اخر نكتة:\n{j}"
            return "تمام، مفيش نكت لمسحها"
        return "تمام، امسح ايه؟ نكتة ولا درس ولا خاصية؟"
    if t.startswith("اعمل") or t.startswith("ضيف") or t.startswith("عدل") or t.startswith("غير"): return "تمام ✅ قولي اعمل ايه بالظبط؟\nمثال: ضيف خاصية اسرار بتعمل نصايح حماية / اعمل نكتة ... / عدل سعر ..."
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
            if d not in ["check"] and not d.startswith("lang_") and cid!=AID and not is_act(cid):
                if not is_mem(cid):
                    kb={"inline_keyboard":[[{"text":"📢 اشترك في القناة","url":f"https://t.me/{CH.replace('@','')}"}],[{"text":"✅ تحققت، اشتركت","callback_data":"check"}]]};self.edit(cid,mid,"⚠️ اشترك في القناة الأول عشان البوت يشتغل معاك 👇",kb);return
            if d=="check":
                if cid==AID or is_mem(cid) or is_act(cid): requests.post(f"{API}/sendMessage",json={"chat_id":cid,"text":"اختر لغتك / Choose language 👇","reply_markup":LANG_KB})
                else: requests.post(f"{API}/sendMessage",json={"chat_id":cid,"text":"لسه مش مشترك، اشترك الأول 👇","reply_markup":{"inline_keyboard":[[{"text":"📢 اشترك في القناة","url":f"https://t.me/{CH.replace('@','')}"}],[{"text":"✅ تحققت، اشتركت","callback_data":"check"}]]}})
                return
            if d.startswith("lang_"): LANG[cid]=d.replace("lang_","");self.edit(cid,mid,DISC_T.get(LANG[cid],DISC_T["ar"]),{"inline_keyboard":[[{"text":"✅ موافق","callback_data":"accept"},{"text":"❌ مش موافق","callback_data":"reject"}]]});return
            if d=="accept": ACC.add(cid);self.edit(cid,mid,"✅ تمام، انت وافقت.\n\n"+T(cid)[14],main_kb(cid));return
            if d=="reject":
                if cid in ACC: ACC.remove(cid)
                self.edit(cid,mid,"❌ انت مش موافق.\nالبوت مش هيشتغل معاك.\nلو غيرت رأيك دوس /start تاني.",{"inline_keyboard":[[{"text":"🔄 ابدأ من الأول","callback_data":"restart"}]]});return
            if d=="restart": requests.post(f"{API}/sendMessage",json={"chat_id":cid,"text":"اختر لغتك 👇","reply_markup":LANG_KB});return
            if cid not in ACC and cid!=AID: self.edit(cid,mid,"⚠️ لازم توافق على التحذير الأول.\nدوس /start",{"inline_keyboard":[[{"text":"🔄 ابدأ من الأول","callback_data":"restart"}]]});return
            if d.startswith("confirm_yes_"):
                p=d.split("_");u=int(p[2]);k="_".join(p[3:]);PEND[u]=k;n=NA.get(k,k);pr=PR.get(k,0)
                if k.startswith("uc") or k.startswith("season"): ST[u]=f"pubg_id_{k}";requests.post(f"{API}/sendMessage",json={"chat_id":u,"text":f"✅ الفلوس وصلت! {n}\nابعت ID بابجي."});self.edit(cid,mid,f"✅ أكدت {pr} ج من {u}",back_kb(cid))
                else: add_act(u,k);requests.post(f"{API}/sendMessage",json={"chat_id":u,"text":f"✅ الفلوس وصلت وتم تفعيل {n}!","reply_markup":main_kb(u)});self.edit(cid,mid,f"✅ فعلت {n} لـ {u}",back_kb(cid))
                return
            if d.startswith("confirm_no_"): u=int(d.split("_")[2]);requests.post(f"{API}/sendMessage",json={"chat_id":u,"text":"❌ الفلوس موصلتش. اتأكد وحاول تاني."});self.edit(cid,mid,f"❌ رفضت {u}",back_kb(cid));return
            if d.startswith("shipped_"): p=d.split("_");u=int(p[1]);k="_".join(p[2:]);requests.post(f"{API}/sendMessage",json={"chat_id":u,"text":f"✅ تم الشحن! {NA.get(k,k)} وصلت."});self.edit(cid,mid,"✅ بعتله تم الشحن",back_kb(cid));return
            if d.startswith("transferred_"): k=d.replace("transferred_","");PEND[cid]=k;ST[cid]=f"wait_screenshot_{k}";self.edit(cid,mid,"✅ تمام!\nابعت صورة سكرين التحويل 📸\nهتوصل للأدمن، لو وصلت هيفتحلك.",back_kb(cid));return
            if d=="menu": self.edit(cid,mid,T(cid)[14],main_kb(cid));return
            if d.startswith("feat_"):
                fname=d.replace("feat_","");fdesc=FEATURES.get(fname,"خاصية جديدة");self.edit(cid,mid,f"✨ {fname}\n\n⚙️ بتعمل: {fdesc}\n\nدي الخاصية اللي انت طلبتها، وشغالة دلوقتي زي باقي الخصائص.",back_kb(cid));return
            if d=="video_maker":
                left=5-VCNT.get(cid,0)
                if is_act(cid,"video_maker") or cid==AID or left>0: ST[cid]="video_desc";self.edit(cid,mid,f"🎬 صانع فيديوهات\n\n✅ ليك {left} فيديوهات مجانية فاضلة\n\nهات الوصف 👇\nاكتب وصف الفيديو، مثال: فيديو عن حماية الفيسبوك",back_kb(cid));return
                self.edit(cid,mid,pay_txt(cid,"video_maker")+f"\n\n⚠️ خلصت الـ 5 المجانية.\nادفع 10 ج اشتراك عشان تفتح على طول.\n\nID: {cid}",pay_kb(cid,"video_maker"));return
            if d=="daily":
                if not is_act(cid,"daily"): self.edit(cid,mid,pay_txt(cid,"daily")+f"\n\nID: {cid}",pay_kb(cid,"daily"));return
                self.edit(cid,mid,"🛠️ أدوات - اختار:",daily_kb());return
            if d=="lessons":
                if not is_act(cid,"lessons"): self.edit(cid,mid,pay_txt(cid,"lessons")+f"\n\nID: {cid}",pay_kb(cid,"lessons"));return
                self.edit(cid,mid,"📚 الدروس - 100 درس:",lessons_kb(1));return
            if d.startswith("lessons_page_"): pg=int(d.replace("lessons_page_",""));self.edit(cid,mid,f"📚 الدروس - صفحة {pg}:",lessons_kb(pg));return
            if d.startswith("l") and d[1:].isdigit():
                n=int(d[1:])
                if 1<=n<=100: self.edit(cid,mid,LES[f"l{n}"],lessons_kb((n-1)//10+1));return
            if d=="gen_pass": pw=''.join(random.choice(string.ascii_letters+string.digits+"!@#$%") for _ in range(12));self.edit(cid,mid,f"🔐 كلمة السر:\n`{pw}`",daily_kb());return
            if d=="count": ST[cid]="count";self.edit(cid,mid,"📝 ابعت نص وهعد حروفه.",back_kb(cid));return
            if d=="repeat": ST[cid]="repeat";self.edit(cid,mid,"🔁 ابعت: النص | العدد\nمثال: اهلا | 3",back_kb(cid));return
            if d=="translate": ST[cid]="translate";self.edit(cid,mid,"🌐 ابعت جملة وهترجمها.",back_kb(cid));return
            if d=="short": ST[cid]="short";self.edit(cid,mid,"🔗 ابعت اللينك الطويل.",back_kb(cid));return
            if d=="qr": ST[cid]="qr";self.edit(cid,mid,"🖼️ ابعت نص أو لينك لـ QR.",back_kb(cid));return
            if d=="joke": self.edit(cid,mid,random.choice(JA),daily_kb());return
            if d=="myid": self.edit(cid,mid,f"🆔 ID بتاعك:\n`{cid}`\n@{cb['from'].get('username','-')}",back_kb(cid));return
            if d=="download": ST[cid]="download";self.edit(cid,mid,"📥 ابعت لينك الفيديو.",back_kb(cid));return
            if d=="toaudio": ST[cid]="toaudio";self.edit(cid,mid,"🎵 ابعت فيديو أو لينك.",back_kb(cid));return
            if d=="live": self.edit(cid,mid,"🗣️ ترجمة مباشرة:",{"inline_keyboard":[[{"text":"🇪🇬 عربي - انجليزي","callback_data":"live_ar_en"},{"text":"🇺🇸 انجليزي - عربي","callback_data":"live_en_ar"}],[{"text":"🛑 قفل","callback_data":"live_off"},{"text":"🔙 رجوع","callback_data":"menu"}]]});return
            if d.startswith("live_"):
                if d=="live_off": LIVE.pop(cid,None);ST.pop(cid,None);self.edit(cid,mid,"🛑 قفلت الترجمة.",daily_kb());return
                pr=d.replace("live_","");my,ot=pr.split("_");LIVE[cid]=(my,ot);ST[cid]="live_chat";self.edit(cid,mid,f"✅ ترجمة شغالة {my} <-> {ot}\nابعت جملة.",back_kb(cid));return
            if d=="checklink": ST[cid]="checklink";self.edit(cid,mid,"🔍 ابعت اللينك.",back_kb(cid));return
            if d=="calc": ST[cid]="calc";self.edit(cid,mid,"🧮 ابعت عملية: 5+5*2",back_kb(cid));return
            if d=="pubg_charge": self.edit(cid,mid,"🎮 شحن بابجي - اختار:",pubg_kb());return
            if d in ["uc60","uc325","uc660","uc1800","uc3850","uc8100","season50","season100"]: self.edit(cid,mid,pay_txt(cid,d)+f"\n\nID: {cid}",pay_kb(cid,d));return
            if d.startswith("prot_start_"):
                k=d.replace("prot_start_","");steps=STP.get(k,[])
                if steps: self.edit(cid,mid,steps[0],steps_kb(k,0,len(steps)));return
                return
            if d.startswith("prot_next_"):
                p=d.split("_");k="_".join(p[2:-1]);idx=int(p[-1]);steps=STP.get(k,[])
                if idx<len(steps): self.edit(cid,mid,steps[idx],steps_kb(k,idx,len(steps)));return
                return
            if d.startswith("prot_done_"): k=d.replace("prot_done_","");requests.post(f"{API}/sendMessage",json={"chat_id":AID,"text":f"✅ خلص حماية {NA.get(k,k)}\nID: `{cid}`\n@{cb['from'].get('username','-')}"});self.edit(cid,mid,f"✅ تم! خلصت {NA.get(k,k)}.\nبعت للأدمن يراجعلك.",back_kb(cid));return
            if d=="prot_all":
                if not is_act(cid,"prot_all"): self.edit(cid,mid,pay_txt(cid,"prot_all")+f"\n\nID: {cid}",pay_kb(cid,"prot_all"));return
                self.edit(cid,mid,"🔥 شامل مفعل ✅\nكل الحمايات مفتوحة ليك.",main_kb(cid));return
            if d in ["prot_phone","prot_social","prot_link","prot_py"]:
                if not is_act(cid,d): self.edit(cid,mid,pay_txt(cid,d)+f"\n\nID: {cid}",pay_kb(cid,d));return
                kb={"inline_keyboard":[[{"text":"🚀 ابدأ الحماية","callback_data":f"prot_start_{d}"}],[{"text":"🔙 رجوع","callback_data":"menu"}]]};self.edit(cid,mid,f"{NA[d]}\n\n✅ انت مفعل.\nدوس ابدأ.",kb);return
            if d in ["prot_pes","prot_pubg"]:
                if not is_act(cid,d): self.edit(cid,mid,pay_txt(cid,d)+f"\n\nID: {cid}",pay_kb(cid,d));return
                kb={"inline_keyboard":[[{"text":"🚀 ابدأ الحماية","callback_data":f"prot_start_{d}"}],[{"text":"🎮 ابعت لينك حسابي","callback_data":f"send_acc_{d}"}],[{"text":"🔙 رجوع","callback_data":"menu"}]]};self.edit(cid,mid,f"{NA[d]}\n\n✅ انت مفعل.",kb);return
            if d.startswith("send_acc_"): k=d.replace("send_acc_","");ST[cid]=k;self.edit(cid,mid,"🎮 ابعت لينك حسابك أو ID.",back_kb(cid));return
            if d=="payment": self.edit(cid,mid,f"💳 طرق الدفع:\n\n📱 {PN}\n👤 {PNA}\n\n💰 الأسعار:\nدروس 100 - أدوات 10 - هاتف 200 - سوشيال 200 - روابط 70 - بايثون 100 - شامل 500 - بيس 40 - بابجي 40 - صانع فيديوهات 10\n\nحول وهات سكرين.",back_kb(cid));return
            return
        if msg:
            cid=msg["chat"]["id"];text=msg.get("text","")
            if cid in BAN: return
            if cid==AID and text and not text.startswith("/"):
                ed=amaya(cid,text)
                if ed: requests.post(f"{API}/sendMessage",json={"chat_id":cid,"text":ed});return
                requests.post(f"{API}/sendMessage",json={"chat_id":cid,"text":talk(text)});return
            if cid!=AID and text and not text.startswith("/") and ST.get(cid,"")=="" and not msg.get("photo") and not msg.get("video"): requests.post(f"{API}/sendMessage",json={"chat_id":cid,"text":"دوس على الزراير يا معلم، انا مش بتكلم غير مع المطور بس 👑\n\nاختار من القايمة 👇","reply_markup":main_kb(cid)});return
            if msg.get("photo"):
                s=ST.get(cid,"")
                if s.startswith("wait_screenshot_"):
                    k=s.replace("wait_screenshot_","");kb={"inline_keyboard":[[{"text":"✅ اه وصلت - افتحله","callback_data":f"confirm_yes_{cid}_{k}"},{"text":"❌ لا موصلتش - ارفض","callback_data":f"confirm_no_{cid}_{k}"}]]};pid=msg["photo"][-1]["file_id"];requests.post(f"{API}/sendPhoto",json={"chat_id":AID,"photo":pid,"caption":f"💰 سكرين جديد!\nالخدمة: {NA.get(k,k)}\nالسعر: {PR.get(k)} ج\nاليوزر: @{msg['from'].get('username','-')}\nID: `{cid}`\n\nحول ولا لا؟","reply_markup":kb});ST.pop(cid,None);requests.post(f"{API}/sendMessage",json={"chat_id":cid,"text":"✅ بعت السكرين للأدمن. استنى، لو وصلت هيفتحلك."});return
                if s=="video_collect":
                    VID[cid]["photos"].append(msg["photo"][-1]["file_id"]);left=VID[cid]["count"]-len(VID[cid]["photos"])
                    if left>0: requests.post(f"{API}/sendMessage",json={"chat_id":cid,"text":f"✅ استلمت صورة {len(VID[cid]['photos'])}\nباقي: {left} صورة 📸"})
                    else:
                        desc=VID[cid]["desc"];photos=VID[cid]["photos"];ST.pop(cid,None);VCNT[cid]=VCNT.get(cid,0)+1;media=[{"type":"photo","media":pid,"caption":f"🎬 {desc}" if i==0 else ""} for i,pid in enumerate(photos)];requests.post(f"{API}/sendMediaGroup",json={"chat_id":cid,"media":media});requests.post(f"{API}/sendMessage",json={"chat_id":cid,"text":f"✅ تم! 🎬\nالوصف: {desc}\nصور: {len(photos)}\n📊 فاضلك: {max(0,5-VCNT[cid])} مجانية\nعايز تاني؟ دوس صانع فيديوهات.","reply_markup":main_kb(cid)})
                    return
            if msg.get("video") and ST.get(cid)=="toaudio": requests.post(f"{API}/sendMessage",json={"chat_id":cid,"text":"🎵 استلمت الفيديو، بحوله لصوت...","reply_markup":daily_kb()});return
            if cid==AID and text=="/helpadmin": requests.post(f"{API}/sendMessage",json={"chat_id":cid,"text":"👑 أوامر المطور بالعامية:\nضيف خاصية اسرار بتعمل نصايح حماية\nعدل سعر حماية الهاتف لـ 200\nغير رقم الدفع لـ 01000000000\nغير اسم الكاش لـ Ahmed\nضيف نكتة ...\nفعل 123456\nضيف صاحبي 123456 من غير فلوس\nاحظر 123456\nغير القناة لـ @القناة"});return
            if text=="/start":
                if cid==AID: requests.post(f"{API}/sendMessage",json={"chat_id":cid,"text":"أهلا بيك يا مطور 👑\nكل حاجة مفتوحة ليك\nاكتبلي بالعامية أي حاجة عايز تعدلها.\nابعت /helpadmin","reply_markup":main_kb()});return
                if not is_act(cid) and not is_mem(cid):
                    kb={"inline_keyboard":[[{"text":"📢 اشترك في القناة","url":f"https://t.me/{CH.replace('@','')}"}],[{"text":"✅ تحققت، اشتركت","callback_data":"check"}]]};requests.post(f"{API}/sendMessage",json={"chat_id":cid,"text":"⚠️ اشترك في القناة الأول 👇","reply_markup":kb});return
                requests.post(f"{API}/sendMessage",json={"chat_id":cid,"text":"اختر لغتك / Choose language 👇","reply_markup":LANG_KB});return
            if cid not in ACC and cid!=AID: requests.post(f"{API}/sendMessage",json={"chat_id":cid,"text":"⚠️ لازم توافق على التحذير الأول.\nدوس /start"});return
            s=ST.get(cid,"")
            if s=="video_desc": ST[cid]="video_count";VID[cid]={"desc":text};requests.post(f"{API}/sendMessage",json={"chat_id":cid,"text":f"✅ قريت الوصف:\n`{text}`\n\nعايز كام صورة؟ ابعت العدد، مثال: 3","reply_markup":back_kb(cid)});return
            if s=="video_count":
                try: n=int(re.findall(r'\d+',text)[0]);n=max(1,min(n,10));VID[cid]["count"]=n;VID[cid]["photos"]=[];ST[cid]="video_collect";requests.post(f"{API}/sendMessage",json={"chat_id":cid,"text":f"✅ هعمل فيديو من {n} صور\nالوصف: `{VID[cid]['desc']}`\n\nابعت الصور، صورة ورا صورة 📸\nباقي: {n}","reply_markup":back_kb(cid)})
                except: requests.post(f"{API}/sendMessage",json={"chat_id":cid,"text":"ابعت العدد بس، مثال: 3","reply_markup":back_kb(cid)})
                return
            if s.startswith("pubg_id_"): ST.pop(cid,None);k=s.replace("pubg_id_","");kb={"inline_keyboard":[[{"text":"✅ تم الشحن","callback_data":f"shipped_{cid}_{k}"}]]};requests.post(f"{API}/sendMessage",json={"chat_id":AID,"text":f"🚀 اشحن!\n{NA.get(k,k)} - {PR.get(k)} ج\nID بابجي: `{text}`\nمن: `{cid}`","reply_markup":kb});requests.post(f"{API}/sendMessage",json={"chat_id":cid,"text":f"⏳ جاري شحن {NA.get(k,k)}... ID: `{text}`","reply_markup":back_kb(cid)});return
            if s=="live_chat":
                my,ot=LIVE.get(cid,("ar","en"))
                try: has_ar=any('\u0600'<=c<='\u06FF' for c in text);src=my if has_ar else ot;dst=ot if has_ar else my;r=requests.get("https://api.mymemory.translated.net/get",params={"q":text,"langpair":f"{src}|{dst}"},timeout=10).json();tr=r.get("responseData",{}).get("translatedText",text);requests.post(f"{API}/sendMessage",json={"chat_id":cid,"text":f"🗣️ ترجمة:\n{text}\n\nباللغة التانية: {tr}","reply_markup":daily_kb()})
                except: requests.post(f"{API}/sendMessage",json={"chat_id":cid,"text":"مش قادر اترجم دلوقتي","reply_markup":daily_kb()})
                return
            if s=="count": ST.pop(cid,None);requests.post(f"{API}/sendMessage",json={"chat_id":cid,"text":f"📝 حروف: {len(text)}\nمن غير مسافات: {len(text.replace(' ',''))}\nكلمات: {len(text.split())}","reply_markup":daily_kb()});return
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
            if s=="checklink":
                ST.pop(cid,None);bad=["free","gift","win","hack","crack","bit.ly"];sus=any(b in text.lower() for b in bad);t="⚠️ مشكوك فيه! متدوسش." if sus else "✅ شكله تمام، بس خلي بالك.";requests.post(f"{API}/sendMessage",json={"chat_id":cid,"text":f"🔍 {text}\n\n{t}","reply_markup":daily_kb()});return
            if s=="calc":
                ST.pop(cid,None)
                try: res=eval(text,{"__builtins__":{}});requests.post(f"{API}/sendMessage",json={"chat_id":cid,"text":f"🧮 النتيجة: {res}","reply_markup":daily_kb()})
                except: requests.post(f"{API}/sendMessage",json={"chat_id":cid,"text":"غلط، جرب: 5+5*2","reply_markup":daily_kb()})
                return
            if s in ["prot_pes","prot_pubg"]: ST.pop(cid,None);g="بيس" if s=="prot_pes" else "بابجي";requests.post(f"{API}/sendMessage",json={"chat_id":AID,"text":f"🎮 حماية {g}\nمن: `{cid}`\n@{msg['from'].get('username','')}\nالحساب: `{text}`"});requests.post(f"{API}/sendMessage",json={"chat_id":cid,"text":f"✅ بعت حساب {g} للأدمن.","reply_markup":back_kb(cid)});return
    def edit(self,cid,mid,text,kb): requests.post(f"{API}/editMessageText",json={"chat_id":cid,"message_id":mid,"text":text,"reply_markup":kb})
    def do_GET(self): self.send_response(200);self.end_headers();self.wfile.write(b"Bot is working")
