const { contextBridge, ipcRenderer } = require('electron')

contextBridge.exposeInMainWorld('electronAPI', {
  // 在这里可以暴露一些安全的API给渲染进程
  platform: process.platform,
  versions: process.versions,
  
  // 示例：文件操作API
  selectFile: () => ipcRenderer.invoke('dialog:openFile'),
  
  // 示例：应用控制API
  minimizeWindow: () => ipcRenderer.invoke('window:minimize'),
  maximizeWindow: () => ipcRenderer.invoke('window:maximize'),
  closeWindow: () => ipcRenderer.invoke('window:close')
})