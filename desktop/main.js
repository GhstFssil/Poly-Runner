// Poly Runner: a thin desktop shell around the game. The game itself lives in a plain folder ("game") so it can be
// updated by pasting a new folder over the old one: no reinstall needed.
const { app, BrowserWindow, Menu, shell, dialog, ipcMain, net } = require('electron');
const os = require('os');
const { saveBackup, readLatest } = require('./backup');
const updater = require('./update');
const path = require('path');
const fs = require('fs');

app.commandLine.appendSwitch('no-sandbox');   // Ubuntu's setuid sandbox helper is usually not set up for a home-folder install, and this is a local, offline game

app.setPath('userData', path.join(app.getPath('appData'), 'PolyRunner'));   // a plain, predictable folder name: ~/.config/PolyRunner

// One copy at a time: two copies sharing one storage folder can corrupt it, and the app then throws the storage away (that is how saved layouts were lost once).
// A second launch just brings the first window to the front.
let win;
const gotLock = app.requestSingleInstanceLock();
if (!gotLock) app.quit();
app.on('second-instance', () => { if (win) { if (win.isMinimized()) win.restore(); win.show(); win.focus(); } });

const backupDir = () => path.join(os.homedir(), 'PolyRunner', 'layouts');   // automatic file backups of the Path Editor's layout and presets, outside the app's own storage
ipcMain.handle('polyrunner-backup', (e, kind, text) => { try { return saveBackup(backupDir(), kind, text); } catch (err) { return { error: String(err && err.message || err) }; } });
ipcMain.handle('polyrunner-restore', (e, kind) => { try { return readLatest(backupDir(), kind); } catch (err) { return null; } });

const bundled = path.join(__dirname, 'game');                       // the copy that ships inside the app
const userGame = () => path.join(app.getPath('userData'), 'game');  // ~/.config/PolyRunner/game: if it holds an index.html, it wins

function gameDir() {
  return fs.existsSync(path.join(userGame(), 'index.html')) ? userGame() : bundled;
}

// The Update button: the page asks what the Downloads page has, then asks for it to be installed. The app alone picks the address and the folder.
ipcMain.handle('polyrunner-update-check', async () => { try { return await updater.latest(net.fetch); } catch (err) { return { error: String(err && err.message || err) }; } });
ipcMain.handle('polyrunner-update-install', async () => {
  try {
    const l = await updater.latest(net.fetch), buf = await updater.download(net.fetch, l.game.name);
    const n = updater.install(buf, userGame());
    setTimeout(() => { if (win) win.loadFile(path.join(gameDir(), 'index.html')); }, 600);   // a moment for the page to say it is done
    return { ok: true, version: l.version, files: n };
  } catch (err) { return { error: String(err && err.message || err) }; }
});

function copyDir(src, dst) {
  fs.mkdirSync(dst, { recursive: true });
  for (const e of fs.readdirSync(src, { withFileTypes: true })) {
    const s = path.join(src, e.name), d = path.join(dst, e.name);
    if (e.isDirectory()) copyDir(s, d); else fs.copyFileSync(s, d);
  }
}

function openGameFolder() {
  const dir = userGame();
  if (!fs.existsSync(path.join(dir, 'index.html'))) copyDir(bundled, dir);   // first time: start from the built-in copy so there is something to replace
  shell.openPath(dir);
}

function createWindow() {
  win = new BrowserWindow({
    width: 1280, height: 800, backgroundColor: '#000000', title: 'Poly Runner', autoHideMenuBar: true,
    icon: path.join(__dirname, 'icon.png'),
    webPreferences: { contextIsolation: true, nodeIntegration: false, backgroundThrottling: false, preload: path.join(__dirname, 'preload.js') },
  });
  win.loadFile(path.join(gameDir(), 'index.html'));
  win.webContents.on('before-input-event', (e, input) => {
    if (input.type === 'keyDown' && input.key === 'F11') { win.setFullScreen(!win.isFullScreen()); e.preventDefault(); }
  });
}

function buildMenu() {
  Menu.setApplicationMenu(Menu.buildFromTemplate([
    { label: 'Game', submenu: [
      { label: 'Open game folder', click: openGameFolder },
      { label: 'Open backups folder', click: () => { const d = backupDir(); try { fs.mkdirSync(d, { recursive: true }); } catch (e) {} shell.openPath(d); } },
      { label: 'Reload', accelerator: 'F5',   // (Ctrl+R and Ctrl+L belong to the Rig Editor's mirror copies)
        click: () => win && win.loadFile(path.join(gameDir(), 'index.html')) },
      { label: 'Use built-in version', click: () => {
          const r = dialog.showMessageBoxSync(win, { type: 'question', buttons: ['Cancel', 'Rename update folder'], defaultId: 0, message: 'Rename the update folder so the game falls back to the built-in version?' });
          if (r === 1 && fs.existsSync(userGame())) { fs.renameSync(userGame(), userGame() + '-old-' + Date.now()); win.loadFile(path.join(bundled, 'index.html')); }
        } },
      { type: 'separator' },
      { label: 'Full screen', accelerator: 'F11', click: () => win && win.setFullScreen(!win.isFullScreen()) },
      { role: 'quit' },
    ] },
    { label: 'View', submenu: [{ role: 'toggleDevTools' }, { role: 'resetZoom' }, { role: 'zoomIn' }, { role: 'zoomOut' }] },
  ]));
}

if (gotLock) app.whenReady().then(() => { buildMenu(); createWindow(); });
app.on('window-all-closed', () => app.quit());
