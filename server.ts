import express from 'express';
import fs from 'node:fs';
import path from 'node:path';
import { createServer as createViteServer } from 'vite';
import { buildAsar, createSampleAsar, createSampleFiles, parseAsar } from './src/lib/asar.js';
import { DOM_TRANSLATOR_INJECTION, MENU_TRANSLATOR_INJECTION, TARGET_VERSION } from './src/lib/injections.js';
import { applyPatchToFiles, getLocalizationCatalog, runTranslation } from './src/lib/localization.js';

interface WorkspaceState {
  status: 'original' | 'patched';
  version: string;
  hasAsar: boolean;
  hasDisabledAsar: boolean;
  hasUnpackedDir: boolean;
  unpackedFiles: string[];
  lastLogs: string[];
  updatedAt: string;
}

const sampleFiles = createSampleFiles(TARGET_VERSION);

const workspaceState: WorkspaceState = {
  status: 'original',
  version: TARGET_VERSION,
  hasAsar: true,
  hasDisabledAsar: false,
  hasUnpackedDir: false,
  unpackedFiles: [],
  lastLogs: [
    `[状态] 检测到官方原版核心包: resources/app.asar (Antigravity v${TARGET_VERSION})`,
    '[提示] 点击「一键注入汉化补丁」可执行解包、引擎注入与原包禁用。',
  ],
  updatedAt: new Date().toISOString(),
};

async function startServer() {
  const app = express();
  const port = Number(process.env.PORT) || 3000;

  app.use(express.json({ limit: '60mb' }));

  app.get('/api/health', (_req, res) => {
    res.json({ ok: true, targetVersion: TARGET_VERSION });
  });

  app.get('/api/state', (_req, res) => {
    res.json(workspaceState);
  });

  app.get('/api/dictionary', (req, res) => {
    const catalog = getLocalizationCatalog();
    const q = typeof req.query.q === 'string' ? req.query.q.trim().toLowerCase() : '';
    const category = typeof req.query.category === 'string' ? req.query.category : 'all';

    let filtered = catalog.entries;
    if (category !== 'all') {
      filtered = filtered.filter((e) => e.category === category);
    }
    if (q) {
      filtered = filtered.filter(
        (e) =>
          e.source.toLowerCase().includes(q) ||
          e.target.toLowerCase().includes(q) ||
          (e.file && e.file.toLowerCase().includes(q))
      );
    }

    res.json({
      version: catalog.version,
      stats: catalog.stats,
      totalFiltered: filtered.length,
      entries: filtered.slice(0, 300),
    });
  });

  app.post('/api/translate', (req, res) => {
    const text = typeof req.body?.text === 'string' ? req.body.text : '';
    const result = runTranslation(text);
    res.json(result);
  });

  app.get('/api/sample-asar', (_req, res) => {
    const buf = createSampleAsar(TARGET_VERSION);
    res.setHeader('Content-Type', 'application/octet-stream');
    res.setHeader('Content-Disposition', `attachment; filename="app-v${TARGET_VERSION}-sample.asar"`);
    res.send(buf);
  });

  app.post('/api/patch', (req, res) => {
    try {
      let asarBuffer: Buffer;
      const base64 = typeof req.body?.asarBase64 === 'string' ? req.body.asarBase64 : '';

      if (base64) {
        asarBuffer = Buffer.from(base64, 'base64');
      } else {
        asarBuffer = createSampleAsar(TARGET_VERSION);
      }

      const parsed = parseAsar(asarBuffer);
      const patchResult = applyPatchToFiles(parsed.files, parsed.version);
      const patchedAsarBuf = buildAsar(patchResult.patchedFiles);

      workspaceState.status = 'patched';
      workspaceState.version = patchResult.version;
      workspaceState.hasAsar = false;
      workspaceState.hasDisabledAsar = true;
      workspaceState.hasUnpackedDir = true;
      workspaceState.unpackedFiles = Object.keys(patchResult.patchedFiles).sort();
      workspaceState.lastLogs = patchResult.logs;
      workspaceState.updatedAt = new Date().toISOString();

      res.json({
        ok: true,
        state: workspaceState,
        version: patchResult.version,
        fileCount: Object.keys(patchResult.patchedFiles).length,
        diffs: patchResult.diffs,
        logs: patchResult.logs,
        patchedAsarBase64: patchedAsarBuf.toString('base64'),
      });
    } catch (err) {
      const message = err instanceof Error ? err.message : '补丁解析或注入失败';
      res.status(400).json({ ok: false, error: message });
    }
  });

  app.post('/api/restore', (_req, res) => {
    const ver = workspaceState.version || TARGET_VERSION;
    const logs: string[] = [
      '=======================================================',
      `          Antigravity v${ver} 桌面端 纯净版还原工具`,
      '=======================================================',
      '正在为您关闭 Antigravity 程序...',
    ];

    let restored = false;

    if (workspaceState.hasDisabledAsar) {
      logs.push('[执行] 找到已禁用的原始语言包: app.asar.disabled');
      logs.push('正在恢复官方原版核心...');
      workspaceState.hasDisabledAsar = false;
      workspaceState.hasAsar = true;
      logs.push('[成功] 语言包已恢复: app.asar.disabled -> app.asar');
      restored = true;
    }

    if (workspaceState.hasUnpackedDir) {
      logs.push('[执行] 正在清理解包的汉化目录...');
      workspaceState.hasUnpackedDir = false;
      workspaceState.unpackedFiles = [];
      logs.push('[成功] 已清理解包目录 (resources/app)');
      restored = true;
    }

    if (restored) {
      logs.push('=======================================================');
      logs.push(`  还原成功！已恢复为纯净版 Antigravity v${ver}`);
      logs.push('=======================================================');
    } else {
      logs.push('[状态] 未发现已禁用的语言包 (app.asar.disabled) 或解包目录。');
      logs.push('软件当前已经是官方纯净版状态。');
      logs.push('=======================================================');
    }

    workspaceState.status = 'original';
    workspaceState.lastLogs = logs;
    workspaceState.updatedAt = new Date().toISOString();

    res.json({
      ok: true,
      restored,
      state: workspaceState,
      logs,
      sampleFileCount: Object.keys(sampleFiles).length,
    });
  });

  app.get('/api/download/:target', (req, res) => {
    const target = req.params.target;
    const rootDir = process.cwd();

    if (target === 'patcher.py') {
      const filePath = path.join(rootDir, 'Antigravity-Patcher.py');
      if (fs.existsSync(filePath)) {
        res.setHeader('Content-Type', 'text/x-python; charset=utf-8');
        res.setHeader('Content-Disposition', 'attachment; filename="Antigravity-Patcher.py"');
        return res.send(fs.readFileSync(filePath, 'utf-8'));
      }
      return res.status(404).json({ error: 'Antigravity-Patcher.py not found' });
    }

    if (target === 'restore.py') {
      const filePath = path.join(rootDir, 'Restore.py');
      if (fs.existsSync(filePath)) {
        res.setHeader('Content-Type', 'text/x-python; charset=utf-8');
        res.setHeader('Content-Disposition', 'attachment; filename="Restore.py"');
        return res.send(fs.readFileSync(filePath, 'utf-8'));
      }
      return res.status(404).json({ error: 'Restore.py not found' });
    }

    if (target === 'preload.js') {
      res.setHeader('Content-Type', 'application/javascript; charset=utf-8');
      res.setHeader('Content-Disposition', 'attachment; filename="preload-zh_CN.js"');
      return res.send(DOM_TRANSLATOR_INJECTION);
    }

    if (target === 'menu.js') {
      res.setHeader('Content-Type', 'application/javascript; charset=utf-8');
      res.setHeader('Content-Disposition', 'attachment; filename="menu-zh_CN.js"');
      return res.send(MENU_TRANSLATOR_INJECTION);
    }

    return res.status(404).json({ error: 'Unknown download target' });
  });

  if (process.env.NODE_ENV === 'production') {
    const distDir = path.join(process.cwd(), 'dist');
    app.use(express.static(distDir));
    app.get('*', (_req, res) => {
      res.sendFile(path.join(distDir, 'index.html'));
    });
  } else {
    const vite = await createViteServer({
      server: { middlewareMode: true },
      appType: 'spa',
    });
    app.use(vite.middlewares);
  }

  app.listen(port, '0.0.0.0', () => {
    console.log(`[Antigravity zh_CN] Server listening on http://0.0.0.0:${port} (Target v${TARGET_VERSION})`);
  });
}

startServer().catch((err) => {
  console.error('Failed to start server:', err);
  process.exit(1);
});
