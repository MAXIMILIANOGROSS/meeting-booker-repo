# Contenido del README de Booker Brody en 7 idiomas. Las secciones largas (configuración, privacidad, problemas, pruebas, límites)
# salen del README original en español (docs/readme-base/es-original.md) y de sus traducciones en readme_i18n_full.py.
import os, re, sys
sys.path.insert(0, os.path.dirname(os.path.abspath(__file__)))
import readme_i18n_full as F

A = "docs/assets/"; SH = A + "shots/"


def _body(l):
    if l == "es":
        s = open(os.path.join(os.path.dirname(os.path.abspath(__file__)), "..", "docs/readme-base/es-original.md"), encoding="utf-8").read()
        s = s[s.index("## "):]
    else:
        t, c = F.TT[l]
        s = F.T[l].replace("{TESTS}", F.TESTS.replace("{t}", t).replace("{c}", c)).replace("{INSTALL}", F.INSTALL).replace("{UNIV}", "").replace("{SCENES}", "").replace("{MASCOT}", "").replace("{LI}", F.LI)
        s = s[s.index("## "):]
    return [p.strip() for p in re.split(r"^## ", s, flags=re.M) if p.strip()]


def _extra(l):
    p = _body(l)  # 0 qué hace · 1 instalación · 2 configuración · 3 privacidad · 4 problemas · 5 pruebas · 6 universo · 7 diseño · 8 límites · 9 licencia
    head, rest = p[0].split("\n", 1)
    out = [f"### 📋 {head}\n\n{rest.strip()}"]
    icons = {2: "⚙️", 3: "🔒", 4: "🧯", 5: "🧪", 8: "⚠️"}
    for i in (2, 3, 4, 5, 8):
        h, b = p[i].split("\n", 1)
        out.append(f"<details>\n<summary><b>{icons[i]} {h}</b></summary>\n\n{b.strip()}\n\n</details>")
    return out


B = [("https://github.com/maximiliano-olmos-developer/meeting-booker-repo/releases/latest", "Mac · Windows", "0D96F6", "apple"), ("https://github.com/maximiliano-olmos-developer/meeting-booker-repo", "GitHub", "181717", "github"), ("https://freehire.me", "freehire.me", "2BFF88", None), ("https://ollama.com", "Ollama", "000000", "ollama")]
LIC = {"es": "Licencia MIT. Creado por {me}.", "en": "MIT License. Created by {me}.", "de": "MIT-Lizenz. Erstellt von {me}.", "pt": "Licença MIT. Criado por {me}.",
       "zh": "MIT 许可。由 {me} 创建。", "pl": "Licencja MIT. Stworzone przez {me}.", "ru": "Лицензия MIT. Создано {me}."}
CMD = "git clone https://github.com/maximiliano-olmos-developer/meeting-booker-repo.git\ncd meeting-booker-repo\nnpm install\ncp .env.example .env\nollama pull qwen2.5:7b\nnpm start          # http://localhost:3000"
SPEC = dict(main="es", ui="docs/assets/ui", title=["BOOKER", "BRODY"], private=False, org="Island Crew",
 imgs=[A + "hero-paisaje.jpg", SH + "leads.jpg", SH + "cv.jpg", A + "hero-marte.jpg", SH + "approve.jpg"],
 gallery=[SH + "leads.jpg", SH + "approve.jpg", SH + "replies.jpg", SH + "meets.jpg", SH + "cv.jpg", SH + "ajustes.jpg", A + "hero-booker.png", "public/assets/booker-brody/mascot/booker-celebrando-360.webp"],
 badges=B, stat_vals=["6", "9", "30", "127.0.0.1"], foot_img="public/assets/booker-brody/mascot/booker-principal-512.webp", foot_w=120, cmd=CMD, anim=A + "booker-brody.webp",
 stack=[("Node.js", "22 LTS", "339933", "nodedotjs"), ("Ollama", "qwen2.5:7b", "000000", "ollama"), ("PDFKit", "CV PDF", "E34F26", None), ("Mammoth", "DOCX", "2B579A", None), ("Nodemailer", "SMTP", "0F9DCE", None), ("jsdom", "tests", "F7DF1E", None), ("GitHub Actions", "CI", "2088FF", "githubactions")],
 t={})

TX = {
 "es": dict(k="EMPLEO · LEADS · CV A MEDIDA · REUNIONES", s="encuentra empresas, escribe, crea tu CV y agenda", c=["LOCAL Y PRIVADO", "IA GRATIS", "TÚ APRUEBAS"],
   tag="Encuentra empresas que contratan, redacta el mensaje, crea un CV a medida de cada oferta y agenda la reunión. Tú apruebas y envías. Funciona en tu ordenador.",
   what="**Booker Brody** es tu asistente de búsqueda de trabajo y clientes, con la mascota Booker guiándote paso a paso. Busca empresas con ofertas recientes, puntúa cuánto encajas, redacta el mensaje, clasifica las respuestas, lleva tu agenda de reuniones y crea un **CV a medida de cada oferta**, con comprobación ATS y PDF. Todo corre en **tu ordenador**: tus datos no salen de tu carpeta y nada se envía sin que tú lo apruebes. Novedades: foto en el CV, CV en español, inglés o alemán, pestaña **Ajustes** con el estado de Ollama, botón «Encender IA», clave de la IA en la nube y correo SMTP, y arranque con un solo clic (`iniciar-booker-brody.sh`).",
   stats=["PESTAÑAS DE TRABAJO", "PASOS GUIADOS", "MEJORES LEADS", "SOLO EN LOCAL"],
   ticker=["BUSCA EMPRESAS QUE CONTRATAN", "PUNTÚA EL ENCAJE", "REDACTA EL MENSAJE", "CV A MEDIDA CON ATS", "AGENDA REUNIONES", "TÚ APRUEBAS Y ENVÍAS"],
   pipe=(["LEADS", "APROBAR", "RESPUESTAS", "REUNIONES", "MI CV"], ["freehire.me", "encaje + mensaje", "intención", "agenda semanal", "PDF + correo"]),
   cards=[("chart", "LEADS CON FILTROS", "Ofertas recientes por palabras clave, región, nivel y días, también en automático."), ("text", "MENSAJE REDACTADO", "La IA puntúa el encaje y escribe el mensaje; tú lo revisas, copias y envías."),
          ("book", "CV A MEDIDA", "Desde tu perfil y cualquier oferta: requisitos cubiertos, palabras clave ATS y PDF."), ("shield", "PRIVADO DE VERDAD", "Solo escucha en 127.0.0.1, bloquea webs ajenas y guarda tus datos en tu carpeta.")],
   mer=["🔎 Leads", "🤖 Encaje + mensaje", "👤 Tú apruebas", "💬 Respuestas", "📅 Reunión", "📄 CV a medida"],
   gal=["1 · Leads: carrusel de 9 pasos", "2 · Aprobar: borradores listos", "3 · Respuestas: la IA lee la intención", "4 · Reuniones: agenda semanal", "5 · Mi CV: perfil, oferta, CV y envío", "6 · Ajustes: motores de IA y correo", "Booker, la mascota", "Booker, la mascota"],
   steps=["Instala [Node.js 22 (LTS)](https://nodejs.org) (mínimo 20.16).", "Instala [Ollama](https://ollama.com) y descarga el modelo con <code>ollama pull qwen2.5:7b</code> (gratis y local).", "Clona el repositorio, ejecuta <code>npm install</code> y copia <code>.env.example</code> a <code>.env</code>.", "Arranca con <code>npm start</code> y abre <code>http://localhost:3000</code>; para desarrollar, <code>npm run dev</code>."]),
 "en": dict(k="JOBS · LEADS · TAILORED CV · MEETINGS", s="find companies, write, build your CV and book", c=["LOCAL & PRIVATE", "FREE AI", "YOU APPROVE"],
   tag="Find companies that are hiring, draft the message, build a CV tailored to each job offer and book the meeting. You approve and send. It runs on your computer.",
   what="**Booker Brody** is your job and client search assistant, with Booker the mascot guiding you step by step. It finds companies with recent job offers, scores how well you fit, drafts the message, classifies replies, keeps your meeting agenda and builds a **CV tailored to each offer**, with an ATS check and PDF. Everything runs on **your computer**: your data never leaves your folder and nothing is sent without your approval. New: photo on the CV, CVs in Spanish, English or German, a **Settings** tab showing Ollama's status with a «Turn on AI» button, the cloud AI key and SMTP email, and one-click start (`iniciar-booker-brody.sh`).",
   stats=["WORK TABS", "GUIDED STEPS", "TOP LEADS", "LOCAL ONLY"],
   ticker=["FINDS COMPANIES THAT ARE HIRING", "SCORES THE FIT", "DRAFTS THE MESSAGE", "TAILORED CV WITH ATS", "BOOKS MEETINGS", "YOU APPROVE AND SEND"],
   pipe=(["LEADS", "APPROVE", "REPLIES", "MEETINGS", "MY CV"], ["freehire.me", "fit + message", "intent", "weekly agenda", "PDF + email"]),
   cards=[("chart", "FILTERED LEADS", "Recent offers by keyword, region, level and days, also on autopilot."), ("text", "DRAFTED MESSAGE", "The AI scores the fit and writes the message; you review, copy and send it."),
          ("book", "TAILORED CV", "From your profile and any offer: requirements met, ATS keywords and PDF."), ("shield", "TRULY PRIVATE", "Listens only on 127.0.0.1, blocks other sites and keeps your data in your folder.")],
   mer=["🔎 Leads", "🤖 Fit + message", "👤 You approve", "💬 Replies", "📅 Meeting", "📄 Tailored CV"],
   gal=["1 · Leads: 9-step carousel", "2 · Approve: drafts ready", "3 · Replies: the AI reads the intent", "4 · Meetings: weekly agenda", "5 · My CV: profile, offer, CV and sending", "6 · Settings: AI engines and email", "Booker, the mascot", "Booker, the mascot"],
   steps=["Install [Node.js 22 (LTS)](https://nodejs.org) (at least 20.16).", "Install [Ollama](https://ollama.com) and download the model with <code>ollama pull qwen2.5:7b</code> (free and local).", "Clone the repository, run <code>npm install</code> and copy <code>.env.example</code> to <code>.env</code>.", "Start with <code>npm start</code> and open <code>http://localhost:3000</code>; for development, <code>npm run dev</code>."]),
 "de": dict(k="JOBS · LEADS · MASSGESCHNEIDERTER LEBENSLAUF · TERMINE", s="Firmen finden, schreiben, Lebenslauf erstellen, Termin buchen", c=["LOKAL & PRIVAT", "KOSTENLOSE KI", "DU GIBST FREI"],
   tag="Findet Firmen, die einstellen, schreibt die Nachricht, erstellt einen auf jede Stelle zugeschnittenen Lebenslauf und plant das Treffen. Du gibst frei und sendest. Läuft auf deinem Computer.",
   what="**Booker Brody** ist dein Assistent für die Job- und Kundensuche, mit dem Maskottchen Booker, das dich Schritt für Schritt führt. Er findet Firmen mit aktuellen Stellen, bewertet deine Passung, entwirft die Nachricht, ordnet Antworten ein, führt deinen Terminkalender und erstellt einen **auf jede Stelle zugeschnittenen Lebenslauf** mit ATS-Prüfung und PDF. Alles läuft auf **deinem Computer**: deine Daten verlassen deinen Ordner nie, und nichts wird ohne deine Freigabe gesendet. Neu: Foto im Lebenslauf, Lebensläufe auf Spanisch, Englisch oder Deutsch, ein Tab **Einstellungen** mit Ollama-Status und Knopf „KI einschalten“, Schlüssel der Cloud-KI und SMTP-E-Mail sowie Start mit einem Klick (`iniciar-booker-brody.sh`).",
   stats=["ARBEITS-TABS", "GEFÜHRTE SCHRITTE", "TOP-LEADS", "NUR LOKAL"],
   ticker=["FINDET FIRMEN, DIE EINSTELLEN", "BEWERTET DIE PASSUNG", "ENTWIRFT DIE NACHRICHT", "LEBENSLAUF MIT ATS", "PLANT TERMINE", "DU GIBST FREI UND SENDEST"],
   pipe=(["LEADS", "FREIGEBEN", "ANTWORTEN", "TERMINE", "MEIN CV"], ["freehire.me", "Passung + Nachricht", "Absicht", "Wochenkalender", "PDF + E-Mail"]),
   cards=[("chart", "GEFILTERTE LEADS", "Aktuelle Stellen nach Stichwort, Region, Level und Tagen, auch automatisch."), ("text", "FERTIGE NACHRICHT", "Die KI bewertet die Passung und schreibt die Nachricht; du prüfst, kopierst und sendest."),
          ("book", "MASSGESCHNEIDERTER CV", "Aus deinem Profil und jedem Angebot: erfüllte Anforderungen, ATS-Stichwörter und PDF."), ("shield", "WIRKLICH PRIVAT", "Lauscht nur auf 127.0.0.1, blockt fremde Seiten und speichert deine Daten in deinem Ordner.")],
   mer=["🔎 Leads", "🤖 Passung + Nachricht", "👤 Du gibst frei", "💬 Antworten", "📅 Termin", "📄 Zugeschnittener CV"],
   gal=["1 · Leads: Karussell mit 9 Schritten", "2 · Freigeben: fertige Entwürfe", "3 · Antworten: die KI liest die Absicht", "4 · Termine: Wochenkalender", "5 · Mein CV: Profil, Angebot, CV und Versand", "6 · Einstellungen: KI-Motoren und E-Mail", "Booker, das Maskottchen", "Booker, das Maskottchen"],
   steps=["[Node.js 22 (LTS)](https://nodejs.org) installieren (mindestens 20.16).", "[Ollama](https://ollama.com) installieren und das Modell mit <code>ollama pull qwen2.5:7b</code> laden (kostenlos und lokal).", "Repository klonen, <code>npm install</code> ausführen und <code>.env.example</code> nach <code>.env</code> kopieren.", "Mit <code>npm start</code> starten und <code>http://localhost:3000</code> öffnen; zum Entwickeln <code>npm run dev</code>."]),
 "pt": dict(k="EMPREGO · LEADS · CV À MEDIDA · REUNIÕES", s="encontra empresas, escreve, cria o teu CV e marca", c=["LOCAL E PRIVADO", "IA GRÁTIS", "TU APROVAS"],
   tag="Encontra empresas que estão a contratar, redige a mensagem, cria um CV à medida de cada oferta e marca a reunião. Tu aprovas e envias. Funciona no teu computador.",
   what="**Booker Brody** é o teu assistente de procura de emprego e clientes, com a mascote Booker a guiar-te passo a passo. Procura empresas com ofertas recentes, pontua o teu encaixe, redige a mensagem, classifica as respostas, gere a tua agenda de reuniões e cria um **CV à medida de cada oferta**, com verificação ATS e PDF. Tudo corre no **teu computador**: os teus dados não saem da tua pasta e nada é enviado sem a tua aprovação. Novidades: foto no CV, CV em espanhol, inglês ou alemão, separador **Ajustes** com o estado do Ollama, botão «Ligar IA», chave da IA na nuvem e e-mail SMTP, e arranque com um só clique (`iniciar-booker-brody.sh`).",
   stats=["SEPARADORES DE TRABALHO", "PASSOS GUIADOS", "MELHORES LEADS", "SÓ LOCAL"],
   ticker=["PROCURA EMPRESAS QUE CONTRATAM", "PONTUA O ENCAIXE", "REDIGE A MENSAGEM", "CV À MEDIDA COM ATS", "MARCA REUNIÕES", "TU APROVAS E ENVIAS"],
   pipe=(["LEADS", "APROVAR", "RESPOSTAS", "REUNIÕES", "O MEU CV"], ["freehire.me", "encaixe + mensagem", "intenção", "agenda semanal", "PDF + e-mail"]),
   cards=[("chart", "LEADS COM FILTROS", "Ofertas recentes por palavra-chave, região, nível e dias, também em automático."), ("text", "MENSAGEM REDIGIDA", "A IA pontua o encaixe e escreve a mensagem; tu revês, copias e envias."),
          ("book", "CV À MEDIDA", "A partir do teu perfil e de qualquer oferta: requisitos cumpridos, palavras-chave ATS e PDF."), ("shield", "PRIVADO A SÉRIO", "Só escuta em 127.0.0.1, bloqueia sites alheios e guarda os dados na tua pasta.")],
   mer=["🔎 Leads", "🤖 Encaixe + mensagem", "👤 Tu aprovas", "💬 Respostas", "📅 Reunião", "📄 CV à medida"],
   gal=["1 · Leads: carrossel de 9 passos", "2 · Aprovar: rascunhos prontos", "3 · Respostas: a IA lê a intenção", "4 · Reuniões: agenda semanal", "5 · O meu CV: perfil, oferta, CV e envio", "6 · Ajustes: motores de IA e e-mail", "Booker, a mascote", "Booker, a mascote"],
   steps=["Instala o [Node.js 22 (LTS)](https://nodejs.org) (mínimo 20.16).", "Instala o [Ollama](https://ollama.com) e descarrega o modelo com <code>ollama pull qwen2.5:7b</code> (grátis e local).", "Clona o repositório, executa <code>npm install</code> e copia <code>.env.example</code> para <code>.env</code>.", "Inicia com <code>npm start</code> e abre <code>http://localhost:3000</code>; para desenvolver, <code>npm run dev</code>."]),
 "zh": dict(k="求职 · 线索 · 定制简历 · 会面", s="找公司、写消息、做简历、约会面", c=["本地且私密", "免费 AI", "由你批准"],
   tag="找到正在招聘的公司，起草消息，为每个职位定制简历，并预约会面。由你批准并发送。在你自己的电脑上运行。",
   what="**Booker Brody** 是你的求职和找客户助手，吉祥物 Booker 会一步步引导你。它查找近期发布职位的公司，为你的匹配度打分，起草消息，分类回复，管理会面日程，并为 **每个职位定制简历**，附带 ATS 检查和 PDF。一切都在 **你的电脑上** 运行：数据不会离开你的文件夹，未经你批准什么都不会发送。 新功能：简历照片；西班牙语、英语或德语简历；**设置** 标签页可查看 Ollama 状态，带「开启 AI」按钮、云端 AI 密钥和 SMTP 邮件；一键启动（`iniciar-booker-brody.sh`）。",
   stats=["工作标签页", "引导步骤", "最佳线索", "仅限本地"],
   ticker=["查找正在招聘的公司", "为匹配度打分", "起草消息", "带 ATS 的定制简历", "预约会面", "由你批准并发送"],
   pipe=(["线索", "批准", "回复", "会面", "我的简历"], ["freehire.me", "匹配度 + 消息", "意图", "每周日程", "PDF + 邮件"]),
   cards=[("chart", "可筛选的线索", "按关键词、地区、级别和天数筛选近期职位，也可自动运行。"), ("text", "起草好的消息", "AI 为匹配度打分并撰写消息；你审阅、复制并发送。"),
          ("book", "定制简历", "根据你的资料和任意职位：已满足的要求、ATS 关键词和 PDF。"), ("shield", "真正私密", "只监听 127.0.0.1，拦截其他网站，数据保存在你的文件夹中。")],
   mer=["🔎 线索", "🤖 匹配度 + 消息", "👤 你批准", "💬 回复", "📅 会面", "📄 定制简历"],
   gal=["1 · 线索：9 步轮播", "2 · 批准：草稿已就绪", "3 · 回复：AI 识别意图", "4 · 会面：每周日程", "5 · 我的简历：资料、职位、简历与发送", "6 · 设置：AI 引擎与邮件", "吉祥物 Booker", "吉祥物 Booker"],
   steps=["安装 [Node.js 22 (LTS)](https://nodejs.org)（至少 20.16）。", "安装 [Ollama](https://ollama.com)，并用 <code>ollama pull qwen2.5:7b</code> 下载模型（免费、本地）。", "克隆仓库，运行 <code>npm install</code>，并将 <code>.env.example</code> 复制为 <code>.env</code>。", "用 <code>npm start</code> 启动并打开 <code>http://localhost:3000</code>；开发时用 <code>npm run dev</code>。"]),
 "pl": dict(k="PRACA · LEADY · CV NA MIARĘ · SPOTKANIA", s="znajdź firmy, napisz, stwórz CV i umów spotkanie", c=["LOKALNIE I PRYWATNIE", "DARMOWE AI", "TY ZATWIERDZASZ"],
   tag="Znajduje firmy, które zatrudniają, pisze wiadomość, tworzy CV dopasowane do każdej oferty i umawia spotkanie. Ty zatwierdzasz i wysyłasz. Działa na twoim komputerze.",
   what="**Booker Brody** to twój asystent w szukaniu pracy i klientów, a maskotka Booker prowadzi cię krok po kroku. Szuka firm z aktualnymi ofertami, ocenia twoje dopasowanie, pisze wiadomość, klasyfikuje odpowiedzi, prowadzi kalendarz spotkań i tworzy **CV dopasowane do każdej oferty** ze sprawdzeniem ATS i PDF. Wszystko działa na **twoim komputerze**: dane nie opuszczają twojego folderu i nic nie zostaje wysłane bez twojej zgody. Nowości: zdjęcie w CV, CV po hiszpańsku, angielsku lub niemiecku, zakładka **Ustawienia** ze stanem Ollamy i przyciskiem „Włącz AI”, kluczem AI w chmurze i pocztą SMTP oraz start jednym kliknięciem (`iniciar-booker-brody.sh`).",
   stats=["ZAKŁADKI ROBOCZE", "KROKI Z PRZEWODNIKIEM", "NAJLEPSZE LEADY", "TYLKO LOKALNIE"],
   ticker=["SZUKA FIRM, KTÓRE ZATRUDNIAJĄ", "OCENIA DOPASOWANIE", "PISZE WIADOMOŚĆ", "CV NA MIARĘ Z ATS", "UMAWIA SPOTKANIA", "TY ZATWIERDZASZ I WYSYŁASZ"],
   pipe=(["LEADY", "ZATWIERDŹ", "ODPOWIEDZI", "SPOTKANIA", "MOJE CV"], ["freehire.me", "dopasowanie + wiadomość", "intencja", "tygodniowy kalendarz", "PDF + e-mail"]),
   cards=[("chart", "LEADY Z FILTRAMI", "Aktualne oferty według słów kluczowych, regionu, poziomu i dni, także automatycznie."), ("text", "GOTOWA WIADOMOŚĆ", "AI ocenia dopasowanie i pisze wiadomość; ty ją sprawdzasz, kopiujesz i wysyłasz."),
          ("book", "CV NA MIARĘ", "Z twojego profilu i dowolnej oferty: spełnione wymagania, słowa kluczowe ATS i PDF."), ("shield", "NAPRAWDĘ PRYWATNE", "Nasłuchuje tylko na 127.0.0.1, blokuje obce strony i trzyma dane w twoim folderze.")],
   mer=["🔎 Leady", "🤖 Dopasowanie + wiadomość", "👤 Ty zatwierdzasz", "💬 Odpowiedzi", "📅 Spotkanie", "📄 CV na miarę"],
   gal=["1 · Leady: karuzela 9 kroków", "2 · Zatwierdź: gotowe szkice", "3 · Odpowiedzi: AI czyta intencję", "4 · Spotkania: kalendarz tygodniowy", "5 · Moje CV: profil, oferta, CV i wysyłka", "6 · Ustawienia: silniki AI i e-mail", "Booker, maskotka", "Booker, maskotka"],
   steps=["Zainstaluj [Node.js 22 (LTS)](https://nodejs.org) (minimum 20.16).", "Zainstaluj [Ollama](https://ollama.com) i pobierz model przez <code>ollama pull qwen2.5:7b</code> (za darmo i lokalnie).", "Sklonuj repozytorium, uruchom <code>npm install</code> i skopiuj <code>.env.example</code> do <code>.env</code>.", "Uruchom przez <code>npm start</code> i otwórz <code>http://localhost:3000</code>; do pracy nad kodem <code>npm run dev</code>."]),
 "ru": dict(k="РАБОТА · ЛИДЫ · РЕЗЮМЕ ПОД ВАКАНСИЮ · ВСТРЕЧИ", s="находи компании, пиши, делай резюме и назначай встречи", c=["ЛОКАЛЬНО И ПРИВАТНО", "БЕСПЛАТНЫЙ ИИ", "ТЫ ОДОБРЯЕШЬ"],
   tag="Находит компании, которые нанимают, пишет сообщение, создаёт резюме под каждую вакансию и назначает встречу. Ты одобряешь и отправляешь. Работает на твоём компьютере.",
   what="**Booker Brody** — твой помощник в поиске работы и клиентов, а талисман Booker ведёт тебя шаг за шагом. Он находит компании со свежими вакансиями, оценивает твоё соответствие, пишет сообщение, классифицирует ответы, ведёт календарь встреч и создаёт **резюме под каждую вакансию** с проверкой ATS и PDF. Всё работает на **твоём компьютере**: данные не покидают твою папку, и без твоего одобрения ничего не отправляется. Новое: фото в резюме, резюме на испанском, английском или немецком, вкладка **Настройки** со статусом Ollama и кнопкой «Включить ИИ», ключом облачного ИИ и почтой SMTP, а также запуск в один клик (`iniciar-booker-brody.sh`).",
   stats=["РАБОЧИЕ ВКЛАДКИ", "ШАГИ С ПОДСКАЗКАМИ", "ЛУЧШИЕ ЛИДЫ", "ТОЛЬКО ЛОКАЛЬНО"],
   ticker=["НАХОДИТ КОМПАНИИ, КОТОРЫЕ НАНИМАЮТ", "ОЦЕНИВАЕТ СООТВЕТСТВИЕ", "ПИШЕТ СООБЩЕНИЕ", "РЕЗЮМЕ С ПРОВЕРКОЙ ATS", "НАЗНАЧАЕТ ВСТРЕЧИ", "ТЫ ОДОБРЯЕШЬ И ОТПРАВЛЯЕШЬ"],
   pipe=(["ЛИДЫ", "ОДОБРИТЬ", "ОТВЕТЫ", "ВСТРЕЧИ", "МОЁ РЕЗЮМЕ"], ["freehire.me", "соответствие + сообщение", "намерение", "календарь недели", "PDF + почта"]),
   cards=[("chart", "ЛИДЫ С ФИЛЬТРАМИ", "Свежие вакансии по ключевым словам, региону, уровню и дням, в том числе автоматически."), ("text", "ГОТОВОЕ СООБЩЕНИЕ", "ИИ оценивает соответствие и пишет сообщение; ты проверяешь, копируешь и отправляешь."),
          ("book", "РЕЗЮМЕ ПОД ВАКАНСИЮ", "Из профиля и любой вакансии: выполненные требования, ключевые слова ATS и PDF."), ("shield", "ПО-НАСТОЯЩЕМУ ПРИВАТНО", "Слушает только 127.0.0.1, блокирует чужие сайты и хранит данные в твоей папке.")],
   mer=["🔎 Лиды", "🤖 Соответствие + сообщение", "👤 Ты одобряешь", "💬 Ответы", "📅 Встреча", "📄 Резюме под вакансию"],
   gal=["1 · Лиды: карусель из 9 шагов", "2 · Одобрение: черновики готовы", "3 · Ответы: ИИ читает намерение", "4 · Встречи: календарь недели", "5 · Моё резюме: профиль, вакансия, резюме и отправка", "6 · Настройки: ИИ-движки и почта", "Booker, талисман", "Booker, талисман"],
   steps=["Установи [Node.js 22 (LTS)](https://nodejs.org) (минимум 20.16).", "Установи [Ollama](https://ollama.com) и скачай модель через <code>ollama pull qwen2.5:7b</code> (бесплатно и локально).", "Склонируй репозиторий, выполни <code>npm install</code> и скопируй <code>.env.example</code> в <code>.env</code>.", "Запусти через <code>npm start</code> и открой <code>http://localhost:3000</code>; для разработки — <code>npm run dev</code>."]),
}
LK = {"es": ["Descargar la app", "Código", "Ofertas", "IA local"], "en": ["Download the app", "Code", "Job offers", "Local AI"], "de": ["App herunterladen", "Code", "Stellenangebote", "Lokale KI"], "pt": ["Descarregar a app", "Código", "Ofertas", "IA local"],
      "zh": ["下载应用", "代码", "职位来源", "本地 AI"], "pl": ["Pobierz aplikację", "Kod", "Oferty", "Lokalne AI"], "ru": ["Скачать приложение", "Код", "Вакансии", "Локальный ИИ"]}
for l, d in TX.items():
    d["links"] = LK[l]; d["lic"] = LIC[l]; d["extra"] = _extra(l)
    SPEC["t"][l] = d
