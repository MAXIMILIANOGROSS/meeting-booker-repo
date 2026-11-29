<div align="center">

<p><a href="README.en.md"><img src="https://img.shields.io/badge/%F0%9F%87%AC%F0%9F%87%A7%20English-00D9FF?style=for-the-badge&labelColor=07132D" alt="English"></a> <a href="README.md"><img src="https://img.shields.io/badge/%F0%9F%87%AA%F0%9F%87%B8%20Espa%C3%B1ol-161B22?style=for-the-badge&labelColor=07132D" alt="Español"></a> <a href="README.de.md"><img src="https://img.shields.io/badge/%F0%9F%87%A9%F0%9F%87%AA%20Deutsch-161B22?style=for-the-badge&labelColor=07132D" alt="Deutsch"></a> <a href="README.pt.md"><img src="https://img.shields.io/badge/%F0%9F%87%B5%F0%9F%87%B9%20Portugu%C3%AAs-161B22?style=for-the-badge&labelColor=07132D" alt="Português"></a> <a href="README.zh.md"><img src="https://img.shields.io/badge/%F0%9F%87%A8%F0%9F%87%B3%20%E4%B8%AD%E6%96%87-161B22?style=for-the-badge&labelColor=07132D" alt="中文"></a> <a href="README.pl.md"><img src="https://img.shields.io/badge/%F0%9F%87%B5%F0%9F%87%B1%20Polski-161B22?style=for-the-badge&labelColor=07132D" alt="Polski"></a> <a href="README.ru.md"><img src="https://img.shields.io/badge/%F0%9F%87%B7%F0%9F%87%BA%20%D0%A0%D1%83%D1%81%D1%81%D0%BA%D0%B8%D0%B9-161B22?style=for-the-badge&labelColor=07132D" alt="Русский"></a></p>

</div>

<img src="docs/assets/ui/hero-en.svg" alt="BOOKER BRODY" width="100%">

<p align="center">
  <img src="public/assets/booker-brody/brand/booker-original-1024.webp" width="220" alt="Booker">
</p>

<h1 align="center">Booker Brody</h1>

<p align="center">
  Find companies that are hiring, draft the message, build a CV tailored to each job offer and book the meeting.<br>
  You approve and send. It runs on your computer.
</p>

<p align="center">
  <img src="public/assets/booker-brody/scenes/portal.webp" width="240" alt="">
  <img src="public/assets/booker-brody/scenes/oficina.webp" width="240" alt="">
  <img src="public/assets/booker-brody/scenes/escribiendo.webp" width="240" alt="">
</p>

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

```bash
git clone https://github.com/MAXIMILIANOGROSS/meeting-booker-repo.git
cd meeting-booker-repo
npm install
cp .env.example .env
npm start
```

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
| `Port 3000 is already in use` | Another copy is already running. Close it with `lsof -ti :3000 \| xargs kill` or start on another port: `PORT=3001 npm start`. |
| Buttons do not respond | Open the browser tools (`Cmd+Opt+J`) → Console and look at the red error. Reload with `Cmd+Shift+R`. |
| "Could not talk to the local server" appears | `npm start` has stopped. Start it again; unsaved changes are retried. |
| "Ollama is not running" | Open the Ollama app and check you downloaded the model (`ollama pull qwen2.5:7b`). |
| "The AI did not return valid JSON" | It happens with small models. Retry, or use a larger model or the cloud AI. |
| "SMTP_USER and SMTP_PASS are missing" | Set up email in `.env` (see above). |

## Tests

```bash
npm install
npm test         # server, security, persistence and the real page (buttons included)
npm run check    # syntax check
```

The tests start the server with a fake AI and a fake job search, open the page in a simulated browser ([jsdom](https://github.com/jsdom/jsdom)) and press the buttons on every tab. GitHub Actions runs them on every push.

## Visual universe

<p align="center">
  <img src="public/assets/booker-brody/mascot/booker-saludando-360.webp" height="150" alt="">
  <img src="public/assets/booker-brody/mascot/booker-celebrando-360.webp" height="150" alt="">
  <img src="public/assets/booker-brody/mascot/booker-vistas-640.webp" height="150" alt="">
</p>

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

MIT · Created by [Maximiliano Olmos Sánchez](https://www.linkedin.com/in/maximiliano-olmos-sanchez/)
