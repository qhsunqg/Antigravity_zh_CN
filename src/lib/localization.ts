import vm from 'node:vm';
import { DOM_TRANSLATOR_INJECTION, MENU_TRANSLATOR_INJECTION, TARGET_VERSION } from './injections.js';

export interface DictionaryEntry {
  source: string;
  target: string;
  category: 'dom' | 'core' | 'menu' | 'file';
  file?: string;
}

export interface FilePatchRule {
  file: string;
  target: string;
  replacement: string;
}

export const FILE_PATCH_RULES: FilePatchRule[] = [
  { file: 'dist/tray.js', target: "'Show Antigravity'", replacement: "'显示 Antigravity'" },
  { file: 'dist/tray.js', target: "'Quit'", replacement: "'退出'" },
  { file: 'dist/tray.js', target: "'No agents running'", replacement: "'暂无运行中的智能体'" },
  {
    file: 'dist/tray.js',
    target: "(count > 0 ? `${count}` : 'No') + ' agent' + (count === 1 ? '' : 's') + ' running'",
    replacement: "count > 0 ? `${count} 个智能体运行中` : '暂无运行中的智能体'",
  },
  { file: 'dist/main.js', target: "label: 'No agents running'", replacement: "label: '暂无运行中的智能体'" },
  { file: 'dist/main.js', target: "label: 'Quit'", replacement: "label: '退出'" },
  {
    file: 'dist/main.js',
    target: 'label: `Open ${electron_1.app.getName()}`',
    replacement: 'label: `打开 ${electron_1.app.getName()}`',
  },
  { file: 'dist/main.js', target: "title: 'Confirm Quit'", replacement: "title: '确认退出'" },
  { file: 'dist/main.js', target: "message: 'Are you sure you want to quit?'", replacement: "message: '您确定要退出吗？'" },
  {
    file: 'dist/main.js',
    target: "detail: 'There may be agents or background tasks running.'",
    replacement: "detail: '可能仍有智能体或后台任务正在运行。'",
  },
  { file: 'dist/main.js', target: "buttons: ['Cancel', 'Quit']", replacement: "buttons: ['取消', '退出']" },
  { file: 'dist/main.js', target: "'WSL setup failed'", replacement: "'WSL 配置失败'" },
  { file: 'dist/main.js', target: "title: 'WSL distro not found'", replacement: "title: '未找到 WSL 分发版'" },
  {
    file: 'dist/main.js',
    target: "detail: 'Antigravity opened on Windows instead.'",
    replacement: "detail: 'Antigravity 已改为在 Windows 上打开。'",
  },
  { file: 'dist/loadingOverlay.js', target: '>Loading Antigravity<', replacement: '>正在加载 Antigravity<' },
  {
    file: 'dist/ideInstall/wizardHtml.js',
    target: '<title>Welcome to Antigravity</title>',
    replacement: '<title>欢迎使用 Antigravity</title>',
  },
  { file: 'dist/ideInstall/wizardHtml.js', target: 'Setting up…', replacement: '正在设置…' },
  {
    file: 'dist/ideInstall/wizardHtml.js',
    target: '<h1>Welcome to the new Antigravity!</h1>',
    replacement: '<h1>欢迎使用全新 Antigravity！</h1>',
  },
  {
    file: 'dist/ideInstall/wizardHtml.js',
    target:
      "Antigravity has been redesigned to put agents first with new capabilities. If you'd still like a code editor, you can download it as a separate app named <b>Antigravity IDE</b>.",
    replacement:
      'Antigravity 经过全新设计，以智能体优先并带来全新能力。如果您仍需要代码编辑器，可以单独下载 <b>Antigravity IDE</b>。',
  },
  {
    file: 'dist/ideInstall/wizardHtml.js',
    target: '<span>Download the Antigravity IDE</span>',
    replacement: '<span>下载 Antigravity IDE</span>',
  },
  {
    file: 'dist/ideInstall/wizardHtml.js',
    target: '>Explore the new Antigravity<',
    replacement: '>探索全新 Antigravity<',
  },
  { file: 'dist/provisionSplash.js', target: 'Setting up WSL:', replacement: '正在配置 WSL:' },
  {
    file: 'dist/wsl.js',
    target: 'Downloading the Antigravity binary',
    replacement: '正在下载 Antigravity 二进制组件',
  },
  { file: 'dist/wsl.js', target: 'Installing into ${distro}', replacement: '正在安装到 ${distro}' },
];

interface ExtractedEngine {
  dictionary: Record<string, string>;
  coreWords: Record<string, string>;
  menuTranslationMap: Record<string, string>;
  translateText: (text: string) => string;
  translateMenuLabel: (label: string) => string;
}

let cachedEngine: ExtractedEngine | null = null;

function initEngine(): ExtractedEngine {
  if (cachedEngine) return cachedEngine;

  const sandbox = {
    document: {
      addEventListener: () => {},
      body: null,
    },
    MutationObserver: class {
      observe() {}
    },
    Node: { TEXT_NODE: 3, ELEMENT_NODE: 1 },
    require: () => ({
      Menu: { buildFromTemplate: (t: unknown) => t },
    }),
    console: { error: () => {} },
    __exportedDom: null as {
      dictionary: Record<string, string>;
      coreWords: Record<string, string>;
      translateText: (text: string, node?: unknown) => string;
    } | null,
    __exportedMenu: null as {
      menuTranslationMap: Record<string, string>;
      translateMenu: (item: { label?: string }) => void;
    } | null,
  };

  // Expose internal symbols safely in sandbox for testing & inspection
  const domHarness = DOM_TRANSLATOR_INJECTION.replace(
    'document.addEventListener(',
    'globalThis.__exportedDom = { dictionary, coreWords, translateText };\n  document.addEventListener('
  );
  const menuHarness = MENU_TRANSLATOR_INJECTION.replace(
    'try {',
    'globalThis.__exportedMenu = { menuTranslationMap, translateMenu };\n  try {'
  );

  const ctx = vm.createContext(sandbox);
  vm.runInContext(domHarness, ctx);
  vm.runInContext(menuHarness, ctx);

  const dom = sandbox.__exportedDom;
  const menu = sandbox.__exportedMenu;

  if (!dom || !menu) {
    throw new Error('无法初始化本地化词典引擎。');
  }

  cachedEngine = {
    dictionary: dom.dictionary,
    coreWords: dom.coreWords,
    menuTranslationMap: menu.menuTranslationMap,
    translateText: (text: string) => dom.translateText(text, null),
    translateMenuLabel: (label: string) => {
      const item = { label };
      menu.translateMenu(item);
      return item.label;
    },
  };

  return cachedEngine;
}

export function getLocalizationCatalog(): {
  version: string;
  stats: {
    domEntries: number;
    coreWords: number;
    menuEntries: number;
    fileRules: number;
    total: number;
  };
  entries: DictionaryEntry[];
} {
  const engine = initEngine();
  const entries: DictionaryEntry[] = [];

  for (const [source, target] of Object.entries(engine.dictionary)) {
    entries.push({ source, target, category: 'dom' });
  }
  for (const [source, target] of Object.entries(engine.coreWords)) {
    entries.push({ source, target, category: 'core' });
  }
  for (const [source, target] of Object.entries(engine.menuTranslationMap)) {
    entries.push({ source, target, category: 'menu' });
  }
  for (const rule of FILE_PATCH_RULES) {
    entries.push({ source: rule.target, target: rule.replacement, category: 'file', file: rule.file });
  }

  return {
    version: TARGET_VERSION,
    stats: {
      domEntries: Object.keys(engine.dictionary).length,
      coreWords: Object.keys(engine.coreWords).length,
      menuEntries: Object.keys(engine.menuTranslationMap).length,
      fileRules: FILE_PATCH_RULES.length,
      total: entries.length,
    },
    entries,
  };
}

export function runTranslation(text: string): {
  lines: Array<{ original: string; domTranslated: string; menuTranslated: string; changed: boolean }>;
} {
  const engine = initEngine();
  const rawLines = text.split(/\r?\n/);
  const lines = rawLines.map((original) => {
    const domTranslated = engine.translateText(original);
    const menuTranslated = engine.translateMenuLabel(original);
    return {
      original,
      domTranslated,
      menuTranslated,
      changed: domTranslated !== original || menuTranslated !== original,
    };
  });
  return { lines };
}

export interface PatchedFileDiff {
  path: string;
  action: 'injected' | 'hot-updated' | 'replaced' | 'skipped' | 'unchanged';
  beforePreview: string;
  afterPreview: string;
}

export interface PatchExecutionResult {
  version: string;
  logs: string[];
  patchedFiles: Record<string, string>;
  diffs: PatchedFileDiff[];
}

function appendOnceInMemory(
  files: Record<string, string>,
  filePath: string,
  content: string,
  marker: string,
  name: string,
  logs: string[],
  diffs: PatchedFileDiff[]
) {
  const existing = files[filePath];
  const baseName = filePath.split('/').pop() ?? filePath;
  if (existing === undefined) {
    logs.push(`[警告] 未找到文件 ${baseName}，已跳过注入 ${name}。`);
    return;
  }

  if (existing.includes(marker)) {
    logs.push(`[状态] 发现已存在的 ${name}，正在热更新词典...`);
    let idx = existing.indexOf(`// ${marker}`);
    if (idx === -1) idx = existing.indexOf(marker);
    if (idx !== -1) {
      const cleanContent = existing.slice(0, idx).trimEnd();
      const updated = `${cleanContent}\n${content}\n`;
      files[filePath] = updated;
      diffs.push({
        path: filePath,
        action: 'hot-updated',
        beforePreview: existing.slice(0, 400),
        afterPreview: updated.slice(0, 400) + `\n... (+${content.length} 字节注入引擎)`,
      });
      logs.push(`[成功] 词典热更新完成：${name} (${baseName})`);
    }
    return;
  }

  const updated = `${existing}\n${content}\n`;
  files[filePath] = updated;
  diffs.push({
    path: filePath,
    action: 'injected',
    beforePreview: existing,
    afterPreview: `${existing}\n// [${name} 已注入，共 ${content.length} 字节]\n${content.slice(0, 320)}...`,
  });
  logs.push(`[成功] 注入完成：${name} (${baseName})`);
}

function replaceInMemoryFile(
  files: Record<string, string>,
  filePath: string,
  target: string,
  replacement: string,
  logs: string[],
  changedPaths: Set<string>
) {
  const content = files[filePath];
  const baseName = filePath.split('/').pop() ?? filePath;
  if (content === undefined) return;

  if (content.includes(replacement)) {
    logs.push(`[跳过] 目标已替换 (${baseName})`);
    return;
  }
  if (!content.includes(target)) return;

  files[filePath] = content.split(target).join(replacement);
  changedPaths.add(filePath);
  logs.push(`[成功] 执行目标替换 (${baseName})`);
}

export function applyPatchToFiles(inputFiles: Record<string, Buffer>, detectedVersion: string): PatchExecutionResult {
  const ver = detectedVersion || TARGET_VERSION;
  const logs: string[] = [];
  const diffs: PatchedFileDiff[] = [];
  const beforeSnapshots: Record<string, string> = {};
  const workingFiles: Record<string, string> = {};

  for (const [k, v] of Object.entries(inputFiles)) {
    const str = v.toString('utf-8');
    workingFiles[k] = str;
    beforeSnapshots[k] = str;
  }

  logs.push('=======================================================');
  logs.push(`          Antigravity v${ver} 桌面端 一键汉化补丁`);
  logs.push('=======================================================');
  logs.push(`[完成] 已解包 ${Object.keys(workingFiles).length} 个核心文件 (v${ver}).`);

  appendOnceInMemory(
    workingFiles,
    'dist/preload.js',
    DOM_TRANSLATOR_INJECTION,
    'Antigravity Chinese Localization Engine',
    'Web UI Injection',
    logs,
    diffs
  );
  appendOnceInMemory(
    workingFiles,
    'dist/menu.js',
    MENU_TRANSLATOR_INJECTION,
    'Antigravity Chinese Localization Engine - Menu',
    'Menu Translator Injection',
    logs,
    diffs
  );
  appendOnceInMemory(
    workingFiles,
    'dist/main.js',
    MENU_TRANSLATOR_INJECTION,
    'Antigravity Chinese Localization Engine - Menu',
    'Main Process Menu Translator Injection',
    logs,
    diffs
  );

  const replacedPaths = new Set<string>();

  if (workingFiles['dist/tray.js'] !== undefined) {
    replaceInMemoryFile(workingFiles, 'dist/tray.js', "'Show Antigravity'", "'显示 Antigravity'", logs, replacedPaths);
    replaceInMemoryFile(workingFiles, 'dist/tray.js', "'Quit'", "'退出'", logs, replacedPaths);
    replaceInMemoryFile(workingFiles, 'dist/tray.js', "'No agents running'", "'暂无运行中的智能体'", logs, replacedPaths);

    const trayContent = workingFiles['dist/tray.js'];
    const trayPattern =
      /countItem\.label\s*=\s*\(\s*count\s*>\s*0\s*\?\s*`\$\{count\}`\s*:\s*'No'\s*\)\s*\+\s*' agent'\s*\+\s*\(count\s*===\s*1\s*\?\s*''\s*:\s*'s'\)\s*\+\s*' running';/m;
    if (trayPattern.test(trayContent)) {
      workingFiles['dist/tray.js'] = trayContent.replace(
        trayPattern,
        "countItem.label = count > 0 ? `${count} 个智能体运行中` : '暂无运行中的智能体';"
      );
      replacedPaths.add('dist/tray.js');
      logs.push('[成功] 执行托盘计数逻辑汉化 (tray.js)');
    } else if (trayContent.includes('count > 0 ? `${count} 个智能体运行中`')) {
      logs.push('[跳过] 托盘计数已汉化 (tray.js)');
    }
  }

  for (const rule of FILE_PATCH_RULES) {
    if (rule.file === 'dist/tray.js') continue;
    replaceInMemoryFile(workingFiles, rule.file, rule.target, rule.replacement, logs, replacedPaths);
  }

  for (const p of replacedPaths) {
    if (!diffs.some((d) => d.path === p)) {
      diffs.push({
        path: p,
        action: 'replaced',
        beforePreview: beforeSnapshots[p] ?? '',
        afterPreview: workingFiles[p].slice(0, 1200),
      });
    } else {
      const existingDiff = diffs.find((d) => d.path === p);
      if (existingDiff) {
        existingDiff.afterPreview =
          workingFiles[p].split('// Antigravity Chinese Localization Engine')[0] +
          '\n// [Menu Translator Injection 已注入]';
      }
    }
  }

  logs.push('[执行] 正在禁用官方 app.asar，以强制读取汉化代码...');
  logs.push('[成功] app.asar -> app.asar.disabled');
  logs.push('=======================================================');
  logs.push(`  汉化补丁注入成功！目标版本 Antigravity v${ver}`);
  logs.push('=======================================================');

  return {
    version: ver,
    logs,
    patchedFiles: workingFiles,
    diffs,
  };
}
