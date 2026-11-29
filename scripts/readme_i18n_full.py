# README completos de Booker Brody en inglés, alemán, portugués, chino, polaco y ruso (el español es README.md).
# Uso (desde la raíz): python3 scripts/readme_i18n_full.py && python3 scripts/i18n_readme.py meeting-booker-repo
import os
B = "public/assets/booker-brody/"
MASCOT = f'<p align="center">\n  <img src="{B}brand/booker-original-1024.webp" width="220" alt="Booker">\n</p>\n\n<h1 align="center">Booker Brody</h1>\n'
SCENES = f'<p align="center">\n  <img src="{B}scenes/portal.webp" width="240" alt="">\n  <img src="{B}scenes/oficina.webp" width="240" alt="">\n  <img src="{B}scenes/escribiendo.webp" width="240" alt="">\n</p>\n'
INSTALL = "```bash\ngit clone https://github.com/MAXIMILIANOGROSS/meeting-booker-repo.git\ncd meeting-booker-repo\nnpm install\ncp .env.example .env\nnpm start\n```\n"
TESTS = "```bash\nnpm install\nnpm test         # {t}\nnpm run check    # {c}\n```\n"
UNIV = f'<p align="center">\n  <img src="{B}mascot/booker-saludando-360.webp" height="150" alt="">\n  <img src="{B}mascot/booker-celebrando-360.webp" height="150" alt="">\n  <img src="{B}mascot/booker-vistas-640.webp" height="150" alt="">\n</p>\n'
LI = "https://www.linkedin.com/in/maximiliano-olmos-sanchez/"

T = {}
T["en"] = """{MASCOT}
<p align="center">
  Find companies that are hiring, draft the message, build a CV tailored to each job offer and book the meeting.<br>
  You approve and send. It runs on your computer.
</p>

{SCENES}
## What it does

1. **Leads**: finds companies with recent job offers on [freehire.me](https://freehire.me) (free, no key), with keyword, region, level and day filters. It can repeat itself every few hours.
2. **Approve**: an AI scores each company's fit and drafts a message. You review it, copy it and send it yourself.
3. **Replies**: paste the company's reply; the AI classifies the intent and suggests what to answer.
4. **Meetings**: agenda and weekly counter.
5. **My CV**: first you build your profile by **uploading your current CV** (text PDF, DOCX or TXT), **telling your career in your own words** (the AI organises it and asks for what is missing) or importing your LinkedIn data. Then, from your profile and **any job offer published online** (from your list, by pasting its text or with its link), it creates a tailored CV, shows which requirements you meet and which are missing, shows its keyword match against ATS filters, downloads it as PDF and can email it with the PDF attached.

It does not automate your LinkedIn account: there is no public API for that and automating it puts your account at risk. The "Open in LinkedIn" button only copies the message and opens the company's people search.

The interface guides you: "Leads" has a **9-step carousel** (what you offer, ideal client, availability, what to look for, area, level, automatic, contacts and launch the search) with examples you apply with one tap; the list shows the 30 best-fitting leads and lets you delete unprocessed ones. Every tab shows the **next step**, "My CV" shows a 4-step path (profile, offer, CV, sending) and a glossary explains lead, fit and ATS.

## Installation

You need [Node.js 22 (LTS)](https://nodejs.org) (at least 20.16) and one of these two AIs:

- **Free and local**: [Ollama](https://ollama.com) and `ollama pull qwen2.5:7b`.
- **Cloud AI** (paid): an API key and `PROVIDER=anthropic` in `.env`.

{INSTALL}
Open http://localhost:3000 (change the port with `PORT=3001 npm start`). To develop with automatic reload: `npm run dev`.

## Configuration (`.env`)

| Variable | What it is for |
|---|---|
| `PROVIDER` | `ollama` (default) or `anthropic` |
| `OLLAMA_MODEL` | Local model, default `qwen2.5:7b` |
| `ANTHROPIC_API_KEY`, `MODEL` | Only if you use the cloud AI |
| `PORT` | Server port (default `3000`) |
| `OLLAMA_URL`, `DATA_FILE`, `FREEHIRE_API_URL` | Advanced: another Ollama address, another `data.json` path or another job source |
| `SMTP_HOST`, `SMTP_PORT`, `SMTP_USER`, `SMTP_PASS` | To send the CV by email |

**Sending with Gmail**: turn on 2-step verification, create an *app password* in your Google account and use it in `SMTP_PASS` (not your normal password). Every send asks for confirmation. You enter the company's email yourself: job offers do not include contact details.

## Privacy

- Your data (profile, leads, meetings) is stored in `data.json`, in your folder. It is in `.gitignore` and never uploaded.
- `.env` is ignored too. Never upload your keys.
- The server only listens on `127.0.0.1` and also rejects requests whose `Host` or `Origin` is not local, so another website open in your browser cannot use your API (or send email with your SMTP).
- `data.json` is saved with `600` permissions and atomic writes; if it ever gets damaged, a `data.json.danado-…` copy is kept and the app starts clean instead of crashing.
- When reading a job offer from a link, the server only opens public `http(s)` addresses: it blocks internal addresses (localhost, private networks), checks the IP at connect time and on every redirect, and limits size and time. Many sites (LinkedIn, for example) require signing in: in that case paste the text.
- Job offer texts are treated as data, not instructions, when asking the AI for the CV and messages.

## Troubleshooting

| Symptom | What to do |
|---|---|
| `Port 3000 is already in use` | Another copy is already running. Close it with `lsof -ti :3000 \\| xargs kill` or start on another port: `PORT=3001 npm start`. |
| Buttons do not respond | Open the browser tools (`Cmd+Opt+J`) → Console and look at the red error. Reload with `Cmd+Shift+R`. |
| "Could not talk to the local server" appears | `npm start` has stopped. Start it again; unsaved changes are retried. |
| "Ollama is not running" | Open the Ollama app and check you downloaded the model (`ollama pull qwen2.5:7b`). |
| "The AI did not return valid JSON" | It happens with small models. Retry, or use a larger model or the cloud AI. |
| "SMTP_USER and SMTP_PASS are missing" | Set up email in `.env` (see above). |

## Tests

{TESTS}
The tests start the server with a fake AI and a fake job search, open the page in a simulated browser ([jsdom](https://github.com/jsdom/jsdom)) and press the buttons on every tab. GitHub Actions runs them on every push.

## Visual universe

{UNIV}
## Design

Design system, palette and asset list in [`DESIGN.md`](DESIGN.md).

## Known limits

- A small local model may write worse than a large cloud model: always review messages and CVs before sending.
- Scanned PDFs (image only) cannot be read without OCR, and old `.doc` files are not supported: save them as DOCX or PDF, or tell your career in box B.
- When uploading a CV, email and phone are only filled in if they really appear in the file.
- The CV only uses what you write in your profile; anything missing is flagged, never invented.
- The job search depends on freehire.me: if its API changes, the search will show a clear error.
- If you run two copies at once on different ports, both write the same `data.json` (use `DATA_FILE` to separate them).
- The data belongs to one person and one computer; there are no accounts and no sync.

## License

MIT · Created by [Maximiliano Olmos Sánchez]({LI})
"""
TT = {"en": ("server, security, persistence and the real page (buttons included)", "syntax check")}
T["de"] = """{MASCOT}
<p align="center">
  Findet Firmen, die einstellen, schreibt die Nachricht, erstellt einen auf jede Stelle zugeschnittenen Lebenslauf und plant das Treffen.<br>
  Du gibst frei und sendest. Läuft auf deinem Computer.
</p>

{SCENES}
## Was es macht

1. **Leads**: sucht Firmen mit aktuellen Stellenangeboten auf [freehire.me](https://freehire.me) (kostenlos, ohne Schlüssel), mit Filtern für Stichwörter, Region, Level und Tage. Kann sich alle paar Stunden selbst wiederholen.
2. **Freigeben**: eine KI bewertet, wie gut jede Firma passt, und entwirft eine Nachricht. Du prüfst sie, kopierst sie und sendest sie selbst.
3. **Antworten**: du fügst die Antwort der Firma ein; die KI erkennt die Absicht und schlägt eine Antwort vor.
4. **Treffen**: Kalender und Wochenzähler.
5. **Mein Lebenslauf**: zuerst erstellst du dein Profil, indem du **deinen aktuellen Lebenslauf hochlädst** (PDF mit Text, DOCX oder TXT), **deinen Werdegang in eigenen Worten erzählst** (die KI ordnet ihn und fragt nach, was fehlt) oder deine LinkedIn-Daten importierst. Danach erstellt es aus deinem Profil und **jedem online veröffentlichten Stellenangebot** (aus deiner Liste, per eingefügtem Text oder Link) einen zugeschnittenen Lebenslauf, zeigt, welche Anforderungen du erfüllst und welche fehlen, zeigt die Stichwort-Übereinstimmung mit ATS-Filtern, lädt ihn als PDF herunter und kann ihn mit PDF-Anhang per E-Mail senden.

Es automatisiert dein LinkedIn-Konto nicht: dafür gibt es keine öffentliche API, und eine Automatisierung gefährdet dein Konto. Der Knopf „In LinkedIn öffnen“ kopiert nur die Nachricht und öffnet die Personensuche der Firma.

Die Oberfläche führt dich: „Leads“ hat ein **Karussell mit 9 Schritten** (was du anbietest, Wunschkunde, Verfügbarkeit, was gesucht wird, Region, Level, Automatik, Kontakte und Suche starten) mit Beispielen, die du mit einem Tipp übernimmst; die Liste zeigt die 30 passendsten Leads und lässt dich unbearbeitete löschen. Jeder Tab zeigt den **nächsten Schritt**, „Mein Lebenslauf“ zeigt einen Weg in 4 Schritten (Profil, Angebot, Lebenslauf, Versand) und ein Glossar erklärt Lead, Passung und ATS.

## Installation

Du brauchst [Node.js 22 (LTS)](https://nodejs.org) (mindestens 20.16) und eine dieser zwei KIs:

- **Kostenlos und lokal**: [Ollama](https://ollama.com) und `ollama pull qwen2.5:7b`.
- **Cloud-KI** (kostenpflichtig): ein API-Schlüssel und `PROVIDER=anthropic` in `.env`.

{INSTALL}
Öffne http://localhost:3000 (Port ändern mit `PORT=3001 npm start`). Für die Entwicklung mit automatischem Neuladen: `npm run dev`.

## Konfiguration (`.env`)

| Variable | Wofür |
|---|---|
| `PROVIDER` | `ollama` (Standard) oder `anthropic` |
| `OLLAMA_MODEL` | Lokales Modell, Standard `qwen2.5:7b` |
| `ANTHROPIC_API_KEY`, `MODEL` | Nur wenn du die Cloud-KI nutzt |
| `PORT` | Server-Port (Standard `3000`) |
| `OLLAMA_URL`, `DATA_FILE`, `FREEHIRE_API_URL` | Fortgeschritten: andere Ollama-Adresse, anderer `data.json`-Pfad oder andere Stellenquelle |
| `SMTP_HOST`, `SMTP_PORT`, `SMTP_USER`, `SMTP_PASS` | Um den Lebenslauf per E-Mail zu senden |

**Senden mit Gmail**: aktiviere die Bestätigung in zwei Schritten, erstelle in deinem Google-Konto ein *App-Passwort* und nutze es in `SMTP_PASS` (nicht dein normales Passwort). Jeder Versand fragt nach Bestätigung. Die E-Mail der Firma trägst du selbst ein: Stellenangebote enthalten keine Kontaktdaten.

## Datenschutz

- Deine Daten (Profil, Leads, Treffen) liegen in `data.json` in deinem Ordner. Die Datei steht in `.gitignore` und wird nie hochgeladen.
- `.env` wird ebenfalls ignoriert. Lade deine Schlüssel nie hoch.
- Der Server lauscht nur auf `127.0.0.1` und lehnt zusätzlich Anfragen ab, deren `Host` oder `Origin` nicht lokal ist; so kann eine andere Website in deinem Browser deine API nicht nutzen (und keine E-Mails über dein SMTP senden).
- `data.json` wird mit Rechten `600` und atomar gespeichert; wird sie einmal beschädigt, bleibt eine Kopie `data.json.danado-…` erhalten und die App startet sauber, statt abzustürzen.
- Beim Lesen eines Angebots per Link öffnet der Server nur öffentliche `http(s)`-Adressen: er blockiert interne Adressen (localhost, private Netze), prüft die IP beim Verbinden und bei jeder Weiterleitung und begrenzt Größe und Zeit. Viele Seiten (zum Beispiel LinkedIn) verlangen eine Anmeldung: dann fügst du den Text ein.
- Angebotstexte werden als Daten behandelt, nicht als Anweisungen, wenn die KI Lebenslauf und Nachrichten erstellt.

## Fehlerbehebung

| Symptom | Was tun |
|---|---|
| `Port 3000 ist bereits belegt` | Es läuft schon eine Kopie. Beende sie mit `lsof -ti :3000 \\| xargs kill` oder starte auf einem anderen Port: `PORT=3001 npm start`. |
| Knöpfe reagieren nicht | Öffne die Browser-Werkzeuge (`Cmd+Opt+J`) → Console und sieh dir den roten Fehler an. Neu laden mit `Cmd+Shift+R`. |
| „Konnte nicht mit dem lokalen Server sprechen“ | `npm start` wurde beendet. Starte es neu; ungespeicherte Änderungen werden erneut versucht. |
| „Ollama läuft nicht“ | Öffne die Ollama-App und prüfe, ob das Modell geladen ist (`ollama pull qwen2.5:7b`). |
| „Die KI hat kein gültiges JSON geliefert“ | Passiert bei kleinen Modellen. Erneut versuchen oder ein größeres Modell bzw. die Cloud-KI nutzen. |
| „SMTP_USER und SMTP_PASS fehlen“ | E-Mail in `.env` einrichten (siehe oben). |

## Tests

{TESTS}
Die Tests starten den Server mit einer simulierten KI und einer simulierten Stellensuche, öffnen die Seite in einem simulierten Browser ([jsdom](https://github.com/jsdom/jsdom)) und drücken die Knöpfe jedes Tabs. GitHub Actions führt sie bei jedem Push aus.

## Visuelles Universum

{UNIV}
## Design

Designsystem, Farbpalette und Asset-Liste in [`DESIGN.md`](DESIGN.md).

## Bekannte Grenzen

- Ein kleines lokales Modell schreibt eventuell schlechter als ein großes Cloud-Modell: prüfe Nachrichten und Lebensläufe immer vor dem Senden.
- Gescannte PDFs (nur Bild) lassen sich ohne OCR nicht lesen, und alte `.doc`-Dateien werden nicht unterstützt: speichere sie als DOCX oder PDF oder erzähle deinen Werdegang in Feld B.
- Beim Hochladen eines Lebenslaufs werden E-Mail und Telefon nur ausgefüllt, wenn sie wirklich in der Datei stehen.
- Der Lebenslauf nutzt nur, was in deinem Profil steht; Fehlendes wird markiert, nie erfunden.
- Die Stellensuche hängt von freehire.me ab: ändert sich deren API, zeigt die Suche einen klaren Fehler.
- Laufen zwei Kopien gleichzeitig auf verschiedenen Ports, schreiben beide in dieselbe `data.json` (mit `DATA_FILE` trennen).
- Die Daten gehören einer Person und einem Computer; es gibt keine Konten und keine Synchronisierung.

## Lizenz

MIT · Erstellt von [Maximiliano Olmos Sánchez]({LI})
"""
TT["de"] = ("Server, Sicherheit, Speicherung und die echte Seite (inklusive Knöpfe)", "Syntaxprüfung")

T["pt"] = """{MASCOT}
<p align="center">
  Encontra empresas que estão a contratar, redige a mensagem, cria um CV à medida de cada oferta e marca a reunião.<br>
  Tu aprovas e envias. Funciona no teu computador.
</p>

{SCENES}
## O que faz

1. **Leads**: procura empresas com ofertas recentes no [freehire.me](https://freehire.me) (grátis, sem chave), com filtros de palavras-chave, região, nível e dias. Pode repetir-se sozinho a cada poucas horas.
2. **Aprovar**: uma IA pontua o encaixe de cada empresa e redige uma mensagem. Tu revês, copias e envias.
3. **Respostas**: colas a resposta da empresa; a IA classifica a intenção e sugere o que responder.
4. **Reuniões**: agenda e contador semanal.
5. **O meu CV**: primeiro crias o teu perfil **carregando o teu CV atual** (PDF com texto, DOCX ou TXT), **contando a tua carreira por palavras tuas** (a IA organiza-a e pergunta o que falta) ou importando os teus dados do LinkedIn. Depois, a partir do teu perfil e de **qualquer oferta publicada na internet** (da tua lista, colando o texto ou com o link), cria um CV à medida, indica que requisitos cumpres e quais faltam, mostra a compatibilidade de palavras-chave com os filtros ATS, descarrega-o em PDF e pode enviá-lo por e-mail com o PDF em anexo.

Não automatiza a tua conta do LinkedIn: não há API pública para isso e automatizá-la põe a tua conta em risco. O botão «Abrir no LinkedIn» apenas copia a mensagem e abre a pesquisa de pessoas da empresa.

A interface guia-te: «Leads» tem um **carrossel de 9 passos** (o que ofereces, cliente ideal, disponibilidade, o que procurar, zona, nível, automático, contactos e lançar a pesquisa) com exemplos que se aplicam com um toque; a lista mostra os 30 leads com melhor encaixe e permite apagar os não processados. Cada separador indica o **passo seguinte**, «O meu CV» mostra um percurso de 4 passos (perfil, oferta, CV, envio) e um glossário explica lead, encaixe e ATS.

## Instalação

Precisas do [Node.js 22 (LTS)](https://nodejs.org) (mínimo 20.16) e de uma destas duas IAs:

- **Grátis e local**: [Ollama](https://ollama.com) e `ollama pull qwen2.5:7b`.
- **IA na nuvem** (paga): uma chave de API e `PROVIDER=anthropic` no `.env`.

{INSTALL}
Abre http://localhost:3000 (muda a porta com `PORT=3001 npm start`). Para desenvolver com recarga automática: `npm run dev`.

## Configuração (`.env`)

| Variável | Para quê |
|---|---|
| `PROVIDER` | `ollama` (por omissão) ou `anthropic` |
| `OLLAMA_MODEL` | Modelo local, por omissão `qwen2.5:7b` |
| `ANTHROPIC_API_KEY`, `MODEL` | Só se usares a IA na nuvem |
| `PORT` | Porta do servidor (por omissão `3000`) |
| `OLLAMA_URL`, `DATA_FILE`, `FREEHIRE_API_URL` | Avançado: outro endereço do Ollama, outro caminho do `data.json` ou outra fonte de ofertas |
| `SMTP_HOST`, `SMTP_PORT`, `SMTP_USER`, `SMTP_PASS` | Para enviar o CV por e-mail |

**Enviar com o Gmail**: ativa a verificação em dois passos, cria uma *palavra-passe de aplicação* na tua conta Google e usa-a em `SMTP_PASS` (não a tua palavra-passe normal). Cada envio pede confirmação. O e-mail da empresa és tu que o pões: as ofertas não incluem contacto.

## Privacidade

- Os teus dados (perfil, leads, reuniões) ficam em `data.json`, na tua pasta. Está no `.gitignore` e nunca é enviado.
- O `.env` também é ignorado. Nunca envies as tuas chaves.
- O servidor só escuta em `127.0.0.1` e ainda rejeita pedidos cujo `Host` ou `Origin` não seja local, por isso outro site aberto no teu navegador não pode usar a tua API (nem enviar e-mails com o teu SMTP).
- O `data.json` é guardado com permissões `600` e escrita atómica; se algum dia se danificar, fica uma cópia `data.json.danado-…` e a app arranca limpa em vez de falhar.
- Ao ler uma oferta a partir de um link, o servidor só abre endereços `http(s)` públicos: bloqueia endereços internos (localhost, redes privadas), valida o IP ao ligar e em cada redirecionamento, e limita tamanho e tempo. Muitos sites (o LinkedIn, por exemplo) exigem sessão iniciada: nesse caso cola-se o texto.
- Os textos das ofertas são tratados como dados, não como instruções, ao pedir à IA o CV e as mensagens.

## Resolução de problemas

| Sintoma | O que fazer |
|---|---|
| `A porta 3000 já está em uso` | Já há outra cópia a correr. Fecha-a com `lsof -ti :3000 \\| xargs kill` ou arranca noutra porta: `PORT=3001 npm start`. |
| Os botões não respondem | Abre as ferramentas do navegador (`Cmd+Opt+J`) → Console e vê o erro a vermelho. Recarrega com `Cmd+Shift+R`. |
| Aparece «Não foi possível falar com o servidor local» | O `npm start` parou. Volta a arrancá-lo; as alterações não guardadas são repetidas. |
| «O Ollama não está a correr» | Abre a app Ollama e confirma que descarregaste o modelo (`ollama pull qwen2.5:7b`). |
| «A IA não devolveu um JSON válido» | Acontece com modelos pequenos. Tenta de novo ou usa um modelo maior ou a IA na nuvem. |
| «Faltam SMTP_USER e SMTP_PASS» | Configura o e-mail no `.env` (ver acima). |

## Testes

{TESTS}
Os testes arrancam o servidor com uma IA e um buscador de ofertas simulados, abrem a página num navegador simulado ([jsdom](https://github.com/jsdom/jsdom)) e carregam nos botões de cada separador. O GitHub Actions corre-os a cada envio.

## Universo visual

{UNIV}
## Design

Sistema de design, paleta e lista de recursos em [`DESIGN.md`](DESIGN.md).

## Limites conhecidos

- Um modelo local pequeno pode redigir pior do que um modelo grande na nuvem: revê sempre mensagens e CV antes de enviar.
- PDF digitalizados (só imagem) não se leem sem OCR, e ficheiros `.doc` antigos não são suportados: guarda-os como DOCX ou PDF, ou conta a tua carreira na caixa B.
- Ao carregar um CV, o e-mail e o telefone só são preenchidos se aparecerem mesmo no ficheiro.
- O CV só usa o que escreves no teu perfil; o que falta é assinalado, nunca inventado.
- A pesquisa de ofertas depende do freehire.me: se a sua API mudar, a pesquisa mostra um erro claro.
- Se correres duas cópias ao mesmo tempo em portas diferentes, ambas escrevem o mesmo `data.json` (usa `DATA_FILE` para as separar).
- Os dados são de uma só pessoa e de um só computador; não há contas nem sincronização.

## Licença

MIT · Criado por [Maximiliano Olmos Sánchez]({LI})
"""
TT["pt"] = ("servidor, segurança, persistência e a página real (botões incluídos)", "verificação de sintaxe")
T["zh"] = """{MASCOT}
<p align="center">
  找到正在招聘的公司，起草消息，为每个职位定制简历，并预约会面。<br>
  由你批准并发送。在你自己的电脑上运行。
</p>

{SCENES}
## 功能

1. **线索**：在 [freehire.me](https://freehire.me)（免费，无需密钥）上查找近期发布职位的公司，可按关键词、地区、级别和天数筛选，并可每隔几小时自动重复搜索。
2. **批准**：AI 为每家公司的匹配度打分并起草消息。你审阅、复制，然后亲自发送。
3. **回复**：粘贴公司的回复，AI 会识别意图并建议如何回答。
4. **会面**：日程和每周计数。
5. **我的简历**：先创建个人资料——**上传现有简历**（含文字的 PDF、DOCX 或 TXT）、**用自己的话讲述职业经历**（AI 会整理并追问缺少的信息），或导入 LinkedIn 数据。然后根据你的资料和 **网上发布的任意职位**（来自你的列表、粘贴文本或提供链接），生成定制简历，标明你满足和缺少的要求，显示与 ATS 筛选的关键词匹配度，可下载为 PDF，并可附带 PDF 通过邮件发送。

它不会自动操作你的 LinkedIn 账号：LinkedIn 没有对应的公开 API，自动化操作会让账号面临风险。“在 LinkedIn 中打开”按钮只会复制消息并打开该公司的人员搜索。

界面会一路引导你：“线索”页有 **9 步轮播**（你提供什么、理想客户、可用时间、搜索什么、地区、级别、自动、联系人、开始搜索），示例一点即用；列表显示匹配度最高的 30 条线索，并可删除未处理的线索。每个标签页都会提示 **下一步**，“我的简历”显示 4 步路径（资料、职位、简历、发送），术语表解释线索、匹配度和 ATS。

## 安装

你需要 [Node.js 22 (LTS)](https://nodejs.org)（至少 20.16），以及以下两种 AI 之一：

- **免费本地**：[Ollama](https://ollama.com)，并运行 `ollama pull qwen2.5:7b`。
- **云端 AI**（付费）：一个 API 密钥，并在 `.env` 中设置 `PROVIDER=anthropic`。

{INSTALL}
打开 http://localhost:3000（用 `PORT=3001 npm start` 更换端口）。开发时自动重载：`npm run dev`。

## 配置（`.env`）

| 变量 | 用途 |
|---|---|
| `PROVIDER` | `ollama`（默认）或 `anthropic` |
| `OLLAMA_MODEL` | 本地模型，默认 `qwen2.5:7b` |
| `ANTHROPIC_API_KEY`、`MODEL` | 仅在使用云端 AI 时需要 |
| `PORT` | 服务器端口（默认 `3000`） |
| `OLLAMA_URL`、`DATA_FILE`、`FREEHIRE_API_URL` | 高级：其他 Ollama 地址、其他 `data.json` 路径或其他职位来源 |
| `SMTP_HOST`、`SMTP_PORT`、`SMTP_USER`、`SMTP_PASS` | 用于通过邮件发送简历 |

**使用 Gmail 发送**：开启两步验证，在 Google 账号中创建 *应用专用密码*，填入 `SMTP_PASS`（不是你的普通密码）。每次发送都会请求确认。公司邮箱需要你自己填写：职位信息不含联系方式。

## 隐私

- 你的数据（资料、线索、会面）保存在你文件夹中的 `data.json`。它在 `.gitignore` 中，不会被上传。
- `.env` 同样被忽略。切勿上传你的密钥。
- 服务器只监听 `127.0.0.1`，并拒绝 `Host` 或 `Origin` 不是本地的请求，因此浏览器中打开的其他网站无法使用你的 API（也无法用你的 SMTP 发邮件）。
- `data.json` 以 `600` 权限原子写入；一旦损坏，会保留一份 `data.json.danado-…` 副本，应用会干净启动而不是崩溃。
- 通过链接读取职位时，服务器只打开公开的 `http(s)` 地址：屏蔽内部地址（localhost、私有网络），在连接时和每次重定向时校验 IP，并限制大小和时间。许多网站（例如 LinkedIn）需要登录：这种情况下请粘贴文本。
- 让 AI 生成简历和消息时，职位文本被当作数据处理，而不是指令。

## 故障排除

| 现象 | 处理方法 |
|---|---|
| `端口 3000 已被占用` | 已有另一个副本在运行。用 `lsof -ti :3000 \\| xargs kill` 关闭，或换端口启动：`PORT=3001 npm start`。 |
| 按钮没有反应 | 打开浏览器开发者工具（`Cmd+Opt+J`）→ Console，查看红色错误。用 `Cmd+Shift+R` 强制刷新。 |
| 出现“无法连接本地服务器” | `npm start` 已停止。重新启动即可，未保存的更改会自动重试。 |
| “Ollama 未运行” | 打开 Ollama 应用，并确认已下载模型（`ollama pull qwen2.5:7b`）。 |
| “AI 未返回有效 JSON” | 小模型常见。重试，或使用更大的模型或云端 AI。 |
| “缺少 SMTP_USER 和 SMTP_PASS” | 在 `.env` 中配置邮件（见上文）。 |

## 测试

{TESTS}
测试会用模拟的 AI 和模拟的职位搜索启动服务器，在模拟浏览器（[jsdom](https://github.com/jsdom/jsdom)）中打开页面，并点击每个标签页的按钮。GitHub Actions 会在每次推送时运行它们。

## 视觉世界

{UNIV}
## 设计

设计系统、配色和素材列表见 [`DESIGN.md`](DESIGN.md)。

## 已知限制

- 小型本地模型的写作效果可能不如大型云端模型：发送前请务必检查消息和简历。
- 扫描版 PDF（纯图片）没有 OCR 无法读取，旧版 `.doc` 文件不受支持：请另存为 DOCX 或 PDF，或在 B 框中讲述你的经历。
- 上传简历时，只有文件中确实出现的邮箱和电话才会被填入。
- 简历只使用你在资料中写的内容；缺失的部分会被标出，绝不编造。
- 职位搜索依赖 freehire.me：如果其 API 变化，搜索会给出明确错误。
- 若在不同端口同时运行两个副本，它们会写入同一个 `data.json`（用 `DATA_FILE` 分开）。
- 数据只属于一个人、一台电脑；没有账号，也没有同步。

## 许可

MIT · 由 [Maximiliano Olmos Sánchez]({LI}) 创建
"""
TT["zh"] = ("服务器、安全、持久化以及真实页面（含按钮）", "语法检查")

T["pl"] = """{MASCOT}
<p align="center">
  Znajduje firmy, które zatrudniają, pisze wiadomość, tworzy CV dopasowane do każdej oferty i umawia spotkanie.<br>
  Ty zatwierdzasz i wysyłasz. Działa na twoim komputerze.
</p>

{SCENES}
## Co robi

1. **Leady**: szuka firm z aktualnymi ofertami na [freehire.me](https://freehire.me) (za darmo, bez klucza), z filtrami słów kluczowych, regionu, poziomu i dni. Może powtarzać wyszukiwanie samo co kilka godzin.
2. **Zatwierdź**: AI ocenia dopasowanie każdej firmy i pisze wiadomość. Ty ją sprawdzasz, kopiujesz i wysyłasz.
3. **Odpowiedzi**: wklejasz odpowiedź firmy; AI rozpoznaje intencję i podpowiada, co odpisać.
4. **Spotkania**: kalendarz i licznik tygodniowy.
5. **Moje CV**: najpierw tworzysz profil, **wgrywając obecne CV** (PDF z tekstem, DOCX lub TXT), **opisując swoją ścieżkę własnymi słowami** (AI ją porządkuje i dopytuje o braki) albo importując dane z LinkedIna. Potem z twojego profilu i **dowolnej oferty opublikowanej w internecie** (z twojej listy, przez wklejenie tekstu lub link) tworzy dopasowane CV, pokazuje, które wymagania spełniasz, a których brakuje, pokazuje zgodność słów kluczowych z filtrami ATS, pobiera je jako PDF i może wysłać e-mailem z PDF w załączniku.

Nie automatyzuje twojego konta na LinkedInie: nie ma do tego publicznego API, a automatyzacja naraża konto. Przycisk „Otwórz w LinkedIn” tylko kopiuje wiadomość i otwiera wyszukiwanie osób w firmie.

Interfejs cię prowadzi: „Leady” mają **karuzelę 9 kroków** (co oferujesz, idealny klient, dostępność, czego szukać, region, poziom, automat, kontakty i start wyszukiwania) z przykładami stosowanymi jednym dotknięciem; lista pokazuje 30 najlepiej dopasowanych leadów i pozwala usuwać nieprzetworzone. Każda zakładka pokazuje **następny krok**, „Moje CV” pokazuje ścieżkę 4 kroków (profil, oferta, CV, wysyłka), a słowniczek wyjaśnia lead, dopasowanie i ATS.

## Instalacja

Potrzebujesz [Node.js 22 (LTS)](https://nodejs.org) (minimum 20.16) i jednej z dwóch AI:

- **Darmowa i lokalna**: [Ollama](https://ollama.com) i `ollama pull qwen2.5:7b`.
- **AI w chmurze** (płatna): klucz API i `PROVIDER=anthropic` w `.env`.

{INSTALL}
Otwórz http://localhost:3000 (port zmienisz przez `PORT=3001 npm start`). Do pracy z automatycznym przeładowaniem: `npm run dev`.

## Konfiguracja (`.env`)

| Zmienna | Do czego |
|---|---|
| `PROVIDER` | `ollama` (domyślnie) lub `anthropic` |
| `OLLAMA_MODEL` | Model lokalny, domyślnie `qwen2.5:7b` |
| `ANTHROPIC_API_KEY`, `MODEL` | Tylko jeśli używasz AI w chmurze |
| `PORT` | Port serwera (domyślnie `3000`) |
| `OLLAMA_URL`, `DATA_FILE`, `FREEHIRE_API_URL` | Zaawansowane: inny adres Ollamy, inna ścieżka `data.json` lub inne źródło ofert |
| `SMTP_HOST`, `SMTP_PORT`, `SMTP_USER`, `SMTP_PASS` | Do wysyłania CV e-mailem |

**Wysyłka przez Gmail**: włącz weryfikację dwuetapową, utwórz *hasło do aplikacji* na koncie Google i użyj go w `SMTP_PASS` (nie zwykłego hasła). Każda wysyłka wymaga potwierdzenia. Adres e-mail firmy wpisujesz sam: oferty nie zawierają kontaktu.

## Prywatność

- Twoje dane (profil, leady, spotkania) są zapisywane w `data.json` w twoim folderze. Plik jest w `.gitignore` i nigdy nie jest wysyłany.
- `.env` też jest ignorowany. Nigdy nie wysyłaj swoich kluczy.
- Serwer nasłuchuje tylko na `127.0.0.1` i dodatkowo odrzuca żądania, których `Host` lub `Origin` nie jest lokalny, więc inna strona otwarta w przeglądarce nie może użyć twojego API (ani wysyłać e-maili przez twój SMTP).
- `data.json` zapisuje się z uprawnieniami `600` i atomowo; jeśli kiedyś się uszkodzi, zostaje kopia `data.json.danado-…`, a aplikacja startuje czysto zamiast się wysypać.
- Przy czytaniu oferty z linku serwer otwiera tylko publiczne adresy `http(s)`: blokuje adresy wewnętrzne (localhost, sieci prywatne), sprawdza IP przy łączeniu i przy każdym przekierowaniu oraz ogranicza rozmiar i czas. Wiele stron (np. LinkedIn) wymaga logowania: wtedy wkleja się tekst.
- Teksty ofert są traktowane jako dane, a nie polecenia, gdy AI tworzy CV i wiadomości.

## Rozwiązywanie problemów

| Objaw | Co zrobić |
|---|---|
| `Port 3000 jest już zajęty` | Działa już inna kopia. Zamknij ją przez `lsof -ti :3000 \\| xargs kill` albo uruchom na innym porcie: `PORT=3001 npm start`. |
| Przyciski nie reagują | Otwórz narzędzia przeglądarki (`Cmd+Opt+J`) → Console i sprawdź czerwony błąd. Przeładuj przez `Cmd+Shift+R`. |
| Pojawia się „Nie udało się połączyć z lokalnym serwerem” | `npm start` się zatrzymał. Uruchom go ponownie; niezapisane zmiany zostaną ponowione. |
| „Ollama nie działa” | Otwórz aplikację Ollama i sprawdź, czy model jest pobrany (`ollama pull qwen2.5:7b`). |
| „AI nie zwróciła poprawnego JSON” | Zdarza się przy małych modelach. Spróbuj ponownie lub użyj większego modelu albo AI w chmurze. |
| „Brak SMTP_USER i SMTP_PASS” | Skonfiguruj e-mail w `.env` (patrz wyżej). |

## Testy

{TESTS}
Testy uruchamiają serwer z symulowaną AI i symulowaną wyszukiwarką ofert, otwierają stronę w symulowanej przeglądarce ([jsdom](https://github.com/jsdom/jsdom)) i klikają przyciski w każdej zakładce. GitHub Actions uruchamia je przy każdym pushu.

## Wizualny świat

{UNIV}
## Projekt graficzny

System projektowy, paleta i lista zasobów w [`DESIGN.md`](DESIGN.md).

## Znane ograniczenia

- Mały model lokalny może pisać gorzej niż duży model w chmurze: zawsze sprawdzaj wiadomości i CV przed wysłaniem.
- Zeskanowanych PDF-ów (sam obraz) nie da się odczytać bez OCR, a stare pliki `.doc` nie są obsługiwane: zapisz je jako DOCX lub PDF albo opisz swoją ścieżkę w polu B.
- Przy wgrywaniu CV e-mail i telefon są uzupełniane tylko wtedy, gdy naprawdę są w pliku.
- CV używa tylko tego, co wpiszesz w profilu; braki są oznaczane, nigdy zmyślane.
- Wyszukiwarka ofert zależy od freehire.me: jeśli zmieni się jej API, wyszukiwanie pokaże czytelny błąd.
- Jeśli uruchomisz dwie kopie naraz na różnych portach, obie zapisują ten sam `data.json` (rozdziel je przez `DATA_FILE`).
- Dane należą do jednej osoby i jednego komputera; nie ma kont ani synchronizacji.

## Licencja

MIT · Stworzone przez [Maximiliano Olmos Sánchez]({LI})
"""
TT["pl"] = ("serwer, bezpieczeństwo, zapis danych i prawdziwa strona (z przyciskami)", "sprawdzenie składni")
T["ru"] = """{MASCOT}
<p align="center">
  Находит компании, которые нанимают, пишет сообщение, создаёт резюме под каждую вакансию и назначает встречу.<br>
  Ты одобряешь и отправляешь. Работает на твоём компьютере.
</p>

{SCENES}
## Что делает

1. **Лиды**: ищет компании со свежими вакансиями на [freehire.me](https://freehire.me) (бесплатно, без ключа) с фильтрами по ключевым словам, региону, уровню и дням. Может сам повторять поиск каждые несколько часов.
2. **Одобрение**: ИИ оценивает соответствие каждой компании и пишет черновик сообщения. Ты проверяешь, копируешь и отправляешь сам.
3. **Ответы**: вставляешь ответ компании; ИИ определяет намерение и подсказывает, что ответить.
4. **Встречи**: календарь и недельный счётчик.
5. **Моё резюме**: сначала создаёшь профиль — **загружаешь текущее резюме** (PDF с текстом, DOCX или TXT), **рассказываешь о своём пути своими словами** (ИИ упорядочивает и спрашивает, чего не хватает) или импортируешь данные из LinkedIn. Затем на основе профиля и **любой вакансии, опубликованной в интернете** (из твоего списка, вставкой текста или по ссылке), создаёт резюме под вакансию, показывает, какие требования ты закрываешь и каких не хватает, показывает совпадение ключевых слов с фильтрами ATS, скачивает его в PDF и может отправить по почте с PDF во вложении.

Он не автоматизирует твой аккаунт LinkedIn: публичного API для этого нет, а автоматизация ставит аккаунт под угрозу. Кнопка «Открыть в LinkedIn» только копирует сообщение и открывает поиск сотрудников компании.

Интерфейс ведёт тебя: во вкладке «Лиды» есть **карусель из 9 шагов** (что ты предлагаешь, идеальный клиент, доступность, что искать, регион, уровень, автоматический режим, контакты и запуск поиска) с примерами, которые применяются одним касанием; список показывает 30 лучших лидов и позволяет удалять необработанные. Каждая вкладка подсказывает **следующий шаг**, «Моё резюме» показывает путь из 4 шагов (профиль, вакансия, резюме, отправка), а глоссарий объясняет, что такое лид, соответствие и ATS.

## Установка

Нужен [Node.js 22 (LTS)](https://nodejs.org) (минимум 20.16) и один из двух ИИ:

- **Бесплатно и локально**: [Ollama](https://ollama.com) и `ollama pull qwen2.5:7b`.
- **Облачный ИИ** (платно): ключ API и `PROVIDER=anthropic` в `.env`.

{INSTALL}
Открой http://localhost:3000 (порт меняется через `PORT=3001 npm start`). Для разработки с автоперезагрузкой: `npm run dev`.

## Настройка (`.env`)

| Переменная | Для чего |
|---|---|
| `PROVIDER` | `ollama` (по умолчанию) или `anthropic` |
| `OLLAMA_MODEL` | Локальная модель, по умолчанию `qwen2.5:7b` |
| `ANTHROPIC_API_KEY`, `MODEL` | Только если используешь облачный ИИ |
| `PORT` | Порт сервера (по умолчанию `3000`) |
| `OLLAMA_URL`, `DATA_FILE`, `FREEHIRE_API_URL` | Расширенные: другой адрес Ollama, другой путь к `data.json` или другой источник вакансий |
| `SMTP_HOST`, `SMTP_PORT`, `SMTP_USER`, `SMTP_PASS` | Для отправки резюме по почте |

**Отправка через Gmail**: включи двухэтапную проверку, создай *пароль приложения* в аккаунте Google и укажи его в `SMTP_PASS` (не обычный пароль). Каждая отправка требует подтверждения. Почту компании вводишь сам: в вакансиях нет контактов.

## Конфиденциальность

- Твои данные (профиль, лиды, встречи) хранятся в `data.json` в твоей папке. Файл в `.gitignore` и никогда не загружается.
- `.env` тоже игнорируется. Никогда не загружай свои ключи.
- Сервер слушает только `127.0.0.1` и дополнительно отклоняет запросы с нелокальным `Host` или `Origin`, поэтому другой сайт в браузере не может использовать твой API (и отправлять почту через твой SMTP).
- `data.json` сохраняется с правами `600` и атомарной записью; если файл повредится, остаётся копия `data.json.danado-…`, а приложение запускается с чистого листа, а не падает.
- При чтении вакансии по ссылке сервер открывает только публичные адреса `http(s)`: блокирует внутренние адреса (localhost, частные сети), проверяет IP при подключении и на каждом редиректе и ограничивает размер и время. Многие сайты (например, LinkedIn) требуют входа: тогда текст вставляется вручную.
- Тексты вакансий обрабатываются как данные, а не как инструкции, когда ИИ создаёт резюме и сообщения.

## Решение проблем

| Симптом | Что делать |
|---|---|
| `Порт 3000 уже занят` | Уже запущена другая копия. Закрой её через `lsof -ti :3000 \\| xargs kill` или запусти на другом порту: `PORT=3001 npm start`. |
| Кнопки не реагируют | Открой инструменты браузера (`Cmd+Opt+J`) → Console и посмотри красную ошибку. Перезагрузи через `Cmd+Shift+R`. |
| Появляется «Не удалось связаться с локальным сервером» | `npm start` остановился. Запусти снова; несохранённые изменения будут повторены. |
| «Ollama не запущена» | Открой приложение Ollama и проверь, что модель скачана (`ollama pull qwen2.5:7b`). |
| «ИИ не вернул корректный JSON» | Бывает с маленькими моделями. Повтори или используй модель побольше либо облачный ИИ. |
| «Не хватает SMTP_USER и SMTP_PASS» | Настрой почту в `.env` (см. выше). |

## Тесты

{TESTS}
Тесты запускают сервер с имитацией ИИ и поиска вакансий, открывают страницу в имитированном браузере ([jsdom](https://github.com/jsdom/jsdom)) и нажимают кнопки на каждой вкладке. GitHub Actions запускает их при каждом пуше.

## Визуальная вселенная

{UNIV}
## Дизайн

Дизайн-система, палитра и список ассетов — в [`DESIGN.md`](DESIGN.md).

## Известные ограничения

- Маленькая локальная модель может писать хуже большой облачной: всегда проверяй сообщения и резюме перед отправкой.
- Сканированные PDF (только изображение) нельзя прочитать без OCR, а старые файлы `.doc` не поддерживаются: сохрани их как DOCX или PDF либо расскажи о своём пути в поле B.
- При загрузке резюме почта и телефон заполняются только если они действительно есть в файле.
- Резюме использует только то, что написано в профиле; недостающее отмечается, а не выдумывается.
- Поиск вакансий зависит от freehire.me: если их API изменится, поиск покажет понятную ошибку.
- Если запустить две копии одновременно на разных портах, обе будут писать в один `data.json` (раздели их через `DATA_FILE`).
- Данные принадлежат одному человеку и одному компьютеру; аккаунтов и синхронизации нет.

## Лицензия

MIT · Создано [Maximiliano Olmos Sánchez]({LI})
"""
TT["ru"] = ("сервер, безопасность, сохранение данных и настоящая страница (включая кнопки)", "проверка синтаксиса")

if __name__ == "__main__":
    os.chdir(os.path.join(os.path.dirname(os.path.abspath(__file__)), ".."))
    for l, body in T.items():
        t, c = TT[l]
        txt = body.replace("{MASCOT}", MASCOT).replace("{SCENES}", SCENES).replace("{INSTALL}", INSTALL).replace("{TESTS}", TESTS.replace("{t}", t).replace("{c}", c)).replace("{UNIV}", UNIV).replace("{LI}", LI)
        head = f'<div align="center">\n\n<p>🌐</p>\n\n</div>\n\n<img src="docs/assets/ui/hero-{l}.svg" alt="BOOKER BRODY" width="100%">\n\n'
        open(f"README.{l}.md", "w", encoding="utf-8").write(head + txt)
        print("escrito", f"README.{l}.md")
