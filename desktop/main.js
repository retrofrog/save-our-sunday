const { app, BrowserWindow, Menu, session } = require('electron');
const path = require('path');

if (!app.requestSingleInstanceLock()) app.quit();
let win;

function open() {
  win = new BrowserWindow({
    width: 1280, height: 800, minWidth: 480, minHeight: 480, show: false,
    backgroundColor: '#2f6a3f', title: 'Save Our Sunday',
    webPreferences: { contextIsolation: true, nodeIntegration: false, sandbox: true },
  });
  win.once('ready-to-show', () => win.show());
  win.webContents.setWindowOpenHandler(() => ({ action: 'deny' }));
  win.webContents.on('will-navigate', e => e.preventDefault());
  win.webContents.on('before-input-event', (e, k) => {
    if (k.type === 'keyDown' && k.key === 'F11') { win.setFullScreen(!win.isFullScreen()); e.preventDefault(); }
  });
  win.loadFile(path.join(__dirname, 'app', 'index.html'));
}

app.whenReady().then(() => {
  Menu.setApplicationMenu(null);
  // The game is fully offline: refuse every network request and permission.
  session.defaultSession.webRequest.onBeforeRequest({ urls: ['http://*/*', 'https://*/*', 'ws://*/*', 'wss://*/*'] }, (_, cb) => cb({ cancel: true }));
  session.defaultSession.setPermissionRequestHandler((_, __, cb) => cb(false));
  open();
});
app.on('second-instance', () => { if (win) { if (win.isMinimized()) win.restore(); win.focus(); } });
app.on('window-all-closed', () => app.quit());
