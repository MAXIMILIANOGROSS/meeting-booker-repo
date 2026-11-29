const { app, BrowserWindow, shell } = require('electron');
const path = require('path');
if (!app.requestSingleInstanceLock()) { app.quit(); }
let win = null, srv = null;
async function abrir() {
  const { createApp } = require('../server');
  srv = createApp({ quiet: true, env: { PORT: '0', DATA_FILE: path.join(app.getPath('userData'), 'data.json') } });  // la IA por defecto es Ollama (gratis); en Ajustes se puede cambiar
  const port = await srv.start();
  const base = 'http://127.0.0.1:' + port;
  win = new BrowserWindow({ width: 1200, height: 820, title: 'Booker Brody', icon: path.join(__dirname, '..', 'public', 'assets', 'booker-brody', 'icons', 'booker-icon-256.png'), backgroundColor: '#0b1a2e', webPreferences: { contextIsolation: true, nodeIntegration: false, sandbox: true } });
  win.setMenuBarVisibility(false);
  win.webContents.setWindowOpenHandler(({ url }) => { if (/^https?:/.test(url)) shell.openExternal(url); return { action: 'deny' }; });
  win.webContents.on('will-navigate', (e, url) => { if (!url.startsWith(base)) { e.preventDefault(); if (/^https?:/.test(url)) shell.openExternal(url); } });
  await win.loadURL(base + '/');
}
app.whenReady().then(abrir).catch(e => { console.error(e); app.quit(); });
app.on('second-instance', () => { if (win) { if (win.isMinimized()) win.restore(); win.focus(); } });
app.on('window-all-closed', () => app.quit());
app.on('before-quit', () => { try { srv && srv.stop(); } catch (e) {} });
