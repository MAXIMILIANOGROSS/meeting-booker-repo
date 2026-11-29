<div align="center">

<p><a href="README.en.md"><img src="https://img.shields.io/badge/%F0%9F%87%AC%F0%9F%87%A7%20English-161B22?style=for-the-badge&labelColor=07132D" alt="English"></a> <a href="README.md"><img src="https://img.shields.io/badge/%F0%9F%87%AA%F0%9F%87%B8%20Espa%C3%B1ol-161B22?style=for-the-badge&labelColor=07132D" alt="Español"></a> <a href="README.de.md"><img src="https://img.shields.io/badge/%F0%9F%87%A9%F0%9F%87%AA%20Deutsch-161B22?style=for-the-badge&labelColor=07132D" alt="Deutsch"></a> <a href="README.pt.md"><img src="https://img.shields.io/badge/%F0%9F%87%B5%F0%9F%87%B9%20Portugu%C3%AAs-00D9FF?style=for-the-badge&labelColor=07132D" alt="Português"></a> <a href="README.zh.md"><img src="https://img.shields.io/badge/%F0%9F%87%A8%F0%9F%87%B3%20%E4%B8%AD%E6%96%87-161B22?style=for-the-badge&labelColor=07132D" alt="中文"></a> <a href="README.pl.md"><img src="https://img.shields.io/badge/%F0%9F%87%B5%F0%9F%87%B1%20Polski-161B22?style=for-the-badge&labelColor=07132D" alt="Polski"></a> <a href="README.ru.md"><img src="https://img.shields.io/badge/%F0%9F%87%B7%F0%9F%87%BA%20%D0%A0%D1%83%D1%81%D1%81%D0%BA%D0%B8%D0%B9-161B22?style=for-the-badge&labelColor=07132D" alt="Русский"></a></p>

</div>

<img src="docs/assets/ui/hero-pt.svg" alt="BOOKER BRODY" width="100%">

<p align="center">
  <img src="public/assets/booker-brody/brand/booker-original-1024.webp" width="220" alt="Booker">
</p>

<h1 align="center">Booker Brody</h1>

<p align="center">
  Encontra empresas que estão a contratar, redige a mensagem, cria um CV à medida de cada oferta e marca a reunião.<br>
  Tu aprovas e envias. Funciona no teu computador.
</p>

<p align="center">
  <img src="public/assets/booker-brody/scenes/portal.webp" width="240" alt="">
  <img src="public/assets/booker-brody/scenes/oficina.webp" width="240" alt="">
  <img src="public/assets/booker-brody/scenes/escribiendo.webp" width="240" alt="">
</p>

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

```bash
git clone https://github.com/MAXIMILIANOGROSS/meeting-booker-repo.git
cd meeting-booker-repo
npm install
cp .env.example .env
npm start
```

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
| `A porta 3000 já está em uso` | Já há outra cópia a correr. Fecha-a com `lsof -ti :3000 \| xargs kill` ou arranca noutra porta: `PORT=3001 npm start`. |
| Os botões não respondem | Abre as ferramentas do navegador (`Cmd+Opt+J`) → Console e vê o erro a vermelho. Recarrega com `Cmd+Shift+R`. |
| Aparece «Não foi possível falar com o servidor local» | O `npm start` parou. Volta a arrancá-lo; as alterações não guardadas são repetidas. |
| «O Ollama não está a correr» | Abre a app Ollama e confirma que descarregaste o modelo (`ollama pull qwen2.5:7b`). |
| «A IA não devolveu um JSON válido» | Acontece com modelos pequenos. Tenta de novo ou usa um modelo maior ou a IA na nuvem. |
| «Faltam SMTP_USER e SMTP_PASS» | Configura o e-mail no `.env` (ver acima). |

## Testes

```bash
npm install
npm test         # servidor, segurança, persistência e a página real (botões incluídos)
npm run check    # verificação de sintaxe
```

Os testes arrancam o servidor com uma IA e um buscador de ofertas simulados, abrem a página num navegador simulado ([jsdom](https://github.com/jsdom/jsdom)) e carregam nos botões de cada separador. O GitHub Actions corre-os a cada envio.

## Universo visual

<p align="center">
  <img src="public/assets/booker-brody/mascot/booker-saludando-360.webp" height="150" alt="">
  <img src="public/assets/booker-brody/mascot/booker-celebrando-360.webp" height="150" alt="">
  <img src="public/assets/booker-brody/mascot/booker-vistas-640.webp" height="150" alt="">
</p>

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

MIT · Criado por [Maximiliano Olmos Sánchez](https://www.linkedin.com/in/maximiliano-olmos-sanchez/)
