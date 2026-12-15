import { TARGET_VERSION } from './injections.js';

export interface AsarFileNode {
  size?: number;
  offset?: string;
  files?: Record<string, AsarFileNode>;
}

export interface AsarHeader {
  files: Record<string, AsarFileNode>;
}

export interface ParsedAsar {
  header: AsarHeader;
  files: Record<string, Buffer>;
  version: string;
}

export function parseAsar(buffer: Buffer): ParsedAsar {
  if (buffer.length < 16) {
    throw new Error('无效的 ASAR 文件：文件大小不足 16 字节。');
  }

  const magic = buffer.readUInt32LE(0);
  const size = buffer.readUInt32LE(4);
  const _u1 = buffer.readUInt32LE(8);
  const headerSize = buffer.readUInt32LE(12);

  if (magic !== 4 || 16 + headerSize > buffer.length) {
    throw new Error('无效的 ASAR 文件头格式。');
  }

  const headerJson = buffer.subarray(16, 16 + headerSize).toString('utf-8');
  const header = JSON.parse(headerJson) as AsarHeader;
  const baseOffset = 8 + size;
  const files: Record<string, Buffer> = {};

  function extractNode(node: Record<string, AsarFileNode>, prefix: string) {
    for (const [name, info] of Object.entries(node)) {
      const relPath = prefix ? `${prefix}/${name}` : name;
      if (info.files) {
        extractNode(info.files, relPath);
      } else if (info.offset !== undefined && info.size !== undefined) {
        const start = baseOffset + Number(info.offset);
        const end = start + Number(info.size);
        if (end <= buffer.length) {
          files[relPath] = buffer.subarray(start, end);
        }
      }
    }
  }

  extractNode(header.files ?? {}, '');

  let version = TARGET_VERSION;
  if (files['package.json']) {
    try {
      const pkg = JSON.parse(files['package.json'].toString('utf-8')) as { version?: string };
      if (pkg.version) version = pkg.version;
    } catch {
      // ignore malformed package.json
    }
  }

  return { header, files, version };
}

export function buildAsar(fileMap: Record<string, Buffer | string>): Buffer {
  const header: AsarHeader = { files: {} };
  const chunks: Buffer[] = [];
  let currentOffset = 0;

  const sortedPaths = Object.keys(fileMap).sort();
  for (const relPath of sortedPaths) {
    const raw = fileMap[relPath];
    const buf = typeof raw === 'string' ? Buffer.from(raw, 'utf-8') : raw;
    const parts = relPath.split('/').filter(Boolean);
    let cursor = header.files;

    for (let i = 0; i < parts.length; i++) {
      const part = parts[i];
      if (i === parts.length - 1) {
        cursor[part] = {
          size: buf.length,
          offset: String(currentOffset),
        };
        chunks.push(buf);
        currentOffset += buf.length;
      } else {
        if (!cursor[part]) {
          cursor[part] = { files: {} };
        }
        if (!cursor[part].files) {
          cursor[part].files = {};
        }
        cursor = cursor[part].files!;
      }
    }
  }

  const headerJsonBuf = Buffer.from(JSON.stringify(header), 'utf-8');
  const headerSize = headerJsonBuf.length;
  const paddedJsonLen = Math.ceil(headerSize / 4) * 4;
  const size = 8 + paddedJsonLen;
  const u1 = size - 4;

  const headerPrefix = Buffer.alloc(16);
  headerPrefix.writeUInt32LE(4, 0);
  headerPrefix.writeUInt32LE(size, 4);
  headerPrefix.writeUInt32LE(u1, 8);
  headerPrefix.writeUInt32LE(headerSize, 12);

  const padding = Buffer.alloc(paddedJsonLen - headerSize, 0);
  return Buffer.concat([headerPrefix, headerJsonBuf, padding, ...chunks]);
}

export function createSampleFiles(version = TARGET_VERSION): Record<string, string> {
  return {
    'package.json': JSON.stringify(
      {
        name: 'antigravity',
        productName: 'Antigravity',
        version,
        main: 'dist/main.js',
      },
      null,
      2
    ),
    'dist/preload.js': `// Antigravity Electron Preload (${version})\nconst { contextBridge, ipcRenderer } = require('electron');\ncontextBridge.exposeInMainWorld('antigravity', {\n  version: '${version}',\n  send: (ch, data) => ipcRenderer.send(ch, data),\n});\n`,
    'dist/menu.js': `// Antigravity Application Menu (${version})\nconst { Menu } = require('electron');\nfunction buildAppMenu() {\n  return Menu.buildFromTemplate([\n    { label: 'File', submenu: [{ label: 'New Conversation' }, { label: 'New Window' }, { label: 'Settings' }, { label: 'Close Window' }] },\n    { label: 'Edit', submenu: [{ label: 'Undo' }, { label: 'Redo' }, { label: 'Cut' }, { label: 'Copy' }, { label: 'Paste' }, { label: 'Select All' }] },\n    { label: 'View', submenu: [{ label: 'Toggle Sidebar' }, { label: 'Toggle Side Panel' }, { label: 'Zoom In' }, { label: 'Zoom Out' }, { label: 'Reset Zoom' }] },\n    { label: 'Help', submenu: [{ label: 'Docs' }, { label: 'Check for Updates' }, { label: 'Release Notes' }, { label: 'About Antigravity' }] }\n  ]);\n}\nmodule.exports = { buildAppMenu };\n`,
    'dist/tray.js': `// Antigravity System Tray (${version})\nfunction updateTrayMenu(count, tray) {\n  const countItem = { label: '' };\n  countItem.label = (count > 0 ? \`\${count}\` : 'No') + ' agent' + (count === 1 ? '' : 's') + ' running';\n  const template = [\n    countItem,\n    { label: 'Show Antigravity' },\n    { label: 'Quit' }\n  ];\n  return template;\n}\nmodule.exports = { updateTrayMenu };\n`,
    'dist/main.js': `// Antigravity Main Process (${version})\nconst electron_1 = require('electron');\nfunction getTrayItems() {\n  return [\n    { label: 'No agents running' },\n    { label: \`Open \${electron_1.app.getName()}\` },\n    { label: 'Quit' }\n  ];\n}\nfunction getConfirmQuitDialog() {\n  return {\n    title: 'Confirm Quit',\n    message: 'Are you sure you want to quit?',\n    detail: 'There may be agents or background tasks running.',\n    buttons: ['Cancel', 'Quit']\n  };\n}\nfunction getWslErrorDialog() {\n  return {\n    type: 'WSL setup failed',\n    title: 'WSL distro not found',\n    detail: 'Antigravity opened on Windows instead.'\n  };\n}\nmodule.exports = { getTrayItems, getConfirmQuitDialog, getWslErrorDialog };\n`,
    'dist/loadingOverlay.js': `// Loading Overlay (${version})\nmodule.exports = '<div class="splash"><span>Loading Antigravity</span></div>';\n`,
    'dist/ideInstall/wizardHtml.js': `// IDE Install Wizard (${version})\nmodule.exports = \`<html><head><title>Welcome to Antigravity</title></head><body><p>Setting up…</p><h1>Welcome to the new Antigravity!</h1><p>Antigravity has been redesigned to put agents first with new capabilities. If you'd still like a code editor, you can download it as a separate app named <b>Antigravity IDE</b>.</p><button><span>Download the Antigravity IDE</span></button><button>Explore the new Antigravity</button></body></html>\`;\n`,
    'dist/provisionSplash.js': `// WSL Provision Splash (${version})\nfunction renderWslStatus(distro) {\n  return \`Setting up WSL: \${distro}\`;\n}\nmodule.exports = { renderWslStatus };\n`,
    'dist/wsl.js': `// WSL Bridge (${version})\nfunction installWsl(distro) {\n  console.log('Downloading the Antigravity binary');\n  console.log(\`Installing into \${distro}\`);\n}\nmodule.exports = { installWsl };\n`,
  };
}

export function createSampleAsar(version = TARGET_VERSION): Buffer {
  return buildAsar(createSampleFiles(version));
}
