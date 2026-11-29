const test = require('node:test'), assert = require('node:assert'), os = require('os'), path = require('path'), fs = require('fs');
const { createApp } = require('../server');
async function arrancar() {
  const dir = fs.mkdtempSync(path.join(os.tmpdir(), 'bb-aj-'));
  const app = createApp({ quiet: true, env: { PORT: '0', DATA_FILE: path.join(dir, 'data.json'), OLLAMA_URL: 'http://127.0.0.1:1', PROVIDER: 'ollama' } });
  const port = await app.start();
  return { app, base: 'http://127.0.0.1:' + port, dir };
}
const J = { 'content-type': 'application/json' };
test('ajustes: la clave se guarda con permisos 600 y nunca se devuelve entera', async () => {
  const { app, base, dir } = await arrancar();
  try {
    const r = await fetch(base + '/api/settings', { method: 'POST', headers: J, body: JSON.stringify({ provider: 'anthropic', key: 'sk-test-1234567890' }) });
    const txt = await r.text();
    assert.equal(r.status, 200); assert.ok(!txt.includes('sk-test-1234567890'));
    const g = await (await fetch(base + '/api/settings')).json();
    assert.equal(g.provider, 'anthropic'); assert.equal(g.hasKey, true); assert.equal(g.keyHint, '....7890');
    const st = fs.statSync(path.join(dir, 'ajustes.json'));
    if (process.platform !== 'win32') assert.equal((st.mode & 0o777).toString(8), '600'); // Windows no usa permisos POSIX
  } finally { await app.stop(); }
});
test('ajustes: proveedor no valido da 400', async () => {
  const { app, base } = await arrancar();
  try {
    const r = await fetch(base + '/api/settings', { method: 'POST', headers: J, body: JSON.stringify({ provider: 'otro' }) });
    assert.equal(r.status, 400);
  } finally { await app.stop(); }
});
test('motores: con Ollama apagado lo dice sin fallar', async () => {
  const { app, base } = await arrancar();
  try {
    const j = await (await fetch(base + '/api/engines')).json();
    assert.equal(j.server, true); assert.equal(j.ollama, false); assert.equal(j.model, false);
  } finally { await app.stop(); }
});
