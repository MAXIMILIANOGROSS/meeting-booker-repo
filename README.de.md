<div align="center">

<p><a href="README.en.md"><img src="https://img.shields.io/badge/%F0%9F%87%AC%F0%9F%87%A7%20English-161B22?style=for-the-badge&labelColor=07132D" alt="English"></a> <a href="README.md"><img src="https://img.shields.io/badge/%F0%9F%87%AA%F0%9F%87%B8%20Espa%C3%B1ol-161B22?style=for-the-badge&labelColor=07132D" alt="Español"></a> <a href="README.de.md"><img src="https://img.shields.io/badge/%F0%9F%87%A9%F0%9F%87%AA%20Deutsch-00D9FF?style=for-the-badge&labelColor=07132D" alt="Deutsch"></a> <a href="README.pt.md"><img src="https://img.shields.io/badge/%F0%9F%87%B5%F0%9F%87%B9%20Portugu%C3%AAs-161B22?style=for-the-badge&labelColor=07132D" alt="Português"></a> <a href="README.zh.md"><img src="https://img.shields.io/badge/%F0%9F%87%A8%F0%9F%87%B3%20%E4%B8%AD%E6%96%87-161B22?style=for-the-badge&labelColor=07132D" alt="中文"></a> <a href="README.pl.md"><img src="https://img.shields.io/badge/%F0%9F%87%B5%F0%9F%87%B1%20Polski-161B22?style=for-the-badge&labelColor=07132D" alt="Polski"></a> <a href="README.ru.md"><img src="https://img.shields.io/badge/%F0%9F%87%B7%F0%9F%87%BA%20%D0%A0%D1%83%D1%81%D1%81%D0%BA%D0%B8%D0%B9-161B22?style=for-the-badge&labelColor=07132D" alt="Русский"></a></p>

</div>

<img src="docs/assets/ui/hero-de.svg" alt="BOOKER BRODY" width="100%">

<p align="center">
  <img src="public/assets/booker-brody/brand/booker-original-1024.webp" width="220" alt="Booker">
</p>

<h1 align="center">Booker Brody</h1>

<p align="center">
  Findet Firmen, die einstellen, schreibt die Nachricht, erstellt einen auf jede Stelle zugeschnittenen Lebenslauf und plant das Treffen.<br>
  Du gibst frei und sendest. Läuft auf deinem Computer.
</p>

<p align="center">
  <img src="public/assets/booker-brody/scenes/portal.webp" width="240" alt="">
  <img src="public/assets/booker-brody/scenes/oficina.webp" width="240" alt="">
  <img src="public/assets/booker-brody/scenes/escribiendo.webp" width="240" alt="">
</p>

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

```bash
git clone https://github.com/MAXIMILIANOGROSS/meeting-booker-repo.git
cd meeting-booker-repo
npm install
cp .env.example .env
npm start
```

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
| `Port 3000 ist bereits belegt` | Es läuft schon eine Kopie. Beende sie mit `lsof -ti :3000 \| xargs kill` oder starte auf einem anderen Port: `PORT=3001 npm start`. |
| Knöpfe reagieren nicht | Öffne die Browser-Werkzeuge (`Cmd+Opt+J`) → Console und sieh dir den roten Fehler an. Neu laden mit `Cmd+Shift+R`. |
| „Konnte nicht mit dem lokalen Server sprechen“ | `npm start` wurde beendet. Starte es neu; ungespeicherte Änderungen werden erneut versucht. |
| „Ollama läuft nicht“ | Öffne die Ollama-App und prüfe, ob das Modell geladen ist (`ollama pull qwen2.5:7b`). |
| „Die KI hat kein gültiges JSON geliefert“ | Passiert bei kleinen Modellen. Erneut versuchen oder ein größeres Modell bzw. die Cloud-KI nutzen. |
| „SMTP_USER und SMTP_PASS fehlen“ | E-Mail in `.env` einrichten (siehe oben). |

## Tests

```bash
npm install
npm test         # Server, Sicherheit, Speicherung und die echte Seite (inklusive Knöpfe)
npm run check    # Syntaxprüfung
```

Die Tests starten den Server mit einer simulierten KI und einer simulierten Stellensuche, öffnen die Seite in einem simulierten Browser ([jsdom](https://github.com/jsdom/jsdom)) und drücken die Knöpfe jedes Tabs. GitHub Actions führt sie bei jedem Push aus.

## Visuelles Universum

<p align="center">
  <img src="public/assets/booker-brody/mascot/booker-saludando-360.webp" height="150" alt="">
  <img src="public/assets/booker-brody/mascot/booker-celebrando-360.webp" height="150" alt="">
  <img src="public/assets/booker-brody/mascot/booker-vistas-640.webp" height="150" alt="">
</p>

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

MIT · Erstellt von [Maximiliano Olmos Sánchez](https://www.linkedin.com/in/maximiliano-olmos-sanchez/)
