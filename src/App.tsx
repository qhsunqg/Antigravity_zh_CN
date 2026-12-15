import React, { useEffect, useState } from 'react';
import {
  CheckCircle2,
  Code2,
  Download,
  FileArchive,
  FolderOpen,
  Languages,
  Play,
  RotateCcw,
  Search,
  Terminal,
  Upload,
} from 'lucide-react';

type TabKey = 'patcher' | 'translator' | 'dictionary' | 'scripts';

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

interface PatchedFileDiff {
  path: string;
  action: 'injected' | 'hot-updated' | 'replaced' | 'skipped' | 'unchanged';
  beforePreview: string;
  afterPreview: string;
}

interface DictionaryStats {
  domEntries: number;
  coreWords: number;
  menuEntries: number;
  fileRules: number;
  total: number;
}

interface DictionaryEntry {
  source: string;
  target: string;
  category: 'dom' | 'core' | 'menu' | 'file';
  file?: string;
}

interface TranslationLine {
  original: string;
  domTranslated: string;
  menuTranslated: string;
  changed: boolean;
}

const SAMPLE_TRANSLATE_INPUT = [
  'Welcome back, qhsunqg@gmail.com. Where should we pick up?',
  'Update Ready to Install',
  'Install Update',
  'Skip This Version',
  'Close Other Tabs',
  'Close Tabs to the Right',
  'Thinking effort',
  'Extra High',
  'Thinking for 12s',
  'Worked for 1m 24s',
  'Resets in 2d 5h 30m',
  'Modified in 3 projects',
  '99.2% of the customization budget is available.',
  'Toggle Side Panel',
  'Open Command Palette',
  'Compact the conversation now (summarize history to free up the context window).',
].join('\n');

export default function App() {
  const [activeTab, setActiveTab] = useState<TabKey>('patcher');
  const [state, setState] = useState<WorkspaceState | null>(null);
  const [logs, setLogs] = useState<string[]>([]);
  const [diffs, setDiffs] = useState<PatchedFileDiff[]>([]);
  const [patchedAsarBase64, setPatchedAsarBase64] = useState<string | null>(null);
  const [uploadedFileName, setUploadedFileName] = useState<string>('');
  const [uploadedBase64, setUploadedBase64] = useState<string>('');
  const [busy, setBusy] = useState<boolean>(false);
  const [errorMsg, setErrorMsg] = useState<string>('');

  // Translator tab state
  const [translateInput, setTranslateInput] = useState<string>(SAMPLE_TRANSLATE_INPUT);
  const [translateLines, setTranslateLines] = useState<TranslationLine[]>([]);

  // Dictionary tab state
  const [dictStats, setDictStats] = useState<DictionaryStats | null>(null);
  const [dictEntries, setDictEntries] = useState<DictionaryEntry[]>([]);
  const [dictFilteredCount, setDictFilteredCount] = useState<number>(0);
  const [dictQuery, setDictQuery] = useState<string>('');
  const [dictCategory, setDictCategory] = useState<string>('all');

  useEffect(() => {
    void fetchState();
    void fetchDictionary('', 'all');
    void runLiveTranslate(SAMPLE_TRANSLATE_INPUT);
  }, []);

  async function fetchState() {
    try {
      const res = await fetch('/api/state');
      const data = (await res.json()) as WorkspaceState;
      setState(data);
      setLogs(data.lastLogs || []);
    } catch {
      setErrorMsg('无法连接到后端服务。');
    }
  }

  async function fetchDictionary(q: string, category: string) {
    try {
      const params = new URLSearchParams({ q, category });
      const res = await fetch(`/api/dictionary?${params.toString()}`);
      const data = (await res.json()) as {
        stats: DictionaryStats;
        totalFiltered: number;
        entries: DictionaryEntry[];
      };
      setDictStats(data.stats);
      setDictFilteredCount(data.totalFiltered);
      setDictEntries(data.entries);
    } catch {
      // ignore
    }
  }

  async function runLiveTranslate(text: string) {
    try {
      const res = await fetch('/api/translate', {
        method: 'POST',
        headers: { 'Content-Type': 'application/json' },
        body: JSON.stringify({ text }),
      });
      const data = (await res.json()) as { lines: TranslationLine[] };
      setTranslateLines(data.lines || []);
    } catch {
      // ignore
    }
  }

  function handleFileChange(e: React.ChangeEvent<HTMLInputElement>) {
    const file = e.target.files?.[0];
    if (!file) return;
    setErrorMsg('');
    setUploadedFileName(file.name);
    const reader = new FileReader();
    reader.onload = () => {
      const buf = reader.result as ArrayBuffer;
      const bytes = new Uint8Array(buf);
      let binary = '';
      const chunk = 0x8000;
      for (let i = 0; i < bytes.length; i += chunk) {
        binary += String.fromCharCode(...bytes.subarray(i, i + chunk));
      }
      setUploadedBase64(btoa(binary));
    };
    reader.readAsArrayBuffer(file);
  }

  async function handleApplyPatch() {
    setBusy(true);
    setErrorMsg('');
    try {
      const res = await fetch('/api/patch', {
        method: 'POST',
        headers: { 'Content-Type': 'application/json' },
        body: JSON.stringify(uploadedBase64 ? { asarBase64: uploadedBase64 } : { useSample: true }),
      });
      const data = (await res.json()) as {
        ok: boolean;
        error?: string;
        state?: WorkspaceState;
        diffs?: PatchedFileDiff[];
        logs?: string[];
        patchedAsarBase64?: string;
      };
      if (!data.ok) {
        setErrorMsg(data.error || '注入失败');
      } else {
        if (data.state) setState(data.state);
        if (data.logs) setLogs(data.logs);
        if (data.diffs) setDiffs(data.diffs);
        setPatchedAsarBase64(data.patchedAsarBase64 || null);
      }
    } catch {
      setErrorMsg('执行补丁请求失败。');
    } finally {
      setBusy(false);
    }
  }

  async function handleRestore() {
    setBusy(true);
    setErrorMsg('');
    try {
      const res = await fetch('/api/restore', { method: 'POST' });
      const data = (await res.json()) as {
        ok: boolean;
        state?: WorkspaceState;
        logs?: string[];
      };
      if (data.state) setState(data.state);
      if (data.logs) setLogs(data.logs);
      setDiffs([]);
      setPatchedAsarBase64(null);
    } catch {
      setErrorMsg('执行还原请求失败。');
    } finally {
      setBusy(false);
    }
  }

  function downloadPatchedAsar() {
    if (!patchedAsarBase64) return;
    const binary = atob(patchedAsarBase64);
    const bytes = new Uint8Array(binary.length);
    for (let i = 0; i < binary.length; i++) {
      bytes[i] = binary.charCodeAt(i);
    }
    const blob = new Blob([bytes], { type: 'application/octet-stream' });
    const url = URL.createObjectURL(blob);
    const a = document.createElement('a');
    a.href = url;
    a.download = `app-v${state?.version || '2.41.1'}-zh_CN.asar`;
    a.click();
    URL.revokeObjectURL(url);
  }

  return (
    <div className="min-h-screen bg-[#0b0f17] text-slate-200 flex flex-col">
      {/* Header */}
      <header className="border-b border-slate-800/80 bg-[#111827]/90 backdrop-blur">
        <div className="max-w-6xl mx-auto px-4 sm:px-6 py-4 flex flex-wrap items-center justify-between gap-4">
          <div className="flex items-center gap-3">
            <div className="w-10 h-10 rounded-lg bg-emerald-500/15 border border-emerald-500/30 flex items-center justify-center text-emerald-400">
              <Languages className="w-5 h-5" />
            </div>
            <div>
              <div className="flex items-center gap-2.5">
                <h1 className="text-lg font-semibold text-white tracking-tight">
                  Antigravity 中文汉化补丁工作台
                </h1>
                <span className="px-2 py-0.5 text-xs font-mono rounded bg-emerald-500/15 text-emerald-300 border border-emerald-500/30">
                  v{state?.version || '2.41.1'}
                </span>
              </div>
              <p className="text-xs text-slate-400 mt-0.5">
                Electron app.asar 解包汉化注入、纯净还原、DOM/Menu 词典实时测试与同步脚本导出
              </p>
            </div>
          </div>

          <div className="flex items-center gap-2 text-xs">
            <span
              className={`inline-flex items-center gap-1.5 px-2.5 py-1 rounded border ${
                state?.status === 'patched'
                  ? 'bg-emerald-500/10 border-emerald-500/30 text-emerald-300'
                  : 'bg-slate-800 border-slate-700 text-slate-300'
              }`}
            >
              <CheckCircle2 className="w-3.5 h-3.5" />
              {state?.status === 'patched' ? '已注入汉化 (app.asar.disabled)' : '官方纯净状态 (app.asar)'}
            </span>
          </div>
        </div>

        {/* Navigation Tabs */}
        <div className="max-w-6xl mx-auto px-4 sm:px-6 flex gap-1 overflow-x-auto">
          {[
            { key: 'patcher', label: '补丁注入与还原', icon: Terminal },
            { key: 'translator', label: '实时翻译引擎', icon: Languages },
            { key: 'dictionary', label: `词典与规则 (${dictStats?.total ?? '...'})`, icon: Search },
            { key: 'scripts', label: '脚本下载与同步', icon: Code2 },
          ].map((tab) => {
            const Icon = tab.icon;
            const active = activeTab === tab.key;
            return (
              <button
                key={tab.key}
                type="button"
                onClick={() => setActiveTab(tab.key as TabKey)}
                className={`flex items-center gap-2 px-4 py-2.5 text-sm font-medium border-b-2 transition-colors whitespace-nowrap ${
                  active
                    ? 'border-emerald-400 text-emerald-300 bg-emerald-500/5'
                    : 'border-transparent text-slate-400 hover:text-slate-200 hover:bg-slate-800/40'
                }`}
              >
                <Icon className="w-4 h-4" />
                {tab.label}
              </button>
            );
          })}
        </div>
      </header>

      {/* Main Content */}
      <main className="flex-1 max-w-6xl w-full mx-auto px-4 sm:px-6 py-6">
        {activeTab === 'patcher' && (
          <div className="grid grid-cols-1 lg:grid-cols-12 gap-6">
            {/* Left Controls */}
            <div className="lg:col-span-5 space-y-4">
              <div className="bg-[#111827] border border-slate-800 rounded-xl p-5 space-y-4">
                <div className="flex items-center justify-between">
                  <h2 className="text-sm font-semibold text-white">目标包与状态</h2>
                  <span className="text-xs font-mono text-slate-400">resources/app.asar</span>
                </div>

                <div className="grid grid-cols-3 gap-2 text-xs">
                  <div className="p-2.5 rounded-lg bg-slate-900/80 border border-slate-800">
                    <div className="text-slate-400">app.asar</div>
                    <div className="mt-1 font-mono text-slate-200">
                      {state?.hasAsar ? '存在 (原版)' : '已重命名'}
                    </div>
                  </div>
                  <div className="p-2.5 rounded-lg bg-slate-900/80 border border-slate-800">
                    <div className="text-slate-400">.disabled</div>
                    <div className="mt-1 font-mono text-slate-200">
                      {state?.hasDisabledAsar ? '已备份' : '无'}
                    </div>
                  </div>
                  <div className="p-2.5 rounded-lg bg-slate-900/80 border border-slate-800">
                    <div className="text-slate-400">resources/app</div>
                    <div className="mt-1 font-mono text-slate-200">
                      {state?.hasUnpackedDir ? `${state.unpackedFiles.length} 文件` : '未解包'}
                    </div>
                  </div>
                </div>

                {/* Upload real app.asar */}
                <div className="border border-dashed border-slate-700 rounded-lg p-3.5 bg-slate-900/50">
                  <label className="flex items-center justify-between cursor-pointer gap-3">
                    <div className="flex items-center gap-2.5 min-w-0">
                      <Upload className="w-4 h-4 text-slate-400 shrink-0" />
                      <div className="min-w-0">
                        <div className="text-xs font-medium text-slate-200 truncate">
                          {uploadedFileName || '上传本地 app.asar（可选，默认使用 v2.41.1 内置示例包）'}
                        </div>
                        <div className="text-[11px] text-slate-500">
                          支持解析 Electron ASAR 二进制结构并生成汉化后压缩包
                        </div>
                      </div>
                    </div>
                    <span className="px-2.5 py-1 text-xs rounded bg-slate-800 hover:bg-slate-700 text-slate-200 shrink-0">
                      选择文件
                    </span>
                    <input type="file" accept=".asar" className="hidden" onChange={handleFileChange} />
                  </label>
                  {uploadedFileName && (
                    <button
                      type="button"
                      onClick={() => {
                        setUploadedFileName('');
                        setUploadedBase64('');
                      }}
                      className="mt-2 text-[11px] text-slate-400 hover:text-slate-200 underline"
                    >
                      清除已选文件，切回内置 v2.41.1 示例包
                    </button>
                  )}
                </div>

                {errorMsg && (
                  <div className="text-xs text-rose-300 bg-rose-500/10 border border-rose-500/30 rounded-lg px-3 py-2">
                    {errorMsg}
                  </div>
                )}

                <div className="flex flex-col sm:flex-row gap-2.5 pt-1">
                  <button
                    type="button"
                    disabled={busy}
                    onClick={handleApplyPatch}
                    className="flex-1 inline-flex items-center justify-center gap-2 px-4 py-2.5 rounded-lg bg-emerald-500 hover:bg-emerald-400 disabled:opacity-50 text-slate-950 font-semibold text-sm transition-colors"
                  >
                    <Play className="w-4 h-4" />
                    一键注入汉化补丁
                  </button>
                  <button
                    type="button"
                    disabled={busy}
                    onClick={handleRestore}
                    className="inline-flex items-center justify-center gap-2 px-4 py-2.5 rounded-lg bg-slate-800 hover:bg-slate-700 disabled:opacity-50 text-slate-200 font-medium text-sm border border-slate-700 transition-colors"
                  >
                    <RotateCcw className="w-4 h-4" />
                    纯净版还原
                  </button>
                </div>

                {patchedAsarBase64 && (
                  <button
                    type="button"
                    onClick={downloadPatchedAsar}
                    className="w-full inline-flex items-center justify-center gap-2 px-4 py-2 rounded-lg bg-sky-500/15 hover:bg-sky-500/25 border border-sky-500/30 text-sky-300 text-xs font-medium transition-colors"
                  >
                    <Download className="w-4 h-4" />
                    下载汉化打包后的 app-v{state?.version || '2.41.1'}-zh_CN.asar
                  </button>
                )}
              </div>

              {state?.hasUnpackedDir && state.unpackedFiles.length > 0 && (
                <div className="bg-[#111827] border border-slate-800 rounded-xl p-5">
                  <div className="flex items-center gap-2 text-sm font-semibold text-white mb-3">
                    <FolderOpen className="w-4 h-4 text-emerald-400" />
                    已解包目录 (resources/app)
                  </div>
                  <div className="space-y-1 max-h-48 overflow-y-auto font-mono text-xs text-slate-300">
                    {state.unpackedFiles.map((f) => (
                      <div key={f} className="px-2 py-1 rounded bg-slate-900/70 border border-slate-800/70">
                        {f}
                      </div>
                    ))}
                  </div>
                </div>
              )}
            </div>

            {/* Right Console & Diffs */}
            <div className="lg:col-span-7 space-y-4">
              <div className="bg-[#090d14] border border-slate-800 rounded-xl overflow-hidden">
                <div className="px-4 py-2.5 border-b border-slate-800 bg-[#111827] flex items-center justify-between">
                  <div className="flex items-center gap-2 text-xs font-medium text-slate-300">
                    <Terminal className="w-3.5 h-3.5 text-emerald-400" />
                    执行日志输出
                  </div>
                  <span className="text-[11px] font-mono text-slate-500">Antigravity-Patcher / Restore</span>
                </div>
                <pre className="p-4 text-xs font-mono text-emerald-300/90 leading-relaxed overflow-x-auto max-h-80 overflow-y-auto whitespace-pre-wrap">
                  {logs.join('\n')}
                </pre>
              </div>

              {diffs.length > 0 && (
                <div className="bg-[#111827] border border-slate-800 rounded-xl p-5 space-y-3">
                  <h3 className="text-sm font-semibold text-white">文件注入与替换明细 ({diffs.length})</h3>
                  <div className="space-y-3 max-h-96 overflow-y-auto pr-1">
                    {diffs.map((d) => (
                      <div key={d.path} className="border border-slate-800 rounded-lg bg-slate-900/60 p-3 space-y-2">
                        <div className="flex items-center justify-between text-xs">
                          <span className="font-mono text-slate-200">{d.path}</span>
                          <span className="px-2 py-0.5 rounded bg-emerald-500/15 text-emerald-300 border border-emerald-500/20">
                            {d.action === 'injected'
                              ? '脚本注入'
                              : d.action === 'hot-updated'
                                ? '词典热更新'
                                : '源码字符串替换'}
                          </span>
                        </div>
                        <pre className="text-[11px] font-mono text-slate-400 bg-slate-950/70 p-2.5 rounded border border-slate-800/80 overflow-x-auto whitespace-pre-wrap">
                          {d.afterPreview}
                        </pre>
                      </div>
                    ))}
                  </div>
                </div>
              )}
            </div>
          </div>
        )}

        {activeTab === 'translator' && (
          <div className="grid grid-cols-1 lg:grid-cols-2 gap-6">
            <div className="bg-[#111827] border border-slate-800 rounded-xl p-5 space-y-3">
              <div className="flex items-center justify-between">
                <h2 className="text-sm font-semibold text-white">输入英文界面文本（每行一条）</h2>
                <button
                  type="button"
                  onClick={() => {
                    setTranslateInput(SAMPLE_TRANSLATE_INPUT);
                    void runLiveTranslate(SAMPLE_TRANSLATE_INPUT);
                  }}
                  className="text-xs text-emerald-400 hover:text-emerald-300"
                >
                  恢复 v2.41.1 示例
                </button>
              </div>
              <textarea
                value={translateInput}
                onChange={(e) => {
                  const val = e.target.value;
                  setTranslateInput(val);
                  void runLiveTranslate(val);
                }}
                rows={16}
                className="w-full rounded-lg bg-slate-950 border border-slate-800 p-3 text-xs font-mono text-slate-200 focus:outline-none focus:border-emerald-500"
                placeholder="输入 Antigravity 英文界面文本或菜单项..."
              />
            </div>

            <div className="bg-[#111827] border border-slate-800 rounded-xl p-5 space-y-3">
              <h2 className="text-sm font-semibold text-white">DOM / Menu 引擎实时翻译结果</h2>
              <div className="space-y-2 max-h-[420px] overflow-y-auto pr-1">
                {translateLines.map((line, idx) => (
                  <div
                    key={idx}
                    className="p-2.5 rounded-lg bg-slate-900/80 border border-slate-800 text-xs space-y-1"
                  >
                    <div className="font-mono text-slate-400">{line.original || '(空行)'}</div>
                    <div className="flex flex-wrap items-center gap-2">
                      <span className="text-emerald-300 font-medium">{line.domTranslated}</span>
                      {line.menuTranslated !== line.original && line.menuTranslated !== line.domTranslated && (
                        <span className="px-1.5 py-0.5 rounded bg-sky-500/15 text-sky-300 text-[11px]">
                          菜单: {line.menuTranslated}
                        </span>
                      )}
                      {!line.changed && line.original.trim() && (
                        <span className="text-[11px] text-slate-500">未匹配词条（保持原文）</span>
                      )}
                    </div>
                  </div>
                ))}
              </div>
            </div>
          </div>
        )}

        {activeTab === 'dictionary' && (
          <div className="space-y-4">
            {dictStats && (
              <div className="grid grid-cols-2 sm:grid-cols-5 gap-3">
                {[
                  { label: '词条总数', value: dictStats.total },
                  { label: 'DOM 词典', value: dictStats.domEntries },
                  { label: '核心词汇', value: dictStats.coreWords },
                  { label: 'Electron 菜单', value: dictStats.menuEntries },
                  { label: '源码直接替换', value: dictStats.fileRules },
                ].map((s) => (
                  <div key={s.label} className="bg-[#111827] border border-slate-800 rounded-xl p-3.5">
                    <div className="text-xs text-slate-400">{s.label}</div>
                    <div className="text-xl font-semibold text-white mt-1 font-mono">{s.value}</div>
                  </div>
                ))}
              </div>
            )}

            <div className="bg-[#111827] border border-slate-800 rounded-xl p-4 flex flex-wrap items-center gap-3">
              <div className="relative flex-1 min-w-[220px]">
                <Search className="w-4 h-4 text-slate-500 absolute left-3 top-1/2 -translate-y-1/2" />
                <input
                  type="text"
                  value={dictQuery}
                  onChange={(e) => {
                    const q = e.target.value;
                    setDictQuery(q);
                    void fetchDictionary(q, dictCategory);
                  }}
                  placeholder="搜索英文原文或中文译文..."
                  className="w-full pl-9 pr-3 py-2 rounded-lg bg-slate-950 border border-slate-800 text-xs text-slate-200 focus:outline-none focus:border-emerald-500"
                />
              </div>
              <div className="flex flex-wrap gap-1.5">
                {[
                  { key: 'all', label: '全部' },
                  { key: 'dom', label: 'DOM 词典' },
                  { key: 'menu', label: '菜单栏' },
                  { key: 'core', label: '核心词汇' },
                  { key: 'file', label: '源码替换' },
                ].map((c) => (
                  <button
                    key={c.key}
                    type="button"
                    onClick={() => {
                      setDictCategory(c.key);
                      void fetchDictionary(dictQuery, c.key);
                    }}
                    className={`px-3 py-1.5 rounded-lg text-xs border transition-colors ${
                      dictCategory === c.key
                        ? 'bg-emerald-500/15 border-emerald-500/40 text-emerald-300'
                        : 'bg-slate-900 border-slate-800 text-slate-400 hover:text-slate-200'
                    }`}
                  >
                    {c.label}
                  </button>
                ))}
              </div>
              <span className="text-xs text-slate-400">匹配 {dictFilteredCount} 条</span>
            </div>

            <div className="bg-[#111827] border border-slate-800 rounded-xl overflow-hidden">
              <div className="max-h-[480px] overflow-y-auto">
                <table className="w-full text-left text-xs">
                  <thead className="bg-slate-900/90 text-slate-400 sticky top-0 border-b border-slate-800">
                    <tr>
                      <th className="py-2.5 px-4 w-24">类别</th>
                      <th className="py-2.5 px-4">英文原文</th>
                      <th className="py-2.5 px-4">中文译文</th>
                    </tr>
                  </thead>
                  <tbody className="divide-y divide-slate-800/70">
                    {dictEntries.map((item, idx) => (
                      <tr key={`${item.category}-${idx}`} className="hover:bg-slate-800/30">
                        <td className="py-2 px-4 font-mono text-[11px] text-slate-400">
                          {item.category === 'file' ? item.file : item.category.toUpperCase()}
                        </td>
                        <td className="py-2 px-4 font-mono text-slate-300 break-all">{item.source}</td>
                        <td className="py-2 px-4 text-emerald-300 break-all">{item.target}</td>
                      </tr>
                    ))}
                  </tbody>
                </table>
              </div>
            </div>
          </div>
        )}

        {activeTab === 'scripts' && (
          <div className="grid grid-cols-1 md:grid-cols-2 gap-4">
            {[
              {
                title: 'Antigravity-Patcher.py (v2.41.1 汉化补丁)',
                desc: '已同步更新至 v2.41.1：包含最新词典、菜单映射及桌面端一键解包注入脚本。',
                href: '/api/download/patcher.py',
                icon: FileArchive,
              },
              {
                title: 'Restore.py (v2.41.1 纯净版还原工具)',
                desc: '已同步更新至 v2.41.1：自动恢复 app.asar.disabled 并清理解包后的 resources/app 目录。',
                href: '/api/download/restore.py',
                icon: RotateCcw,
              },
              {
                title: 'preload-zh_CN.js (DOM 汉化注入引擎)',
                desc: '独立的 MutationObserver DOM 本地化脚本，可直接注入 Electron dist/preload.js。',
                href: '/api/download/preload.js',
                icon: Code2,
              },
              {
                title: 'menu-zh_CN.js (菜单栏汉化注入引擎)',
                desc: '拦截 Electron Menu.buildFromTemplate 的汉化脚本，可注入 dist/menu.js 与 dist/main.js。',
                href: '/api/download/menu.js',
                icon: Code2,
              },
            ].map((card) => {
              const Icon = card.icon;
              return (
                <div
                  key={card.href}
                  className="bg-[#111827] border border-slate-800 rounded-xl p-5 flex flex-col justify-between gap-4"
                >
                  <div className="space-y-2">
                    <div className="flex items-center gap-2 text-sm font-semibold text-white">
                      <Icon className="w-4 h-4 text-emerald-400" />
                      {card.title}
                    </div>
                    <p className="text-xs text-slate-400 leading-relaxed">{card.desc}</p>
                  </div>
                  <a
                    href={card.href}
                    download
                    className="inline-flex items-center justify-center gap-2 px-4 py-2 rounded-lg bg-slate-800 hover:bg-slate-700 text-xs font-medium text-slate-200 border border-slate-700 transition-colors"
                  >
                    <Download className="w-3.5 h-3.5" />
                    下载文件
                  </a>
                </div>
              );
            })}

            <div className="md:col-span-2 bg-[#111827] border border-slate-800 rounded-xl p-5 space-y-2">
              <h3 className="text-sm font-semibold text-white">Windows 桌面端本地执行说明</h3>
              <p className="text-xs text-slate-400 leading-relaxed">
                默认路径为 <code className="text-emerald-300">%LOCALAPPDATA%\Programs\antigravity\resources</code>。
                运行 <code className="text-slate-200">python Antigravity-Patcher.py</code> 即可完成 v2.41.1 汉化；
                如需恢复官方原版，运行 <code className="text-slate-200">python Restore.py</code> 即可。
              </p>
              <div className="pt-1">
                <a
                  href="/api/sample-asar"
                  download
                  className="inline-flex items-center gap-1.5 text-xs text-sky-400 hover:text-sky-300"
                >
                  <Download className="w-3.5 h-3.5" />
                  下载测试用 v2.41.1 示例 app.asar
                </a>
              </div>
            </div>
          </div>
        )}
      </main>
    </div>
  );
}
