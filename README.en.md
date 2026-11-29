<div align="center">

<p><a href="README.en.md"><img src="https://img.shields.io/badge/%F0%9F%87%AC%F0%9F%87%A7%20English-00D9FF?style=for-the-badge&labelColor=07132D" alt="English"></a> <a href="README.md"><img src="https://img.shields.io/badge/%F0%9F%87%AA%F0%9F%87%B8%20Espa%C3%B1ol-161B22?style=for-the-badge&labelColor=07132D" alt="Español"></a> <a href="README.de.md"><img src="https://img.shields.io/badge/%F0%9F%87%A9%F0%9F%87%AA%20Deutsch-161B22?style=for-the-badge&labelColor=07132D" alt="Deutsch"></a> <a href="README.pt.md"><img src="https://img.shields.io/badge/%F0%9F%87%B5%F0%9F%87%B9%20Portugu%C3%AAs-161B22?style=for-the-badge&labelColor=07132D" alt="Português"></a> <a href="README.zh.md"><img src="https://img.shields.io/badge/%F0%9F%87%A8%F0%9F%87%B3%20%E4%B8%AD%E6%96%87-161B22?style=for-the-badge&labelColor=07132D" alt="中文"></a> <a href="README.pl.md"><img src="https://img.shields.io/badge/%F0%9F%87%B5%F0%9F%87%B1%20Polski-161B22?style=for-the-badge&labelColor=07132D" alt="Polski"></a> <a href="README.ru.md"><img src="https://img.shields.io/badge/%F0%9F%87%B7%F0%9F%87%BA%20%D0%A0%D1%83%D1%81%D1%81%D0%BA%D0%B8%D0%B9-161B22?style=for-the-badge&labelColor=07132D" alt="Русский"></a></p>

<img src="docs/assets/ui/hero-en.svg" alt="BOOKER BRODY" width="100%">
<!-- contador:inicio -->
<p align="center"><img src="https://komarev.com/ghpvc/?username=MAXIMILIANOGROSS-meeting-booker-repo&label=%F0%9F%91%81%20VIEWS&color=00d4ff&style=for-the-badge" alt="VIEWS"></p>
<!-- contador:fin -->

<a href="#a-what"><img src="docs/assets/ui/nav-en-what.svg" alt="WHAT IT IS" height="44"></a> <a href="#a-feat"><img src="docs/assets/ui/nav-en-feat.svg" alt="FEATURES" height="44"></a> <a href="#a-how"><img src="docs/assets/ui/nav-en-how.svg" alt="HOW IT WORKS" height="44"></a> <a href="#a-gal"><img src="docs/assets/ui/nav-en-gal.svg" alt="GALLERY" height="44"></a> <a href="#a-stack"><img src="docs/assets/ui/nav-en-stack.svg" alt="TECH STACK" height="44"></a> <a href="#a-lic"><img src="docs/assets/ui/nav-en-lic.svg" alt="LICENSE" height="44"></a>

<h3>Find companies that are hiring, draft the message, build a CV tailored to each job offer and book the meeting. You approve and send. It runs on your computer.</h3>

<a href="https://github.com/maximiliano-olmos-developer/meeting-booker-repo/releases/latest"><img src="https://img.shields.io/badge/Download%20the%20app-Mac%20%C2%B7%20Windows-0D96F6?style=for-the-badge&labelColor=07132D&logo=apple&logoColor=white" alt="Download the app"></a> <a href="https://github.com/maximiliano-olmos-developer/meeting-booker-repo"><img src="https://img.shields.io/badge/Code-GitHub-181717?style=for-the-badge&labelColor=07132D&logo=github&logoColor=white" alt="Code"></a> <a href="https://freehire.me"><img src="https://img.shields.io/badge/Job%20offers-freehire.me-2BFF88?style=for-the-badge&labelColor=07132D" alt="Job offers"></a> <a href="https://ollama.com"><img src="https://img.shields.io/badge/Local%20AI-Ollama-000000?style=for-the-badge&labelColor=07132D&logo=ollama&logoColor=white" alt="Local AI"></a>

<img src="docs/assets/ui/ticker-en.svg" alt="status" width="100%">
<img src="docs/assets/ui/pulse.svg" alt="" width="100%">

</div>

<a id="a-what"></a>

<img src="docs/assets/ui/section-en-1.svg" alt="WHAT IT IS" width="100%">

## ✨ What it is

**Booker Brody** is your job and client search assistant, with Booker the mascot guiding you step by step. It finds companies with recent job offers, scores how well you fit, drafts the message, classifies replies, keeps your meeting agenda and builds a **CV tailored to each offer**, with an ATS check and PDF. Everything runs on **your computer**: your data never leaves your folder and nothing is sent without your approval. New: photo on the CV, CVs in Spanish, English or German, a **Settings** tab showing Ollama's status with a «Turn on AI» button, the cloud AI key and SMTP email, and one-click start (`iniciar-booker-brody.sh`).

<img src="docs/assets/ui/stats-en.svg" alt="stats" width="100%">

<a id="a-feat"></a>

<img src="docs/assets/ui/section-en-2.svg" alt="FEATURES" width="100%">

## ⚡ Features

<table>
<tr><td width="50%"><img src="docs/assets/ui/feature-en-1.svg" width="100%"></td><td width="50%"><img src="docs/assets/ui/feature-en-2.svg" width="100%"></td></tr>
<tr><td width="50%"><img src="docs/assets/ui/feature-en-3.svg" width="100%"></td><td width="50%"><img src="docs/assets/ui/feature-en-4.svg" width="100%"></td></tr>
</table>

<a id="a-how"></a>

<img src="docs/assets/ui/section-en-3.svg" alt="HOW IT WORKS" width="100%">

## 🔁 How it works

<img src="docs/assets/ui/pipeline-en.svg" alt="pipeline" width="100%">

### 📋 What it does

1. **Leads**: finds companies with recent job offers on [freehire.me](https://freehire.me) (free, no key), with keyword, region, level and day filters. It can repeat itself every few hours.
2. **Approve**: an AI scores each company's fit and drafts a message. You review it, copy it and send it yourself.
3. **Replies**: paste the company's reply; the AI classifies the intent and suggests what to answer.
4. **Meetings**: agenda and weekly counter.
5. **My CV**: first you build your profile by **uploading your current CV** (text PDF, DOCX or TXT), **telling your career in your own words** (the AI organises it and asks for what is missing) or importing your LinkedIn data. Then, from your profile and **any job offer published online** (from your list, by pasting its text or with its link), it creates a tailored CV, shows which requirements you meet and which are missing, shows its keyword match against ATS filters, downloads it as PDF and can email it with the PDF attached.

It does not automate your LinkedIn account: there is no public API for that and automating it puts your account at risk. The "Open in LinkedIn" button only copies the message and opens the company's people search.

The interface guides you: "Leads" has a **9-step carousel** (what you offer, ideal client, availability, what to look for, area, level, automatic, contacts and launch the search) with examples you apply with one tap; the list shows the 30 best-fitting leads and lets you delete unprocessed ones. Every tab shows the **next step**, "My CV" shows a 4-step path (profile, offer, CV, sending) and a glossary explains lead, fit and ATS.

<details>
<summary><b>⚙️ Configuration (`.env`)</b></summary>

| Variable | What it is for |
|---|---|
| `PROVIDER` | `ollama` (default) or `anthropic` |
| `OLLAMA_MODEL` | Local model, default `qwen2.5:7b` |
| `ANTHROPIC_API_KEY`, `MODEL` | Only if you use the cloud AI |
| `PORT` | Server port (default `3000`) |
| `OLLAMA_URL`, `DATA_FILE`, `FREEHIRE_API_URL` | Advanced: another Ollama address, another `data.json` path or another job source |
| `SMTP_HOST`, `SMTP_PORT`, `SMTP_USER`, `SMTP_PASS` | To send the CV by email |

**Sending with Gmail**: turn on 2-step verification, create an *app password* in your Google account and use it in `SMTP_PASS` (not your normal password). Every send asks for confirmation. You enter the company's email yourself: job offers do not include contact details.

</details>

<details>
<summary><b>🔒 Privacy</b></summary>

- Your data (profile, leads, meetings) is stored in `data.json`, in your folder. It is in `.gitignore` and never uploaded.
- `.env` is ignored too. Never upload your keys.
- The server only listens on `127.0.0.1` and also rejects requests whose `Host` or `Origin` is not local, so another website open in your browser cannot use your API (or send email with your SMTP).
- `data.json` is saved with `600` permissions and atomic writes; if it ever gets damaged, a `data.json.danado-…` copy is kept and the app starts clean instead of crashing.
- When reading a job offer from a link, the server only opens public `http(s)` addresses: it blocks internal addresses (localhost, private networks), checks the IP at connect time and on every redirect, and limits size and time. Many sites (LinkedIn, for example) require signing in: in that case paste the text.
- Job offer texts are treated as data, not instructions, when asking the AI for the CV and messages.

</details>

<details>
<summary><b>🧯 Troubleshooting</b></summary>

| Symptom | What to do |
|---|---|
| `Port 3000 is already in use` | Another copy is already running. Close it with `lsof -ti :3000 \| xargs kill` or start on another port: `PORT=3001 npm start`. |
| Buttons do not respond | Open the browser tools (`Cmd+Opt+J`) → Console and look at the red error. Reload with `Cmd+Shift+R`. |
| "Could not talk to the local server" appears | `npm start` has stopped. Start it again; unsaved changes are retried. |
| "Ollama is not running" | Open the Ollama app and check you downloaded the model (`ollama pull qwen2.5:7b`). |
| "The AI did not return valid JSON" | It happens with small models. Retry, or use a larger model or the cloud AI. |
| "SMTP_USER and SMTP_PASS are missing" | Set up email in `.env` (see above). |

</details>

<details>
<summary><b>🧪 Tests</b></summary>

```bash
npm install
npm test         # server, security, persistence and the real page (buttons included)
npm run check    # syntax check
```

The tests start the server with a fake AI and a fake job search, open the page in a simulated browser ([jsdom](https://github.com/jsdom/jsdom)) and press the buttons on every tab. GitHub Actions runs them on every push.

</details>

<details>
<summary><b>⚠️ Known limits</b></summary>

- A small local model may write worse than a large cloud model: always review messages and CVs before sending.
- Scanned PDFs (image only) cannot be read without OCR, and old `.doc` files are not supported: save them as DOCX or PDF, or tell your career in box B.
- When uploading a CV, email and phone are only filled in if they really appear in the file.
- The CV only uses what you write in your profile; anything missing is flagged, never invented.
- The job search depends on freehire.me: if its API changes, the search will show a clear error.
- If you run two copies at once on different ports, both write the same `data.json` (use `DATA_FILE` to separate them).
- The data belongs to one person and one computer; there are no accounts and no sync.

</details>

```mermaid
flowchart LR
  N0["🔎 Leads"]
  N1["🤖 Fit + message"]
  N2["👤 You approve"]
  N3["💬 Replies"]
  N4["📅 Meeting"]
  N5["📄 Tailored CV"]
  N0 --> N1 --> N2 --> N3 --> N4 --> N5
  style N0 fill:#0B1B3F,color:#fff,stroke:#00D9FF
  style N1 fill:#0B1B3F,color:#fff,stroke:#873DFF
  style N2 fill:#0B1B3F,color:#fff,stroke:#FFB52E
  style N3 fill:#0B1B3F,color:#fff,stroke:#FF6B47
  style N4 fill:#0B1B3F,color:#fff,stroke:#2BFF88
  style N5 fill:#0B1B3F,color:#fff,stroke:#00D9FF
```

<div align="center"><img src="docs/assets/booker-brody.webp" alt="BOOKER BRODY" width="100%"></div>

<a id="a-gal"></a>

<img src="docs/assets/ui/section-en-4.svg" alt="GALLERY" width="100%">

## 📸 Gallery

<table>
<tr><td width="50%"><img src="docs/assets/shots/leads.jpg" alt="1 · Leads: 9-step carousel"><br><sub><b>1 · Leads: 9-step carousel</b></sub></td><td width="50%"><img src="docs/assets/shots/approve.jpg" alt="2 · Approve: drafts ready"><br><sub><b>2 · Approve: drafts ready</b></sub></td></tr>
<tr><td width="50%"><img src="docs/assets/shots/replies.jpg" alt="3 · Replies: the AI reads the intent"><br><sub><b>3 · Replies: the AI reads the intent</b></sub></td><td width="50%"><img src="docs/assets/shots/meets.jpg" alt="4 · Meetings: weekly agenda"><br><sub><b>4 · Meetings: weekly agenda</b></sub></td></tr>
<tr><td width="50%"><img src="docs/assets/shots/cv.jpg" alt="5 · My CV: profile, offer, CV and sending"><br><sub><b>5 · My CV: profile, offer, CV and sending</b></sub></td><td width="50%"><img src="docs/assets/shots/ajustes.jpg" alt="6 · Settings: AI engines and email"><br><sub><b>6 · Settings: AI engines and email</b></sub></td></tr>
<tr><td width="50%"><img src="docs/assets/hero-booker.png" alt="Booker, the mascot"><br><sub><b>Booker, the mascot</b></sub></td><td width="50%"><img src="public/assets/booker-brody/mascot/booker-celebrando-360.webp" alt="Booker, the mascot"><br><sub><b>Booker, the mascot</b></sub></td></tr>
</table>

<a id="a-stack"></a>

<img src="docs/assets/ui/section-en-5.svg" alt="TECH STACK" width="100%">

## 🛠️ Tech stack

<p align="center">
<img src="https://img.shields.io/badge/Node.js-22%20LTS-339933?style=for-the-badge&labelColor=07132D&logo=nodedotjs&logoColor=white" alt="Node.js">
<img src="https://img.shields.io/badge/Ollama-qwen2.5%3A7b-000000?style=for-the-badge&labelColor=07132D&logo=ollama&logoColor=white" alt="Ollama">
<img src="https://img.shields.io/badge/PDFKit-CV%20PDF-E34F26?style=for-the-badge&labelColor=07132D" alt="PDFKit">
<img src="https://img.shields.io/badge/Mammoth-DOCX-2B579A?style=for-the-badge&labelColor=07132D" alt="Mammoth">
<img src="https://img.shields.io/badge/Nodemailer-SMTP-0F9DCE?style=for-the-badge&labelColor=07132D" alt="Nodemailer">
<img src="https://img.shields.io/badge/jsdom-tests-F7DF1E?style=for-the-badge&labelColor=07132D" alt="jsdom">
<img src="https://img.shields.io/badge/GitHub%20Actions-CI-2088FF?style=for-the-badge&labelColor=07132D&logo=githubactions&logoColor=white" alt="GitHub Actions">
</p>

<img src="docs/assets/ui/section-en-6.svg" alt="GET STARTED" width="100%">

## 🚀 Get started

```bash
git clone https://github.com/maximiliano-olmos-developer/meeting-booker-repo.git
cd meeting-booker-repo
npm install
cp .env.example .env
ollama pull qwen2.5:7b
npm start          # http://localhost:3000
```

1. Install [Node.js 22 (LTS)](https://nodejs.org) (at least 20.16).
2. Install [Ollama](https://ollama.com) and download the model with <code>ollama pull qwen2.5:7b</code> (free and local).
3. Clone the repository, run <code>npm install</code> and copy <code>.env.example</code> to <code>.env</code>.
4. Start with <code>npm start</code> and open <code>http://localhost:3000</code>; for development, <code>npm run dev</code>.

<img src="docs/assets/ui/section-en-7.svg" alt="LINKS" width="100%">

## 🔗 Links

- [Download the app](https://github.com/maximiliano-olmos-developer/meeting-booker-repo/releases/latest)
- [Code](https://github.com/maximiliano-olmos-developer/meeting-booker-repo)
- [Job offers](https://freehire.me)
- [Local AI](https://ollama.com)

<a id="a-lic"></a>

<img src="docs/assets/ui/section-en-8.svg" alt="LICENSE" width="100%">

## 📜 License

MIT License. Created by [Maximiliano Olmos Sánchez](https://www.linkedin.com/in/maximiliano-olmos-sanchez/).
<img src="docs/assets/ui/pulse.svg" alt="" width="100%">

<div align="center">

<img src="public/assets/booker-brody/mascot/booker-principal-512.webp" width="120" alt="BOOKER BRODY">

Created by **[Maximiliano Olmos Sánchez](https://www.linkedin.com/in/maximiliano-olmos-sanchez/)** · Island Crew<br>
**hola@islandcrew.es** · <b>Made in the Canary Islands 🌴</b>

</div>
