const { build } = require('vite')
const fs = require('fs')
const path = require('path')

// 构建渲染进程
async function buildRenderer() {
  console.log('构建渲染进程...')
  await build({
    configFile: 'vite.config.ts'
  })
}

// 复制Electron文件到dist目录
function copyElectronFiles() {
  console.log('复制Electron文件...')
  
  const distElectronDir = 'dist-electron'
  
  // 确保目录存在
  if (!fs.existsSync(distElectronDir)) {
    fs.mkdirSync(distElectronDir, { recursive: true })
  }
  
  // 复制主进程文件
  fs.copyFileSync('electron/main.js', path.join(distElectronDir, 'main.js'))
  fs.copyFileSync('electron/preload.js', path.join(distElectronDir, 'preload.js'))
}

async function main() {
  try {
    await buildRenderer()
    copyElectronFiles()
    
    console.log('构建完成!')
  } catch (error) {
    console.error('构建失败:', error)
    process.exit(1)
  }
}

main()