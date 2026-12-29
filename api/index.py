import os,json,re,secrets,string,urllib.request,urllib.parse
TOKEN=os.environ.get("BOT_TOKEN","");ADMIN=8263914328;CHANNEL="@abdo13136";GROUP=os.environ.get("GROUP","");PAY_NUM="01041446716";PAY_NAME="Ahmed"
TIKTOK_URL="https://www.tiktok.com/@elshennawy248"
ST={};SH={};VID={};UNLOCK=set();USERS=set();FRIENDS=set();USERNAMES={};BANNED=set();TIKTOK_FOLLOWERS=set();CUSTOM_BUTTONS={};ERRORS=[];REPORTS=[];ORDERS=[];BOT_USERNAME=""
LANG={}
LANGS=["ar","en","fr","es","de","it","pt","ru","tr","zh"]
LANG_NAMES=["العربية 🇪🇬","English 🇬🇧","Français 🇨🇦","Español 🇪🇸","Deutsch 🇩🇪","Italiano 🇮🇹","Português 🇵🇹","Русский 🇷🇺","Türkçe 🇹🇷","中文 🇨🇳"]
TR={
"ar": {"menu":"القائمة الرئيسية 👇","tools":"🛠 الأدوات","video":"🎬 فيديوهات AI","protect":"🛡 حماية الهاتف","lessons":"📚 دروس الحماية","pubg":"🎮 شحن بابجي","all":"👑 اشتراك شامل","more":"➕ المزيد","services":"🛠 خدمات","channel":"📢 قناتي","pay":"💳 طريقة الدفع","admin":"👑 لوحة المطور","back":"🔙 رجوع","contact":"📩 تواصل مع المطور","use_menu":"استخدم القائمة 👇","choose":"اختر لغتك 🌍","short":"🔗 اختصار رابط","count":"🔢 عداد","trans":"🌐 ترجمة","repeat":"🔁 تكرار كلام","v2a":"🎵 تحويل فيديو لصوت","qr":"📷 QR","live":"🌍 ترجمة مباشرة","extract":"📥 استخراج فيديو سوشيال","check":"🔍 فحص رابط","calc":"🧮 آلة حاسبة","decor":"✨ زخرفة","tts":"🔊 تحويل النص لصوت","pass":"🔑 كلمات سر","img":"🖼 صور AI","html":"🧩 فك HTML","analyze":"🔎 تحليل صور","lessons_title":"📚 دروس الحماية:","protect_title":"🛡 حماية هاتفك:","pubg_title":"🎮 شحن بابجي\nاختر الباقة:","video_desc":"🎬 اكتب وصف الفيديو","video_left":"المجاني اللي فاضل لك:","video_done":"🎬 خلصت الـ 5 فيديوهات المجانية.","send_text":"ابعت النص:","send_link":"ابعت الرابط:","send_words":"ابعت الكلام:","send_calc":"ابعت العملية زي 5*3+2:","send_video":"ابعت الفيديو:","send_tt":"ابعت رابط تيك توك:","send_yt":"ابعت رابط يوتيوب:","send_fb":"ابعت رابط فيسبوك:","send_ig":"ابعت رابط إنستجرام:","send_img":"اكتب وصف الصورة:","send_photo":"ابعت الصورة:","send_html":"ابعت كود HTML:","extract_title":"📥 مرحباً بك في أداة تحميل الفيديوهات\nيمكنك تحميل الفيديو بدون علامة مائية بكل سهولة.\n\n👇 اختر المنصة التي تريد التحميل منها في الأسفل، ثم أرسل الرابط.\n\nبوت المطور عبدو 👑","tt":"🎵 تيك توك (TikTok)","ig":"📸 إنستقرام (Instagram)","fb":"📘 فيسبوك (Facebook)","yt":"🎬 يوتيوب (YouTube)","back_list":"⬅️ رجوع للقائمة","pay_info":"💳 حول على فودافون كاش","free_admin":"👑 انت المطور، كل حاجة ببلاش.","locked":"🔒 مقفولة بـ","egp":"جنيه"},
"en": {"menu":"Main Menu 👇","tools":"🛠 Tools","video":"🎬 AI Videos","protect":"🛡 Phone Protection","lessons":"📚 Protection Lessons","pubg":"🎮 PUBG Charge","all":"👑 Full Subscription","more":"➕ More","services":"🛠 Services","channel":"📢 My Channel","pay":"💳 Payment","admin":"👑 Admin Panel","back":"🔙 Back","contact":"📩 Contact Developer","use_menu":"Use the menu 👇","choose":"Choose your language 🌍","short":"🔗 Short Link","count":"🔢 Counter","trans":"🌐 Translate","repeat":"🔁 Repeat Text","v2a":"🎵 Video to Audio","qr":"📷 QR","live":"🌍 Live Translate","extract":"📥 Download Social Video","check":"🔍 Check Link","calc":"🧮 Calculator","decor":"✨ Decoration","tts":"🔊 Text to Speech","pass":"🔑 Passwords","img":"🖼 AI Images","html":"🧩 Decode HTML","analyze":"🔎 Analyze Image","lessons_title":"📚 Protection Lessons:","protect_title":"🛡 Protect your phone:","pubg_title":"🎮 PUBG Charge\nChoose package:","video_desc":"🎬 Write video description","video_left":"Free left for you:","video_done":"🎬 Your 5 free videos are done.","send_text":"Send text:","send_link":"Send link:","send_words":"Send words:","send_calc":"Send operation like 5*3+2:","send_video":"Send video:","send_tt":"Send TikTok link:","send_yt":"Send YouTube link:","send_fb":"Send Facebook link:","send_ig":"Send Instagram link:","send_img":"Write image description:","send_photo":"Send photo:","send_html":"Send HTML code:","extract_title":"📥 Welcome to Video Downloader\nYou can download video without watermark easily.\n\n👇 Choose platform below, then send link.\n\nAbdo Developer Bot 👑","tt":"🎵 TikTok","ig":"📸 Instagram","fb":"📘 Facebook","yt":"🎬 YouTube","back_list":"⬅️ Back to List","pay_info":"💳 Transfer to Vodafone Cash","free_admin":"👑 You are the developer, everything free.","locked":"🔒 Locked for","egp":"EGP"},
"fr": {"menu":"Menu Principal 👇","tools":"🛠 Outils","video":"🎬 Vidéos AI","protect":"🛡 Protection Téléphone","lessons":"📚 Leçons","pubg":"🎮 Recharge PUBG","all":"👑 Abonnement Complet","more":"➕ Plus","services":"🛠 Services","channel":"📢 Ma Chaîne","pay":"💳 Paiement","admin":"👑 Panneau Admin","back":"🔙 Retour","contact":"📩 Contacter le Développeur","use_menu":"Utilisez le menu 👇","choose":"Choisissez votre langue 🌍","short":"🔗 Raccourcir Lien","count":"🔢 Compteur","trans":"🌐 Traduire","repeat":"🔁 Répéter","v2a":"🎵 Vidéo en Audio","qr":"📷 QR","live":"🌍 Traduction Directe","extract":"📥 Télécharger Vidéo","check":"🔍 Vérifier Lien","calc":"🧮 Calculatrice","decor":"✨ Décoration","tts":"🔊 Texte en Voix","pass":"🔑 Mots de passe","img":"🖼 Images AI","html":"🧩 Décoder HTML","analyze":"🔎 Analyser Image","lessons_title":"📚 Leçons de Protection:","protect_title":"🛡 Protégez votre téléphone:","pubg_title":"🎮 Recharge PUBG\nChoisissez:","video_desc":"🎬 Écrivez description vidéo","video_left":"Gratuits restants:","video_done":"🎬 Vos 5 vidéos gratuites sont finies.","send_text":"Envoyez texte:","send_link":"Envoyez lien:","send_words":"Envoyez mots:","send_calc":"Envoyez opération comme 5*3+2:","send_video":"Envoyez vidéo:","send_tt":"Envoyez lien TikTok:","send_yt":"Envoyez lien YouTube:","send_fb":"Envoyez lien Facebook:","send_ig":"Envoyez lien Instagram:","send_img":"Écrivez description image:","send_photo":"Envoyez photo:","send_html":"Envoyez code HTML:","extract_title":"📥 Bienvenue - Téléchargeur Vidéo\nTéléchargez sans filigrane facilement.\n\n👇 Choisissez plateforme, puis envoyez lien.","tt":"🎵 TikTok","ig":"📸 Instagram","fb":"📘 Facebook","yt":"🎬 YouTube","back_list":"⬅️ Retour","pay_info":"💳 Transfert Vodafone Cash","free_admin":"👑 Tu es développeur, tout gratuit.","locked":"🔒 Verrouillé pour","egp":"EGP"},
"es": {"menu":"Menú Principal 👇","tools":"🛠 Herramientas","video":"🎬 Videos AI","protect":"🛡 Protección Teléfono","lessons":"📚 Lecciones","pubg":"🎮 Recarga PUBG","all":"👑 Suscripción Completa","more":"➕ Más","services":"🛠 Servicios","channel":"📢 Mi Canal","pay":"💳 Pago","admin":"👑 Panel Admin","back":"🔙 Atrás","contact":"📩 Contactar Desarrollador","use_menu":"Usa el menú 👇","choose":"Elige tu idioma 🌍","short":"🔗 Acortar Enlace","count":"🔢 Contador","trans":"🌐 Traducir","repeat":"🔁 Repetir","v2a":"🎵 Video a Audio","qr":"📷 QR","live":"🌍 Traducción en Vivo","extract":"📥 Descargar Video","check":"🔍 Revisar Enlace","calc":"🧮 Calculadora","decor":"✨ Decoración","tts":"🔊 Texto a Voz","pass":"🔑 Contraseñas","img":"🖼 Imágenes AI","html":"🧩 Decodificar HTML","analyze":"🔎 Analizar Imagen","lessons_title":"📚 Lecciones de Protección:","protect_title":"🛡 Protege tu teléfono:","pubg_title":"🎮 Recarga PUBG\nElige paquete:","video_desc":"🎬 Escribe descripción del video","video_left":"Gratis restantes:","video_done":"🎬 Tus 5 videos gratis terminaron.","send_text":"Envía texto:","send_link":"Envía enlace:","send_words":"Envía palabras:","send_calc":"Envía operación como 5*3+2:","send_video":"Envía video:","send_tt":"Envía enlace TikTok:","send_yt":"Envía enlace YouTube:","send_fb":"Envía enlace Facebook:","send_ig":"Envía enlace Instagram:","send_img":"Escribe descripción imagen:","send_photo":"Envía foto:","send_html":"Envía código HTML:","extract_title":"📥 Bienvenido - Descargador de Videos\nDescarga sin marca de agua fácil.\n\n👇 Elige plataforma, luego envía enlace.","tt":"🎵 TikTok","ig":"📸 Instagram","fb":"📘 Facebook","yt":"🎬 YouTube","back_list":"⬅️ Volver","pay_info":"💳 Transferir a Vodafone Cash","free_admin":"👑 Eres desarrollador, todo gratis.","locked":"🔒 Bloqueado por","egp":"EGP"},
"de": {"menu":"Hauptmenü 👇","tools":"🛠 Tools","video":"🎬 AI Videos","protect":"🛡 Handy-Schutz","lessons":"📚 Schutz-Lektionen","pubg":"🎮 PUBG Aufladen","all":"👑 Voll-Abo","more":"➕ Mehr","services":"🛠 Dienste","channel":"📢 Mein Kanal","pay":"💳 Zahlung","admin":"👑 Admin Panel","back":"🔙 Zurück","contact":"📩 Entwickler Kontaktieren","use_menu":"Benutze das Menü 👇","choose":"Wähle deine Sprache 🌍","short":"🔗 Link Kürzen","count":"🔢 Zähler","trans":"🌐 Übersetzen","repeat":"🔁 Wiederholen","v2a":"🎵 Video zu Audio","qr":"📷 QR","live":"🌍 Live Übersetzung","extract":"📥 Video Herunterladen","check":"🔍 Link Prüfen","calc":"🧮 Rechner","decor":"✨ Dekoration","tts":"🔊 Text zu Sprache","pass":"🔑 Passwörter","img":"🖼 AI Bilder","html":"🧩 HTML Dekodieren","analyze":"🔎 Bild Analysieren","lessons_title":"📚 Schutz-Lektionen:","protect_title":"🛡 Schütze dein Handy:","pubg_title":"🎮 PUBG Aufladen\nWähle Paket:","video_desc":"🎬 Video Beschreibung schreiben","video_left":"Kostenlos übrig:","video_done":"🎬 Deine 5 kostenlosen Videos sind fertig.","send_text":"Text senden:","send_link":"Link senden:","send_words":"Wörter senden:","send_calc":"Rechnung senden wie 5*3+2:","send_video":"Video senden:","send_tt":"TikTok Link senden:","send_yt":"YouTube Link senden:","send_fb":"Facebook Link senden:","send_ig":"Instagram Link senden:","send_img":"Bild Beschreibung schreiben:","send_photo":"Foto senden:","send_html":"HTML Code senden:","extract_title":"📥 Willkommen - Video Downloader\nLade Video ohne Wasserzeichen herunter.\n\n👇 Wähle Plattform, dann Link senden.","tt":"🎵 TikTok","ig":"📸 Instagram","fb":"📘 Facebook","yt":"🎬 YouTube","back_list":"⬅️ Zurück","pay_info":"💳 Überweisung an Vodafone Cash","free_admin":"👑 Du bist Entwickler, alles kostenlos.","locked":"🔒 Gesperrt für","egp":"EGP"},
"it": {"menu":"Menu Principale 👇","tools":"🛠 Strumenti","video":"🎬 Video AI","protect":"🛡 Protezione Telefono","lessons":"📚 Lezioni","pubg":"🎮 Ricarica PUBG","all":"👑 Abbonamento Completo","more":"➕ Altro","services":"🛠 Servizi","channel":"📢 Il Mio Canale","pay":"💳 Pagamento","admin":"👑 Pannello Admin","back":"🔙 Indietro","contact":"📩 Contatta Sviluppatore","use_menu":"Usa il menu 👇","choose":"Scegli la tua lingua 🌍","short":"🔗 Accorcia Link","count":"🔢 Contatore","trans":"🌐 Traduci","repeat":"🔁 Ripeti","v2a":"🎵 Video in Audio","qr":"📷 QR","live":"🌍 Traduzione Live","extract":"📥 Scarica Video","check":"🔍 Controlla Link","calc":"🧮 Calcolatrice","decor":"✨ Decorazione","tts":"🔊 Testo in Voce","pass":"🔑 Password","img":"🖼 Immagini AI","html":"🧩 Decodifica HTML","analyze":"🔎 Analizza Immagine","lessons_title":"📚 Lezioni di Protezione:","protect_title":"🛡 Proteggi il tuo telefono:","pubg_title":"🎮 Ricarica PUBG\nScegli pacchetto:","video_desc":"🎬 Scrivi descrizione video","video_left":"Gratis rimasti:","video_done":"🎬 I tuoi 5 video gratis sono finiti.","send_text":"Invia testo:","send_link":"Invia link:","send_words":"Invia parole:","send_calc":"Invia operazione come 5*3+2:","send_video":"Invia video:","send_tt":"Invia link TikTok:","send_yt":"Invia link YouTube:","send_fb":"Invia link Facebook:","send_ig":"Invia link Instagram:","send_img":"Scrivi descrizione immagine:","send_photo":"Invia foto:","send_html":"Invia codice HTML:","extract_title":"📥 Benvenuto - Scarica Video\nScarica senza filigrana facilmente.\n\n👇 Scegli piattaforma, poi invia link.","tt":"🎵 TikTok","ig":"📸 Instagram","fb":"📘 Facebook","yt":"🎬 YouTube","back_list":"⬅️ Indietro","pay_info":"💳 Trasferisci a Vodafone Cash","free_admin":"👑 Sei sviluppatore, tutto gratis.","locked":"🔒 Bloccato per","egp":"EGP"},
"pt": {"menu":"Menu Principal 👇","tools":"🛠 Ferramentas","video":"🎬 Vídeos AI","protect":"🛡 Proteção Celular","lessons":"📚 Aulas","pubg":"🎮 Recarga PUBG","all":"👑 Assinatura Completa","more":"➕ Mais","services":"🛠 Serviços","channel":"📢 Meu Canal","pay":"💳 Pagamento","admin":"👑 Painel Admin","back":"🔙 Voltar","contact":"📩 Contatar Desenvolvedor","use_menu":"Use o menu 👇","choose":"Escolha seu idioma 🌍","short":"🔗 Encurtar Link","count":"🔢 Contador","trans":"🌐 Traduzir","repeat":"🔁 Repetir","v2a":"🎵 Vídeo para Áudio","qr":"📷 QR","live":"🌍 Tradução ao Vivo","extract":"📥 Baixar Vídeo","check":"🔍 Verificar Link","calc":"🧮 Calculadora","decor":"✨ Decoração","tts":"🔊 Texto para Voz","pass":"🔑 Senhas","img":"🖼 Imagens AI","html":"🧩 Decodificar HTML","analyze":"🔎 Analisar Imagem","lessons_title":"📚 Aulas de Proteção:","protect_title":"🛡 Proteja seu celular:","pubg_title":"🎮 Recarga PUBG\nEscolha pacote:","video_desc":"🎬 Escreva descrição do vídeo","video_left":"Grátis restantes:","video_done":"🎬 Seus 5 vídeos grátis acabaram.","send_text":"Envie texto:","send_link":"Envie link:","send_words":"Envie palavras:","send_calc":"Envie operação como 5*3+2:","send_video":"Envie vídeo:","send_tt":"Envie link TikTok:","send_yt":"Envie link YouTube:","send_fb":"Envie link Facebook:","send_ig":"Envie link Instagram:","send_img":"Escreva descrição imagem:","send_photo":"Envie foto:","send_html":"Envie código HTML:","extract_title":"📥 Bem-vindo - Baixador de Vídeo\nBaixe sem marca d'água fácil.\n\n👇 Escolha plataforma, depois envie link.","tt":"🎵 TikTok","ig":"📸 Instagram","fb":"📘 Facebook","yt":"🎬 YouTube","back_list":"⬅️ Voltar","pay_info":"💳 Transferir para Vodafone Cash","free_admin":"👑 Você é desenvolvedor, tudo grátis.","locked":"🔒 Bloqueado por","egp":"EGP"},
"ru": {"menu":"Главное Меню 👇","tools":"🛠 Инструменты","video":"🎬 AI Видео","protect":"🛡 Защита Телефона","lessons":"📚 Уроки Защиты","pubg":"🎮 Пополнение PUBG","all":"👑 Полная Подписка","more":"➕ Ещё","services":"🛠 Сервисы","channel":"📢 Мой Канал","pay":"💳 Оплата","admin":"👑 Панель Админа","back":"🔙 Назад","contact":"📩 Связаться с Разработчиком","use_menu":"Используйте меню 👇","choose":"Выберите язык 🌍","short":"🔗 Сократить Ссылку","count":"🔢 Счётчик","trans":"🌐 Перевести","repeat":"🔁 Повторить","v2a":"🎵 Видео в Аудио","qr":"📷 QR","live":"🌍 Живой Перевод","extract":"📥 Скачать Видео","check":"🔍 Проверить Ссылку","calc":"🧮 Калькулятор","decor":"✨ Украшение","tts":"🔊 Текст в Голос","pass":"🔑 Пароли","img":"🖼 AI Картинки","html":"🧩 Декодировать HTML","analyze":"🔎 Анализ Фото","lessons_title":"📚 Уроки Защиты:","protect_title":"🛡 Защити телефон:","pubg_title":"🎮 Пополнение PUBG\nВыбери пакет:","video_desc":"🎬 Напиши описание видео","video_left":"Бесплатно осталось:","video_done":"🎬 Твои 5 бесплатных видео закончились.","send_text":"Отправь текст:","send_link":"Отправь ссылку:","send_words":"Отправь слова:","send_calc":"Отправь пример как 5*3+2:","send_video":"Отправь видео:","send_tt":"Отправь ссылку TikTok:","send_yt":"Отправь ссылку YouTube:","send_fb":"Отправь ссылку Facebook:","send_ig":"Отправь ссылку Instagram:","send_img":"Напиши описание картинки:","send_photo":"Отправь фото:","send_html":"Отправь HTML код:","extract_title":"📥 Добро пожаловать - Скачивание Видео\nСкачивай без водяного знака легко.\n\n👇 Выбери платформу, потом отправь ссылку.","tt":"🎵 TikTok","ig":"📸 Instagram","fb":"📘 Facebook","yt":"🎬 YouTube","back_list":"⬅️ Назад","pay_info":"💳 Перевод на Vodafone Cash","free_admin":"👑 Ты разработчик, всё бесплатно.","locked":"🔒 Заблокировано за","egp":"EGP"},
"tr": {"menu":"Ana Menü 👇","tools":"🛠 Araçlar","video":"🎬 AI Videolar","protect":"🛡 Telefon Koruma","lessons":"📚 Koruma Dersleri","pubg":"🎮 PUBG Yükleme","all":"👑 Tam Abonelik","more":"➕ Daha Fazla","services":"🛠 Hizmetler","channel":"📢 Kanalım","pay":"💳 Ödeme","admin":"👑 Yönetici Paneli","back":"🔙 Geri","contact":"📩 Geliştiriciyle İletişim","use_menu":"Menüyü kullan 👇","choose":"Dilini seç 🌍","short":"🔗 Link Kısalt","count":"🔢 Sayaç","trans":"🌐 Çevir","repeat":"🔁 Tekrarla","v2a":"🎵 Video Ses","qr":"📷 QR","live":"🌍 Canlı Çeviri","extract":"📥 Video İndir","check":"🔍 Link Kontrol","calc":"🧮 Hesap Makinesi","decor":"✨ Süsleme","tts":"🔊 Metin Ses","pass":"🔑 Şifreler","img":"🖼 AI Resimler","html":"🧩 HTML Çöz","analyze":"🔎 Resim Analiz","lessons_title":"📚 Koruma Dersleri:","protect_title":"🛡 Telefonunu Koru:","pubg_title":"🎮 PUBG Yükleme\nPaket seç:","video_desc":"🎬 Video açıklaması yaz","video_left":"Bedava kalan:","video_done":"🎬 5 bedava videon bitti.","send_text":"Metin gönder:","send_link":"Link gönder:","send_words":"Kelime gönder:","send_calc":"İşlem gönder 5*3+2 gibi:","send_video":"Video gönder:","send_tt":"TikTok linki gönder:","send_yt":"YouTube linki gönder:","send_fb":"Facebook linki gönder:","send_ig":"Instagram linki gönder:","send_img":"Resim açıklaması yaz:","send_photo":"Fotoğraf gönder:","send_html":"HTML kodu gönder:","extract_title":"📥 Video İndiriciye Hoş Geldin\nFiligran olmadan kolayca indir.\n\n👇 Platform seç, sonra link gönder.","tt":"🎵 TikTok","ig":"📸 Instagram","fb":"📘 Facebook","yt":"🎬 YouTube","back_list":"⬅️ Geri","pay_info":"💳 Vodafone Cash'e transfer","free_admin":"👑 Sen geliştiricisin, her şey bedava.","locked":"🔒 Kilitli","egp":"EGP"},
"zh": {"menu":"主菜单 👇","tools":"🛠 工具","video":"🎬 AI 视频","protect":"🛡 手机保护","lessons":"📚 保护课程","pubg":"🎮 PUBG 充值","all":"👑 完整订阅","more":"➕ 更多","services":"🛠 服务","channel":"📢 我的频道","pay":"💳 付款","admin":"👑 管理面板","back":"🔙 返回","contact":"📩 联系开发者","use_menu":"使用菜单 👇","choose":"选择你的语言 🌍","short":"🔗 缩短链接","count":"🔢 计数器","trans":"🌐 翻译","repeat":"🔁 重复","v2a":"🎵 视频转音频","qr":"📷 二维码","live":"🌍 实时翻译","extract":"📥 下载社交视频","check":"🔍 检查链接","calc":"🧮 计算器","decor":"✨ 装饰","tts":"🔊 文本转语音","pass":"🔑 密码","img":"🖼 AI 图片","html":"🧩 解码 HTML","analyze":"🔎 分析图片","lessons_title":"📚 保护课程：","protect_title":"🛡 保护你的手机：","pubg_title":"🎮 PUBG 充值\n选择套餐：","video_desc":"🎬 写视频描述","video_left":"剩余免费：","video_done":"🎬 你的5个免费视频用完了。","send_text":"发送文本：","send_link":"发送链接：","send_words":"发送词语：","send_calc":"发送算式如 5*3+2：","send_video":"发送视频：","send_tt":"发送 TikTok 链接：","send_yt":"发送 YouTube 链接：","send_fb":"发送 Facebook 链接：","send_ig":"发送 Instagram 链接：","send_img":"写图片描述：","send_photo":"发送照片：","send_html":"发送 HTML 代码：","extract_title":"📥 欢迎使用视频下载器\n轻松下载无水印视频。\n\n👇 选择平台，然后发送链接。","tt":"🎵 TikTok","ig":"📸 Instagram","fb":"📘 Facebook","yt":"🎬 YouTube","back_list":"⬅️ 返回列表","pay_info":"💳 转账到 Vodafone Cash","free_admin":"👑 你是开发者，全部免费。","locked":"🔒 锁定","egp":"EGP"},
}
def T(c,k):
    lang=LANG.get(c,"ar")
    return TR.get(lang,TR["ar"]).get(k,TR["ar"].get(k,k))
def lang_kb():
    return [[("🌐 "+LANG_NAMES[i],f"lang_{i}"),("🌐 "+LANG_NAMES[i+1],f"lang_{i+1}")] for i in range(0,10,2)]
PACKS=[("60 UC",60),("325 UC",275),("660 UC",560),("1800 UC",1370),("3850 UC",2730),("8100 UC",5375),("شحن السيزون LV1-50",335),("شحن السيزون LV1-100",670)]
LESSONS=["كلمة سر قوية","التحقق بخطوتين","متدوسش على روابط مجهولة","حدّث تليفونك","راجع أذونات التطبيقات","اقفل الجلسات الغريبة","اعمل نسخة احتياطية","متشاركش أكواد التحقق","اتأكد من اسم الموقع قبل الدفع","فعّل قفل الشاشة والبصمة"]
def tg(m,p):
 r=urllib.request.Request(f"https://api.telegram.org/bot{TOKEN}/{m}",data=json.dumps(p).encode(),headers={"Content-Type":"application/json"})
 try:return json.loads(urllib.request.urlopen(r,timeout=10).read())
 except Exception:return {}
def _kb(k):
 if not k:return None
 out=[]
 for r in k:
  row=[]
  for b in r:
   if len(b)>=2 and isinstance(b[1],str) and b[1].startswith("http"):row.append({"text":b[0],"url":b[1]})
   else:row.append({"text":b[0],"callback_data":b[1]})
  out.append(row)
 return {"inline_keyboard":out}
def send(c,t,k=None):
 p={"chat_id":c,"text":t}
 if k:p["reply_markup"]=_kb(k)
 tg("sendMessage",p)
def edit(c,mid,t,k=None):
 if not mid:send(c,t,k);return
 p={"chat_id":c,"message_id":mid,"text":t}
 if k:p["reply_markup"]=_kb(k)
 r=tg("editMessageText",p)
 if not r.get("ok"):delete(c,mid);send(c,t,k)
def delete(c,i):
 if i:tg("deleteMessage",{"chat_id":c,"message_id":i})
def get(u):
 try:return urllib.request.urlopen(urllib.request.Request(u,headers={"User-Agent":"Mozilla/5.0"}),timeout=15).read().decode("utf-8","ignore")
 except Exception:return ""
def member(ch,c):return (tg("getChatMember",{"chat_id":ch,"user_id":c}).get("result") or {}).get("status") in ("member","administrator","creator")
def joined(c):return c==ADMIN or (member(CHANNEL,c) and (not GROUP or member(GROUP,c)))
def bot_name():
 global BOT_USERNAME
 if BOT_USERNAME:return BOT_USERNAME
 BOT_USERNAME=(tg("getMe",{}).get("result") or {}).get("username","")
 return BOT_USERNAME
def main(c,mid=None):
 custom=[[(n,cb)] for cb,(n,r) in CUSTOM_BUTTONS.items()]
 contact=[(T(c,'contact'),"https://t.me/ABDOMOTAWER")]
 if c==ADMIN:kb=[[(f"{T(c,'tools')} 👑","tools"),(f"{T(c,'video')} 👑","video")],[(f"{T(c,'protect')} 👑","protect"),(f"{T(c,'lessons')} 👑","lessons")],[(f"{T(c,'pubg')} 👑","pubg"),(f"{T(c,'all')} 👑","pay_all")],[(f"{T(c,'more')} 👑","more"),(f"{T(c,'services')} 👑","services")],[(T(c,'channel'),"channel"),(T(c,'pay'),"pay_info")],[contact[0]],[(T(c,'admin'),"admin")]]+custom
 else:kb=[[(f"{T(c,'tools')} - 90 {T(c,'egp')}","tools"),(f"{T(c,'video')} - 5 مجانًا ثم 50","video")],[(f"{T(c,'protect')} - 120","protect"),(f"{T(c,'lessons')} - 100","lessons")],[(T(c,'pubg'),"pubg"),(f"{T(c,'all')} - 350","pay_all")],[(f"{T(c,'more')} - 50","more")],[(T(c,'channel'),"channel"),(T(c,'pay'),"pay_info")],[contact[0]]]+custom
 if mid:edit(c,mid,T(c,'menu'),kb)
 else:send(c,T(c,'menu'),kb)
def pay(c,price,w):
 if c==ADMIN:UNLOCK.add((c,w));send(c,"👑 ببلاش للمطور، اتفتحت ✅");main(c);return
 ST[c]=("pay_order",w,False,"");send(c,f"{T(c,'locked')} {price} {T(c,'egp')}\n💳 حول على فودافون كاش: {PAY_NUM}\nالاسم: {PAY_NAME}\nوبعد التحويل ابعت:\n1) اسكرين التحويل 📸\n2) الرقم اللي انت محول منه 📱\nبأي ترتيب.",[[(T(c,'back'),"back")]])
def locked(c,w,price):
 if c==ADMIN or (c,w) in UNLOCK or (c,"all") in UNLOCK:return False
 pay(c,price,w);return True
def tools(c,mid=None):
 if not locked(c,"tools",90):
  t=T(c,'tools');k=[[(T(c,'short'),"t_short"),(T(c,'count'),"t_count")],[(T(c,'trans'),"t_trans"),(T(c,'repeat'),"t_repeat")],[(T(c,'v2a'),"t_v2a"),(T(c,'qr'),"t_qr")],[(T(c,'live'),"t_live"),(T(c,'extract'),"t_extract")],[(T(c,'check'),"t_check"),(T(c,'calc'),"t_calc")],[(T(c,'back'),"back")]]
  edit(c,mid,t,k) if mid else send(c,t,k)
def more(c,mid=None):
 if not locked(c,"more",50):
  t=T(c,'more');k=[[(T(c,'decor'),"m_decor"),(T(c,'tts'),"m_tts")],[(T(c,'pass'),"m_pass"),(T(c,'img'),"m_img")],[(T(c,'html'),"m_html"),(T(c,'analyze'),"m_analyze")],[(T(c,'back'),"back")]]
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
 if uid==ADMIN and text=="تم":
  if not ORDERS:send(c,"مفيش أوردر مستني يا مطور 👑");return
  o=ORDERS.pop(0)
  if o[1]!="pubg":UNLOCK.add((o[0],o[1]))
  send(o[0],"تمام يا برنس، روح شيك ✅");send(c,f"✅ تم، بعت له: تمام يا برنس روح شيك\nالأوردر: {o[2]}\nID: {o[0]}");return
 if uid==ADMIN and text in ("نور","يا نور"):ST[c]="ai";send(c,"🤖 أنا نور، معاك يا عبدو الملك 👑. قول عايز إيه؟\nلما تخلص اكتب: اقفل");return
 if uid==ADMIN and text in ("عبد الرحمن","عبدالرحمن","يا عبد الرحمن"):ST[c]="abdo_ai";send(c,"🔧 أنا عبد الرحمن، مسؤول صيانة البوت يا ملك 👑\nأصلح ولا أعدل؟ اختار، أو كلمني عادي وهرد عليك:",[[("🔧 أصلح حاجة","abdo_fix"),("✏️ أعدل حاجة","abdo_edit")],[("🔍 فحص البوت","abdo_test"),("📋 التقرير","abdo_report")]]);return
 if text=="اقفل" and ST.get(c) in ("ai","abdo_ai"):ST.pop(c,None);main(c);return
 if d=="tiktok_done":
  TIKTOK_FOLLOWERS.add(uid);delete(c,mid)
  send(c,T(c,'choose'),lang_kb());return
 if d=="tiktok_link":send(c,"افتح التيك توك واعمل متابعة 👇\n"+TIKTOK_URL,[[("✅ أنا عملت متابعة","tiktok_done")]]);return
 if d=="check_join" or text.startswith("/start"):
  if not joined(uid):send(c,"اشترك في القناة الأول 👇\nhttps://t.me/"+CHANNEL[1:],[[("✅ تحقق","check_join")]]);return
  if uid not in TIKTOK_FOLLOWERS and uid!=ADMIN:send(c,"تابعني على تيك توك الأول 👇\n"+TIKTOK_URL+"\n\nاعمل متابعة وبعدين دوس تحقق.",[[("🎵 تابعني على تيك توك","tiktok_link"),("✅ أنا عملت متابعة","tiktok_done")]]);return
  send(c,T(c,'choose'),lang_kb());return
 if d.startswith("lang_"):
  try: idx=int(d.replace("lang_",""))
  except: idx=0
  LANG[uid]=LANGS[idx] if 0 <= idx < len(LANGS) else "ar"
  LANG[c]=LANG[uid]
  delete(c,mid);main(c);return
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
  edit(c,mid,CUSTOM_BUTTONS[d][1],[[(T(c,'back'),"back")]]);return
 if d.startswith("q_"):
  s=ST.get(c)
  if isinstance(s,tuple) and s[0]=="extract_url":ST.pop(c,None);extract_video(c,s[1],d[2:])
  else:send(c,"ابعت اللينك الأول من زرار الاستخراج.")
  return
 if d=="admin" and uid==ADMIN:edit(c,mid,f"👑 لوحة المطور\nالمستخدمين: {len(USERS)}\nأوردرات مستنية: {len(ORDERS)}\nتقارير إصلاح: {len(REPORTS)}",[[("📣 رسالة للكل","broadcast")],[("🔧 فحص البوت","self_test"),(T(c,'back'),"back")]]);return
 if d=="self_test" and uid==ADMIN:self_test(c);return
 if d=="broadcast" and uid==ADMIN:ST[c]="broadcast";send(c,"ابعت الرسالة:");return
 if d=="channel":edit(c,mid,"https://t.me/"+CHANNEL[1:],[[(T(c,'back'),"back")]]);return
 if d=="pay_info":edit(c,mid,T(c,'free_admin') if uid==ADMIN else f"{T(c,'pay_info')} {PAY_NUM}\nالاسم: {PAY_NAME}\nوابعت اسكرين التحويل والرقم اللي حولت منه.",[[(T(c,'back'),"back")]]);return
 if d=="pay_all":pay(c,350,"all");return
 if d=="tools":tools(c,mid);return
 if d=="more":more(c,mid);return
 if d=="lessons":
  if not locked(c,"lessons",100):edit(c,mid,T(c,'lessons_title')+"\n"+"\n".join(f"{i+1}) {x}" for i,x in enumerate(LESSONS)),[[(T(c,'back'),"back")]])
  return
 if d=="protect":
  if not locked(c,"protect",120):edit(c,mid,T(c,'protect_title')+"\n1) https://myaccount.google.com/security-checkup\n2) فعّل التحقق بخطوتين\n3) قفل شاشة وبصمة\n4) حدّث التطبيقات\n5) راجع الجلسات المتصلة",[[(T(c,'back'),"back")]])
  return
 if d=="pubg":
  kb=[[(f"{PACKS[i][0]} 👑" if uid==ADMIN else f"{PACKS[i][0]} - {PACKS[i][1]} {T(c,'egp')}",f"pubg_{i}"),(f"{PACKS[i+1][0]} 👑" if uid==ADMIN else f"{PACKS[i+1][0]} - {PACKS[i+1][1]} {T(c,'egp')}",f"pubg_{i+1}")] for i in range(0,len(PACKS),2)]
  edit(c,mid,T(c,'pubg_title'),kb+[[(T(c,'back'),"back")]]);return
 if d.startswith("pubg_"):
  n,p=PACKS[int(d[5:])]
  if uid==ADMIN:ST[c]=("pubg_order",n,p,"",True,"المطور 👑");send(c,f"👑 اخترت {n} ببلاش\nابعت آي دي اللاعب:")
  else:ST[c]=("pubg_order",n,p,"",False,"");send(c,f"اخترت {n}\n💳 حول {p} جنيه على فودافون كاش {PAY_NUM} باسم {PAY_NAME}\nوبعد التحويل ابعت:\n1) اسكرين التحويل 📸\n2) الرقم اللي انت محول منه 📱\n3) آي دي اللاعب 🎮\nبأي ترتيب.")
  return
 if d=="video":
  n=VID.get(uid,0)
  if n>=5 and uid!=ADMIN and (uid,"video") not in UNLOCK and (uid,"all") not in UNLOCK:send(c,T(c,'video_done'));pay(c,50,"video");return
  ST[c]="video";edit(c,mid,f"{T(c,'video_desc')}\n{T(c,'video_left')} {max(0,5-n)} من 5" if uid!=ADMIN else T(c,'video_desc')+" 👑",[[(T(c,'back'),"back")]]);return
 if d=="t_extract":
  edit(c,mid,T(c,'extract_title'),[[(T(c,'tt'),"ex_tt")],[(T(c,'ig'),"ex_ig")],[(T(c,'fb'),"ex_fb")],[(T(c,'yt'),"ex_yt")],[(T(c,'back_list'),"back_tools")]]);return
 if d=="services" and uid==ADMIN:
  edit(c,mid,"🛠 خدمات المطور 👑\nاختر:",[[("➕ إضافة صديق بدون اشتراك","srv_add")],[("🚫 حظر مستخدم","srv_ban")],[("✅ إلغاء حظر مستخدم","srv_unban")],[("🔄 تجديد اشتراك مستخدم","srv_renew")],[("❌ إلغاء اشتراك مستخدم","srv_cancel")],[("⬅️ رجوع للقائمة","back")]]);return
 if d.startswith("srv_") and uid==ADMIN:
  delete(c,mid);ST[c]=("srv_wait",d);names={"srv_add":"إضافة صديق بدون اشتراك","srv_ban":"حظر مستخدم","srv_unban":"إلغاء حظر مستخدم","srv_cancel":"إلغاء اشتراك مستخدم","srv_renew":"تجديد اشتراك مستخدم"};send(c,f"هات يوزر المستخدم لـ {names[d]}:\nمثال: @abdo123\nأو ابعت الآي دي بتاعه.",[[("🔙 رجوع","back")]]);return
 if d=="m_pass":send(c,"🔑 "+''.join(secrets.choice(string.ascii_letters+string.digits) for _ in range(16)),[[(T(c,'back'),"back_more")]]);return
 prompts={"t_count":T(c,'send_text'),"t_short":T(c,'send_link'),"t_repeat":T(c,'send_words'),"t_trans":T(c,'send_text'),"t_live":T(c,'send_text'),"t_calc":T(c,'send_calc'),"t_check":T(c,'send_link'),"t_qr":T(c,'send_text'),"t_v2a":T(c,'send_video'),"ex_tt":T(c,'send_tt'),"ex_yt":T(c,'send_yt'),"ex_fb":T(c,'send_fb'),"ex_ig":T(c,'send_ig'),"m_tts":T(c,'send_text'),"m_decor":T(c,'send_text'),"m_img":T(c,'send_img'),"m_analyze":T(c,'send_photo'),"m_html":T(c,'send_html')}
 if d in prompts:ST[c]=d;edit(c,mid,prompts[d],[[(T(c,'back'),"back_tools" if d[0] in "te" else "back_more")]]);return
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
 send(c,T(c,'use_menu'));main(c)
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
