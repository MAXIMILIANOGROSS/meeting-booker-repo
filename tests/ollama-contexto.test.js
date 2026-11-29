'use strict';
// Regresión: el CV se leía mal porque Ollama recibía el prompt con su contexto por defecto (2048-4096 tokens)
// y cortaba el principio del mensaje (las instrucciones). Ahora el servidor pide un contexto amplio.
const { test, after } = require('node:test');
const assert = require('node:assert/strict');
const http = require('http'), fs = require('fs'), os = require('os'), path = require('path');
const { createApp } = require('../server');

const tmp = fs.mkdtempSync(path.join(os.tmpdir(), 'ctx-'));
const prof = { name: 'Eva Prueba', title: 'Dev', email: '', phone: '', location: '', links: '', summary: 'x', skills: 'React', experience: 'Acme', education: '', languages: '', projects: '', preguntas: [] };

async function conIA(envExtra, fn) {
  const vistos = [];
  const fake = http.createServer((req, res) => {
    let b = ''; req.on('data', c => { b += c; });
    req.on('end', () => { vistos.push(JSON.parse(b)); res.writeHead(200, { 'content-type': 'application/json' }); res.end(JSON.stringify({ message: { content: JSON.stringify(prof) } })); });
  });
  await new Promise(r => fake.listen(0, '127.0.0.1', r));
  const app = createApp({ quiet: true, env: { PORT: '0', DATA_FILE: path.join(tmp, Math.random() + '.json'), OLLAMA_URL: `http://127.0.0.1:${fake.address().port}`, PROVIDER: 'ollama', ...envExtra } });
  const base = `http://127.0.0.1:${await app.start()}`;
  try { return await fn(base, vistos); } finally { await app.stop(); fake.close(); fake.closeAllConnections?.(); }
}
const leer = base => fetch(base + '/api/cv/parse', { method: 'POST', headers: { 'Content-Type': 'application/json', Origin: base },
  body: JSON.stringify({ text: 'Eva Prueba. Desarrolladora frontend con experiencia en React en Acme entre 2022 y 2024.', mode: 'notes' }) });

test('al leer un CV, Ollama recibe un contexto amplio, límite de respuesta y temperatura baja', () => conIA({}, async (base, vistos) => {
  assert.equal((await leer(base)).status, 200);
  const o = vistos.at(-1).options;
  assert.ok(o && o.num_ctx >= 8192, 'num_ctx debe ser al menos 8192');
  assert.ok(o.num_predict >= 1500, 'num_predict suficiente para el JSON completo');
  assert.ok(o.temperature <= 0.3, 'temperatura baja: más fiel al texto del CV');
}));

test('OLLAMA_NUM_CTX cambia el contexto, con límites razonables (2048 a 32768)', async () => {
  await conIA({ OLLAMA_NUM_CTX: '16384' }, async (base, vistos) => { await leer(base); assert.equal(vistos.at(-1).options.num_ctx, 16384); });
  await conIA({ OLLAMA_NUM_CTX: '999999' }, async (base, vistos) => { await leer(base); assert.equal(vistos.at(-1).options.num_ctx, 32768); });
  await conIA({ OLLAMA_NUM_CTX: '10' }, async (base, vistos) => { await leer(base); assert.equal(vistos.at(-1).options.num_ctx, 2048); });
});

after(() => fs.rmSync(tmp, { recursive: true, force: true }));
