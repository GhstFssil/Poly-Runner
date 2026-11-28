// The only things the game page may ask of the app: keep a backup file, read the latest one back, and check for and install the newest game from the Downloads page. The page cannot choose a file name, folder or address.
const { contextBridge, ipcRenderer } = require('electron');
contextBridge.exposeInMainWorld('polyrunner', {
  desktop: true,
  backup: (kind, text) => ipcRenderer.invoke('polyrunner-backup', String(kind), String(text)),
  restore: (kind) => ipcRenderer.invoke('polyrunner-restore', String(kind)),
  updateCheck: () => ipcRenderer.invoke('polyrunner-update-check'),
  updateInstall: () => ipcRenderer.invoke('polyrunner-update-install'),
});
