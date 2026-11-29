<div align="center">

<p><a href="README.en.md"><img src="https://img.shields.io/badge/%F0%9F%87%AC%F0%9F%87%A7%20English-161B22?style=for-the-badge&labelColor=07132D" alt="English"></a> <a href="README.md"><img src="https://img.shields.io/badge/%F0%9F%87%AA%F0%9F%87%B8%20Espa%C3%B1ol-161B22?style=for-the-badge&labelColor=07132D" alt="Español"></a> <a href="README.de.md"><img src="https://img.shields.io/badge/%F0%9F%87%A9%F0%9F%87%AA%20Deutsch-161B22?style=for-the-badge&labelColor=07132D" alt="Deutsch"></a> <a href="README.pt.md"><img src="https://img.shields.io/badge/%F0%9F%87%B5%F0%9F%87%B9%20Portugu%C3%AAs-161B22?style=for-the-badge&labelColor=07132D" alt="Português"></a> <a href="README.zh.md"><img src="https://img.shields.io/badge/%F0%9F%87%A8%F0%9F%87%B3%20%E4%B8%AD%E6%96%87-161B22?style=for-the-badge&labelColor=07132D" alt="中文"></a> <a href="README.pl.md"><img src="https://img.shields.io/badge/%F0%9F%87%B5%F0%9F%87%B1%20Polski-00D9FF?style=for-the-badge&labelColor=07132D" alt="Polski"></a> <a href="README.ru.md"><img src="https://img.shields.io/badge/%F0%9F%87%B7%F0%9F%87%BA%20%D0%A0%D1%83%D1%81%D1%81%D0%BA%D0%B8%D0%B9-161B22?style=for-the-badge&labelColor=07132D" alt="Русский"></a></p>

</div>

<img src="docs/assets/ui/hero-pl.svg" alt="BOOKER BRODY" width="100%">

<p align="center">
  <img src="public/assets/booker-brody/brand/booker-original-1024.webp" width="220" alt="Booker">
</p>

<h1 align="center">Booker Brody</h1>

<p align="center">
  Znajduje firmy, które zatrudniają, pisze wiadomość, tworzy CV dopasowane do każdej oferty i umawia spotkanie.<br>
  Ty zatwierdzasz i wysyłasz. Działa na twoim komputerze.
</p>

<p align="center">
  <img src="public/assets/booker-brody/scenes/portal.webp" width="240" alt="">
  <img src="public/assets/booker-brody/scenes/oficina.webp" width="240" alt="">
  <img src="public/assets/booker-brody/scenes/escribiendo.webp" width="240" alt="">
</p>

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

```bash
git clone https://github.com/MAXIMILIANOGROSS/meeting-booker-repo.git
cd meeting-booker-repo
npm install
cp .env.example .env
npm start
```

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
| `Port 3000 jest już zajęty` | Działa już inna kopia. Zamknij ją przez `lsof -ti :3000 \| xargs kill` albo uruchom na innym porcie: `PORT=3001 npm start`. |
| Przyciski nie reagują | Otwórz narzędzia przeglądarki (`Cmd+Opt+J`) → Console i sprawdź czerwony błąd. Przeładuj przez `Cmd+Shift+R`. |
| Pojawia się „Nie udało się połączyć z lokalnym serwerem” | `npm start` się zatrzymał. Uruchom go ponownie; niezapisane zmiany zostaną ponowione. |
| „Ollama nie działa” | Otwórz aplikację Ollama i sprawdź, czy model jest pobrany (`ollama pull qwen2.5:7b`). |
| „AI nie zwróciła poprawnego JSON” | Zdarza się przy małych modelach. Spróbuj ponownie lub użyj większego modelu albo AI w chmurze. |
| „Brak SMTP_USER i SMTP_PASS” | Skonfiguruj e-mail w `.env` (patrz wyżej). |

## Testy

```bash
npm install
npm test         # serwer, bezpieczeństwo, zapis danych i prawdziwa strona (z przyciskami)
npm run check    # sprawdzenie składni
```

Testy uruchamiają serwer z symulowaną AI i symulowaną wyszukiwarką ofert, otwierają stronę w symulowanej przeglądarce ([jsdom](https://github.com/jsdom/jsdom)) i klikają przyciski w każdej zakładce. GitHub Actions uruchamia je przy każdym pushu.

## Wizualny świat

<p align="center">
  <img src="public/assets/booker-brody/mascot/booker-saludando-360.webp" height="150" alt="">
  <img src="public/assets/booker-brody/mascot/booker-celebrando-360.webp" height="150" alt="">
  <img src="public/assets/booker-brody/mascot/booker-vistas-640.webp" height="150" alt="">
</p>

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

MIT · Stworzone przez [Maximiliano Olmos Sánchez](https://www.linkedin.com/in/maximiliano-olmos-sanchez/)
