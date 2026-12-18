# coding: utf-8
import os
import json
import re
import shutil

APP_DIR = os.path.join(os.getenv('LOCALAPPDATA', ''), 'Programs', 'antigravity')
RESOURCES_DIR = os.path.join(APP_DIR, "resources")
ASAR_PATH = os.path.join(RESOURCES_DIR, "app.asar")
UNPACKED_APP_DIR = os.path.join(RESOURCES_DIR, "app")
TARGET_VERSION = "2.42.0"

DOM_TRANSLATOR_INJECTION = r"""
// Antigravity Chinese Localization Engine
(function() {
  const dictionary = {
    "Goals": "目标", "Tasks": "任务", "Artifacts": "工件", "Scratch": "草稿", "Chat": "对话",
    "Active": "进行中", "Inactive": "未激活", "Completed": "已完成", "Failed": "已失败",
    "History": "历史记录", "Settings": "设置", "System": "系统", "Network": "网络",
    "Model": "模型", "Memory": "记忆", "Tools": "工具", "Agents": "智能体",
    "Overview": "概览", "Logs": "日志", "Clear": "清除", "Save": "保存",
    "Cancel": "取消", "Submit": "提交", "Run": "运行", "Stop": "停止",
    "Edit": "编辑", "Delete": "删除", "Add": "添加", "Remove": "移除",
    "Monthly Limit": "每月限额", "limit": "限额", "limits": "限额", "weekly": "每周", "hourly": "每小时",
    "Sidebar": "侧边栏", "Display Options": "显示选项", "Message input": "消息输入框", "Record voice memo": "录制语音备忘",
    "Typeahead menu": "预输入菜单", "Group By": "分组方式", "Last Updated": "最后更新",
    "Alphabetical (A-Z)": "字母顺序 (A-Z)", "Date Added": "添加日期", "Subtitles": "副标题", "No Subtitle": "无副标题",
    "Filter": "筛选", "Scheduled": "已计划", "Environment": "环境", "None": "无", "Fast": "快速",
    "Project": "项目", "project": "项目", "projects": "项目", "Conversation": "对话", "conversation": "对话",
    "Workspace": "工作区", "workspace": "工作区", "Minimize": "最小化", "Maximize": "最大化", "Back": "返回",
    "Folders": "文件夹", "folders": "文件夹", "including": "包括",
    "Rename": "重命名", "Mark Unread": "标记为未读", "Mark Read": "标记为已读", "Duplicate": "制作副本",
    "Export": "导出", "Import": "导入",
    // Settings Navigation
    "General": "常规", "Appearance": "外观", "Theme": "主题", "Light": "浅色", "Dark": "深色",
    "Language": "语言", "Version": "版本", "Check for Updates": "检查更新", "About": "关于",
    "Advanced": "高级", "API Key": "API 密钥", "Account": "账号", "Profile": "个人资料",
    "Logout": "退出登录", "Sign Out": "退出登录", "Feedback": "反馈", "Privacy": "隐私",
    "Terms": "条款", "Auto-start": "开机自启", "Launch on startup": "开机时启动",
    "Notifications": "通知", "Shortcuts": "快捷键", "Keyboard Shortcuts": "键盘快捷键",
    "Global Shortcut": "全局快捷键", "Toggle Visibility": "切换显示/隐藏", "Proxy": "代理",
    "Update": "更新", "Updates": "更新", "Check for update": "检查更新",
    "Models": "模型", "Customizations": "自定义", "Browser": "浏览器", "App": "应用",
    "Projects": "项目", "Conversations": "对话", "Provide Feedback": "提供反馈",
    "+ New Conversation": "+ 新建对话", "New Conversation": "新建对话", "Conversation History": "历史对话", "Scheduled Tasks": "计划任务",
    "No conversations yet": "暂无对话", "Open IDE": "打开 IDE", "Window": "窗口",
    "Review": "审阅", "Email": "电子邮箱", "Upgrade": "升级", "Not in Project": "未分组项目",
    "Manage your plan, credentials, and general preferences.": "管理您的套餐、凭据和常规偏好设置。",
    "Enable Telemetry": "启用遥测",
    "When toggled on, Antigravity collects usage data to help Google enhance performance and features.": "开启后，Antigravity 将收集使用数据，以帮助 Google 提升性能和功能。",
    "Marketing Emails": "营销邮件",
    "Receive product updates, tips, and promotions from Google Antigravity via email.": "通过电子邮件接收来自 Google Antigravity 的产品更新、提示和促销信息。",
    "Your Plan: Google AI Pro": "您的套餐: Google AI Pro",
    "You can upgrade to a Google AI Ultra plan to receive higher rate limits.": "您可以升级至 Google AI Ultra 套餐以获得更高的使用限额。",
    "By using this app, you agree to its ": "使用本应用即表示您同意其 ",
    "Terms of Service": "服务条款",
    "Ask anything, @ to mention, / for actions": "输入任何问题，使用 @ 提及，使用 / 执行操作",
    // Customizations Page
    "Configure default behaviors, skills, and MCP servers.": "配置默认行为、技能和 MCP 服务器。",
    "Learn more.": "了解更多。", "Learn more": "了解更多",
    "Token Usage": "Token 使用量",
    "The breakdown below shows token usage from customizations like skills, rules, and MCP. If the budget is exceeded, large customizations will be truncated automatically.": "下方的明细展示了来自技能、规则和 MCP 等自定义项的 Token 使用情况。如果超出预算，大型自定义项将被自动截断。",
    "Skills": "技能", "Rules": "规则",
    "Installed MCP Servers": "已安装的 MCP 服务器",
    "Add MCP +": "添加 MCP +", "Add MCP": "添加 MCP",
    "Refresh": "刷新",
    "Open MCP Config": "打开 MCP 配置",
    "No MCP Servers": "无 MCP 服务器",
    "You currently don't have any MCP Servers installed. Add an MCP server above or add a custom one via the MCP Config.": "您目前尚未安装任何 MCP 服务器。请在上方添加 MCP 服务器，或通过 MCP 配置添加自定义服务器。",
    "Build With Google Plugins": "使用 Google 插件构建",
    "Customize": "自定义",
    // Main UI Menus & Workspace
    "Status": "状态", "Sort Conversations": "对话排序", "Worktree": "工作区树",
    "New Project": "新建项目", "Quick Start": "快速开始",
    "Add Workspace": "添加工作区", "Add recent remote workspace": "添加最近的远程工作区",
    "Archive Workspace": "归档工作区", "Archive project": "归档项目",
    "Archive this conversation": "归档此对话",
    // General Settings Page
    "Configure agent execution, queued message delivery, and permissions.": "配置智能体执行、排队消息发送以及权限。",
    "Execution": "执行", "Agent Settings": "智能体设置", "Agent Behavior": "智能体行为",
    "File Permissions": "文件权限", "Network Permissions": "网络权限",
    "Queued Messages": "排队消息", "Configure when follow-up messages are sent.": "配置发送后续消息的时机。",
    "Queue": "排队", "Send Immediately": "立即发送", "Keyboard shortcuts": "键盘快捷键",
    "Security Preset": "安全预设", 
    "Choose a predefined security preset for the agent. This controls terminal auto-execution policy, and file access policy.": "为智能体选择一个预定义的安全预设。这将控制终端自动执行策略和文件访问策略。",
    "Default": "默认", "Always Ask": "总是询问",
    "Artifact Review Policy": "工件审核策略",
    "Specifies Agent's behavior when asking for review on artifacts, which are documents it creates to enable a richer conversation experience.": "指定智能体在请求审核工件时的行为，工件是其为提供更丰富对话体验而创建的文档。",
    "File Access Rules": "文件访问规则", "Configure allowed and denied paths for file reads and writes.": "配置允许和拒绝的文件读取和写入路径。",
    "Network Access Rules": "网络访问规则", "Configure allowed and denied URLs for reading.": "配置允许和拒绝读取的 URL。",
    "Allow sandboxed commands to make network requests.": "允许沙盒命令发出网络请求。",
    "Allow/deny agent browser actuation access to specific URLs.": "允许/拒绝智能体对特定 URL 进行浏览器操作。",
    "Allow/deny agent command execution outside the sandbox.": "允许/拒绝智能体在沙盒外执行命令。",
    "Allow/deny agent read access to specific URLs or domains.": "允许/拒绝智能体读取特定 URL 或域名。",
    "Allow/deny agent read access to specific files or directories.": "允许/拒绝智能体读取特定文件或目录。",
    "Allow/deny agent write access to specific files or directories.": "允许/拒绝智能体写入特定文件或目录。",
    "Allow/deny specific terminal commands.": "允许/拒绝特定的终端命令。",
    "Allows the agent to access files outside of your current workspace.": "允许智能体访问当前工作区之外的文件。",
    // Comprehensive Settings Panel additions
    "System Default": "跟随系统", "Zoom Level": "缩放比例", "Font Size": "字体大小",
    "Small": "小", "Medium": "中", "Large": "大", "Code Font": "代码字体", "Editor Font": "编辑器字体",
    "Default Model": "默认模型", "Temperature": "温度", "System Prompt": "系统提示词",
    "Search Engine": "搜索引擎", "Web Search": "网络搜索", "Enable Web Access": "启用网络访问",
    "Startup": "启动", "Launch at login": "登录时自动启动", "Hardware Acceleration": "硬件加速",
    "Current Version": "当前版本", "Up to date": "已是最新版本", "Downloading": "下载中...",
    "Restart to update": "重启以更新", "Danger Zone": "危险区域", "Clear History": "清除历史记录",
    "Delete All": "全部删除", "Reset to Default": "恢复默认设置", "Restore Defaults": "恢复默认值",
    "Keybindings": "快捷键绑定", "Command": "命令", "Shortcut": "快捷键", "Action": "操作",
    "Advanced Settings": "高级设置", "Developer Tools": "开发者工具", "Toggle Developer Tools": "切换开发者工具",
    "Open Logs": "打开日志", "Proxy Server": "代理服务器", "Enable Proxy": "启用代理",
    "Auto-Updater": "自动更新程序", "Always": "始终", "Never": "从不", "Ask": "询问",
    "Save changes": "保存更改", "Apply": "应用", "OK": "确定", "Features": "功能",
    "Experimental Features": "实验性功能", "Enable": "启用", "Disable": "禁用",
    "API Configuration": "API 配置", "Account Settings": "账号设置", "Profile Settings": "个人资料",
    "Workspace Settings": "工作区设置", "Manage Projects": "管理项目",
    "Auto-Expand Changes Overview": "自动展开变更概览",
    "Automatically expand the Changes Overview toolbar when the agent finishes generating a response.": "当智能体完成响应生成时，自动展开变更概览工具栏。",
    "Auto-Open Edited Files": "自动打开已编辑文件",
    "Automatic Check for Updates": "自动检查更新",
    "Automatically prompt you to restart the app when a new update is available. When disabled, you can check for updates manually from the app menu.": "当有新更新可用时自动提示您重启应用。禁用后，您可以从应用菜单手动检查更新。",
    // Main UI & Actions
    "Create New Project": "创建新项目", "Archive Conversation": "归档对话", "now": "刚刚",
    "Pin": "置顶", "Archive": "归档",
    "Conversation Name": "对话名称", "Conversation ID": "对话 ID", "Project Name": "项目名称",
    "Toggle Auxiliary Pane": "切换辅助面板", "User cancelled agent execution.": "用户取消了智能体执行。",
    "Open Antigravity IDE": "打开 Antigravity IDE", "Create Project": "创建项目", 
    "Command Palette": "命令面板", "Zoom In": "放大", "Zoom Out": "缩小", "Reset Zoom": "重置缩放",
    "Delete Conversation": "删除对话", "Are you sure you want to delete this conversation? This action cannot be undone.": "您确定要删除此对话吗？此操作无法撤销。",
    // Tooltips & Popups
    "Record Audio": "录制音频", "Record Audio Ctrl+M": "录制音频 Ctrl+M",
    "Send message": "发送消息", "Send message Enter": "发送消息 Enter",
    "Getting started with a Project": "开始使用项目",
    "Now that you've created a project, configure your project's agent settings or start a conversation.": "现在您已经创建了一个项目，接下来请配置该项目的智能体设置，或者直接开始对话。",
    "Open Settings": "打开设置", "Start first conversation": "开始首次对话",
    "Main Agent": "主智能体", "Add Context": "添加上下文",
    "Loading Antigravity": "正在加载 Antigravity", "Loading": "正在加载",
    // General Settings Dropdowns & Tooltips
    "Enter Queues after the turn": "Enter 键：在当前轮次后排队",
    "Alt+Enter Sends immediately": "Alt+Enter 键：立即发送",
    "Alt+Enter On empty prompt, sends next in queue": "Alt+Enter 键：在输入为空时，发送队列中的下一条",
    "Useful for typical development with an emphasis on security. It prioritizes safety over speed by requiring manual approval for all terminal commands and files outside the project directory.": "适用于注重安全的典型开发场景。它将安全性置于速度之上，要求对所有终端命令和项目目录之外的文件访问进行手动批准。",
    "Requires manual review for all terminal commands and file accesses outside of the working folders.": "要求对所有终端命令和工作文件夹之外的文件访问进行手动审阅。",
    "Full machine": "完整机器访问",
    "All terminal commands require review. The agent can read or write to any file in the machine.": "所有终端命令均需审阅。智能体可以读取或写入机器上的任何文件。",
    "Turbo mode": "极速模式",
    "Disables all safety barriers for maximal iteration velocity.": "禁用所有安全屏障，以获得最快的迭代速度。",
    "Custom": "自定义配置",
    "Manually customize individual settings.": "手动自定义各项设置。",
    // Terminal & Tooling Permissions
    "Terminal & Tooling Permissions": "终端与工具权限",
    "Terminal Commands": "终端命令", "Configure allowed terminal commands.": "配置允许执行的终端命令。",
    "Commands Outside Sandbox": "沙盒外命令", "Configure allowed commands outside the sandbox.": "配置允许在沙盒外执行的命令。",
    "MCP Tools": "MCP 工具", "Configure external tools via Model Context Protocol.": "通过模型上下文协议配置外部工具。",
    // Models Tab
    "Models & Usage": "模型与用量", "Manage your model quota and credits.": "管理您的模型配额和积分额度。",
    "Plan": "订阅计划", "Your Plan: Google AI Pro": "当前计划：Google AI Pro",
    "Your Plan:": "当前计划：", "Your Plan: ": "当前计划：",
    "Model Credits": "模型积分", "Enable AI Credit Overages": "启用 AI 积分超额使用",
    "When toggled on, Antigravity will use your AI credits to fulfill model requests once you're out of model quota. Antigravity will always use your model quota first before using AI credits.": "启用后，当您的模型配额用尽时，Antigravity 将使用您的 AI 积分来完成模型请求。Antigravity 将始终优先使用模型配额。",
    "See Activity": "查看活动", "Get More AI Credits": "获取更多 AI 积分",
    "Available AI Credits:": "可用 AI 积分：", "Available AI Credits: ": "可用 AI 积分：",
    "Gemini Models": "Gemini 模型", "Weekly Limit": "每周限额", "Five Hour Limit": "五小时限额",
    "Claude and GPT models": "Claude 和 GPT 模型",
    // Shortcuts Panel
    "Configure keyboard shortcuts.": "配置键盘快捷键。",
    "Keyboard shortcuts for quick navigation and control.": "用于快速导航和控制的键盘快捷键。",
    "RECOMMENDED": "推荐", "NAVIGATION": "导航",
    "Recommended": "推荐", "Navigation": "导航",
    "Open Conversation Picker": "打开对话选择器", "Open File Search": "打开文件搜索",
    "Focus Input": "聚焦输入框", "File Picker": "文件选择器",
    "Select Previous Conversation": "选择上一个对话", "Select Next Conversation": "选择下一个对话",
    "Previous Pane Tab": "上一个面板标签", "Next Pane Tab": "下一个面板标签",
    "Toggle Model Selector": "切换模型选择器", "Toggle Voice Recording": "切换语音录制",
    "Find in Pane": "在面板中查找", "Add to Chat/Quote": "添加到对话/引用",
    "LAYOUT CONTROLS": "布局控制", "Layout Controls": "布局控制", "Layout controls": "布局控制",
    "App Shortcuts": "应用快捷键", "Editor Shortcuts": "编辑器快捷键", 
    "Global Shortcuts": "全局快捷键", "Terminal Shortcuts": "终端快捷键", 
    "Chat Shortcuts": "对话快捷键", "Press desired key combination": "按下所需的组合键", 
    "Reset to default": "恢复默认", "Restore defaults": "恢复默认设置",
    // Feedback Panel
    "Feedback Type": "反馈类型", "Auth and Billing": "认证与计费",
    "Description": "描述",
    "Please describe the issue in detail. The more actionable your feedback, the quicker our team can address your request. Some helpful information includes:": "请详细描述您的问题。您的反馈越具体，我们的团队就能越快处理您的请求。一些有用的信息包括：",
    "Steps to reproduce the issue": "重现问题的步骤", "Expected behavior": "预期行为",
    "Actual behavior": "实际行为", "Any error messages": "任何错误消息",
    "Any relevant information": "任何相关信息",
    "Describe the bug you encountered...": "描述您遇到的错误...",
    "Steps to Reproduce": "重现步骤", "Please list the steps to reproduce the issue...": "请列出重现问题的步骤...",
    "Please list the steps to reproduce the issue": "请列出重现问题的步骤",
    "Attach a screenshot (optional)": "附加截图（可选）", "Attach Antigravity server logs": "附加 Antigravity 服务器日志",
    "We'd love to hear from you.": "我们期待您的反馈。", "How can we improve?": "我们该如何改进？",
    // AI Status and Thoughts
    "Thinking...": "思考中...", "Thought": "思考过程", "Agent is thinking...": "智能体正在思考...",
    "Show thought process": "显示思考过程", "Hide thought process": "隐藏思考过程",
    "Generating...": "生成中...", "Planning...": "计划中...",
    "Issue Type": "问题类型", "Bug Report": "错误报告", "Feature Request": "功能请求",
    "General Feedback": "常规反馈", "Describe your issue or idea...": "描述您的问题或想法...",
    "Please provide details...": "请提供详细信息...", "Include diagnostic data": "包含诊断数据",
    "Include app logs": "包含应用日志", "Send Feedback": "发送反馈",
    // Browser Tab
    "Browser Settings": "浏览器设置", "Configure the browser subagent. It requires": "配置浏览器子智能体。需要安装",
    "to be installed. The browser subagent can be invoked by typing /browser in the conversation input box.": "。您可以在对话输入框中输入 /browser 来调用浏览器子智能体。",
    "Browser Javascript Execution Policy": "浏览器 JavaScript 执行策略",
    "Controls whether the agent can run custom JavaScript to automate complex browser actions.": "控制智能体是否可以运行自定义 JavaScript 来自动化复杂的浏览器操作。",
    "Disabled": "已禁用", "Block all browser JavaScript execution.": "阻止所有浏览器 JavaScript 执行。",
    "Request Review": "请求审阅", "Prompt for approval before running browser scripts.": "在运行浏览器脚本前提示批准。",
    "Allow full browser script execution without prompting.": "允许执行完整的浏览器脚本而不提示。",
    "Actuation Permissions": "操作权限", "Browser Actuation Rules": "浏览器操作规则",
    "Configure allowed and denied URLs for browser actuation.": "配置允许和拒绝进行浏览器操作的 URL。",
    // App Tab
    "App Settings": "应用设置", "Manage application settings.": "管理应用设置。",
    "Prevent Sleep": "阻止睡眠", "Prevent the computer from sleeping while the app is running.": "在应用运行时阻止计算机进入睡眠状态。",
    "Keep In Menu Bar": "保留在系统托盘", "The app will be accessible from the menu bar and will keep running in the background when all windows are closed.": "应用将可以从系统托盘访问，并在所有窗口关闭时继续在后台运行。",
    "Keep Computer Awake": "保持计算机唤醒", "Run in Background": "在后台运行",
    "Auto Check for Updates": "自动检查更新", "Auto-Check for Updates": "自动检查更新",
    "Notification Settings": "通知设置", "To modify notification settings, open your operating system's system preferences.": "要修改通知设置，请打开操作系统的系统偏好设置。",
    "Open System Preferences": "打开系统偏好设置",
    // Conversations Tab
    "Agent settings and permissions for conversations outside of projects.": "针对项目外对话的智能体设置和权限。",
    "Inherit General": "继承全局设置", "Local Permissions": "本地权限",
    "Also includes": "还包括", "global settings": "全局设置",
    "when working in this project.": "（当在此项目中工作时）。",
    // Customization Budget fallback
    "99.2% of the customization budget is available.": "自定义项预算可用额度为 99.2%。",
    "100% of the customization budget is available.": "自定义项预算可用额度为 100%。",
    "of the customization budget is available.": "的自定义项预算可用额度。",
    // Appearance Tab & Fixes
    "Toggle Sidebar": "切换侧边栏", "View Split Diff": "分屏查看差异", "Collapse All": "全部折叠",
    "Learn more about": "了解更多关于", "Learn more about ": "了解更多关于 ",
    "Configure the agent's visual theme and display preferences.": "配置智能体的视觉主题和显示偏好。",
    "Chat Settings": "聊天设置", "Verbose Agent Chat": "详细的智能体对话",
    "Display and preserve intermediate thinking steps.": "显示并保留中间思考过程。",
    "Conversation Width": "对话宽度", "Configure the maximum width of the conversation panel.": "配置对话面板的最大宽度。",
    "Narrow": "较窄", "Wide": "较宽",
    "Select light, dark, or inherit system settings.": "选择浅色、深色，或跟随系统设置。",
    "Light Theme": "浅色主题", "Preset": "预设", "Default Light": "默认浅色",
    "Background": "背景颜色", "Foreground": "前景颜色", "Accent": "强调色",
    "Dark Theme": "深色主题", "Default Dark": "默认深色",
    // Permission Dialog
    "Allow write access to this path?": "允许写入此路径吗？",
    "Allow read access to this path?": "允许读取此路径吗？",
    "Allow execution of this command?": "允许执行此命令吗？",
    "Yes, allow this time": "是，仅本次允许",
    "Yes, and always allow in this conversation": "是，在本次对话中始终允许",
    "Yes, and always allow when not in a project": "是，在未分组项目中始终允许",
    "Yes, and always allow": "是，始终允许",
    "tell the agent what to do instead": "告诉智能体接下来该做什么",
    "(tell the agent what to do instead)": "(告诉智能体接下来该做什么)",
    "Skip": "跳过",
    "Working.": "运行中。",
    "Working...": "运行中...",
    "Edited": "已编辑",
    "Viewed": "已查看",
    "Created": "已创建",
    "Deleted": "已删除",
    "Executed": "已执行",
    // Save Rule Dialog
    "Save rule to always allow write access to this path?": "保存规则以始终允许写入此路径吗？",
    "Save rule to always allow read access to this path?": "保存规则以始终允许读取此路径吗？",
    "Save rule to always allow execution of this command?": "保存规则以始终允许执行此命令吗？",
    "Yes, save rule in this conversation": "是，在本次对话中保存规则",
    "Yes, save rule when not in a project": "是，在未分组项目中保存规则",
    "Yes, save rule globally": "是，全局保存规则",
    // Actions & Buttons additions in 2.12.0 ~ 2.22.0
    "Accept": "接受", "Reject": "拒绝", "Revert": "还原",
    "Accept All": "全部接受", "Reject All": "全部拒绝", "Revert All": "全部还原",
    "Discard": "放弃", "Discard changes": "放弃更改", "Discard all": "放弃全部更改",
    "Stage": "暂存", "Unstage": "取消暂存", "Commit": "提交",
    "Pin Conversation": "置顶对话", "Unpin Conversation": "取消置顶对话",
    "Unpin": "取消置顶", "Unarchive": "取消归档",
    "Fork Conversation": "分叉对话", "Share Conversation": "分享对话",
    "Export Conversation": "导出对话", "Import Conversation": "导入对话",
    "Copy Link": "复制链接", "Copy Markdown": "复制 Markdown", "Copy Path": "复制路径",
    "Copy Relative Path": "复制相对路径", "Reveal in File Explorer": "在文件资源管理器中显示",
    "Open in Explorer": "在资源管理器中打开", "Open in File Explorer": "在文件资源管理器中打开",
    "Delete Workspace": "删除工作区", "Remove Workspace": "移除工作区",
    "Add Skill": "添加技能", "Edit Skill": "编辑技能", "Delete Skill": "删除技能",
    "Add Rule": "添加规则", "Edit Rule": "编辑规则", "Delete Rule": "删除规则",
    "Add MCP Server": "添加 MCP 服务器", "Configure MCP": "配置 MCP",
    "Split View": "分屏视图", "Unified View": "统一视图", "Inline Diff": "行内差异",
    "Recently Opened": "最近打开", "Recent Workspaces": "最近工作区",
    "Open Folder": "打开文件夹", "Open Workspace": "打开工作区",
    "Switch Model": "切换模型", "Switch Workspace": "切换工作区",
    "Reasoning": "推理", "Thinking Budget": "思考预算", "Context Window": "上下文窗口",
    "Reasoning Effort": "推理强度", "High": "高", "Medium": "中", "Low": "低",
    "Approval required": "需要批准", "Approved": "已批准", "Rejected": "已拒绝",
    "Background Tasks": "后台任务", "Background Process": "后台进程",
    "Task Output": "任务输出", "View Output": "查看输出",
    "Kill Task": "终止任务", "Cancel Task": "取消任务", "Resume": "恢复", "Pause": "暂停",
    "System Instructions": "系统指令", "Developer Mode": "开发者模式",
    "Auto-approve": "自动批准", "Ask Every Time": "每次都询问", "Review Changes": "审阅更改",
    "Sandbox": "沙盒", "Terminal Profile": "终端配置文件", "Local Environment": "本地环境",
    "Auto-Scroll": "自动滚动", "Model Selection": "模型选择", "Model Quota": "模型配额",
    "Rate Limit": "速率限制", "Workspace Storage": "工作区存储", "Clear Cache": "清除缓存",
    "Connect to WSL": "连接到 WSL", "Reopen Locally": "在本地重新打开",
    "Setting up WSL": "正在配置 WSL", "WSL Distribution": "WSL 分发版", "WSL Distro": "WSL 分发版",
    "Auto-execute": "自动执行", "Review before execution": "执行前审阅",
    "WSL setup failed": "WSL 配置失败", "WSL distro not found": "未找到 WSL 分发版",
    "Thinking Process": "思考过程", "Thinking Duration": "思考时长", "Elapsed Time": "已用时间",
    "Compact View": "紧凑视图", "Expanded View": "展开视图", "Hide Details": "隐藏详情", "Show Details": "显示详情",
    "Insert": "插入", "Insert at cursor": "在光标处插入", "Send to agent": "发送给智能体",
    "Attach": "附加", "Attach Context": "附加上下文", "Context Tokens": "上下文 Token 数",
    "Working Directory": "工作目录", "Remote Workspace": "远程工作区",
    "Check Connection": "检查连接", "Reconnecting...": "正在重新连接...", "Disconnected": "已断开连接",
    // 2.19.1 ~ 2.22.0 Additions (Checkpoints, Skills, Sidecars, Indexing, Memory & Token Breakdown)
    "Checkpoint": "检查点", "Checkpoints": "检查点", "Restore Checkpoint": "恢复检查点", "Create Checkpoint": "创建检查点",
    "Roll Back": "回滚", "Rollback": "回滚", "Revert to here": "还原到此处", "Revert to this step": "还原到此步骤",
    "Snapshot": "快照", "Snapshots": "快照",
    "Cached Tokens": "已缓存 Token", "Prompt Cache": "提示词缓存", "Cache Hit": "缓存命中", "Cache Miss": "缓存未命中",
    "Input Tokens": "输入 Token", "Output Tokens": "输出 Token", "Total Tokens": "总 Token 数", "Context Breakdown": "上下文明细",
    "Active Subagents": "活跃子智能体", "Running Subagents": "运行中的子智能体", "Delegate Task": "委派任务",
    "Delegated to": "已委派给", "Spawn Subagent": "创建子智能体", "Subagent Status": "子智能体状态",
    "Slash Commands": "斜杠命令", "Custom Commands": "自定义命令",
    "Active Rules": "生效规则", "Disabled Rules": "已禁用规则", "Project Rules": "项目规则", "Global Rules": "全局规则",
    "Remote Environment": "远程环境", "Connection Status": "连接状态", "Connecting...": "正在连接...",
    "Connected": "已连接", "Connection Failed": "连接失败", "Retry Connection": "重试连接", "Reconnecting": "正在重新连接",
    "Git Repository": "Git 仓库", "Branch": "分支", "Current Branch": "当前分支",
    "Staged Changes": "已暂存更改", "Unstaged Changes": "未暂存更改", "Untracked Files": "未跟踪文件",
    "Generate Commit Message": "生成提交说明", "Commit Message": "提交说明",
    "Discover Skills": "发现技能", "Browse Skills": "浏览技能", "Installed Skills": "已安装技能",
    "Workspace Skills": "工作区技能", "Global Skills": "全局技能", "Reload Skills": "重新加载技能",
    "Skill Details": "技能详情", "Workspace Rules": "工作区规则", "User Rules": "用户规则",
    "Plan Mode": "计划模式", "Act Mode": "执行模式", "Review Mode": "审阅模式",
    "Autonomous Execution": "自主执行", "Human in the Loop": "人工介入", "Steer Agent": "引导智能体",
    "Interrupt Agent": "中断智能体", "Force Stop": "强制停止", "Step-by-Step": "逐步执行",
    "Branch from Checkpoint": "从检查点分叉", "Restore State": "恢复状态", "Undo Turn": "撤销本轮",
    "Confirm Undo": "确认撤销", "confirm undo": "确认撤销",
    "Only the conversation will be rewound; your files will be left as-is.": "仅会倒回对话记录；您的文件将保持原样。",
    "Only the conversation will be rewound; your files will be left as-is": "仅会倒回对话记录；您的文件将保持原样。",
    "Revert file changes": "还原文件更改", "revert file changes": "还原文件更改",
    "Diff with Previous": "与上一版本对比", "File History": "文件历史", "Timeline": "时间线",
    "Subagent Logs": "子智能体日志", "Subagent Execution": "子智能体执行", "Delegate to Subagent": "委派给子智能体",
    "Subagent Finished": "子智能体已完成", "Subagent Terminated": "子智能体已终止",
    "Reasoning Tokens": "推理 Token", "Thinking Tokens": "思考 Token", "Context Compaction": "上下文压缩",
    "Context Limit": "上下文上限", "Token Usage Breakdown": "Token 使用明细", "Session Tokens": "会话 Token 数",
    "Tool Call": "工具调用", "Tool Response": "工具响应", "Tool Approved": "工具已批准", "Tool Denied": "工具已拒绝",
    "MCP Client": "MCP 客户端", "MCP Server Status": "MCP 服务器状态", "Connected Servers": "已连接服务器",
    "Restart MCP Server": "重启 MCP 服务器", "Configure Server": "配置服务器",
    "Remote Host": "远程主机", "SSH Connection": "SSH 连接", "Port Forwarding": "端口转发",
    "Collapse Details": "折叠详情", "Expand Details": "展开详情", "Scroll to Bottom": "滚动到底部",
    "Copy Code": "复制代码", "Apply Diff": "应用差异", "Show Full Output": "显示全部输出", "Truncated Output": "截断输出",
    "Index Workspace": "索引工作区", "Reindex Workspace": "重新索引工作区", "Indexing...": "正在索引...", "Indexing Complete": "索引完成",
    "Workspace Root": "工作区根目录", "Workspace Path": "工作区路径", "Switch to Workspace": "切换至工作区", "Active Workspace": "当前工作区",
    "Sidecars": "Sidecar 组件", "Sidecar Status": "Sidecar 状态", "Sidecar Containers": "Sidecar 容器", "Plugins": "插件", "Plugin Directory": "插件目录", "Installed Plugins": "已安装插件",
    "Reasoning Summary": "推理摘要", "Extended Thinking": "深度思考", "Thinking Speed": "思考速度", "Max Thinking Budget": "最大思考预算", "Thinking Tokens Budget": "思考 Token 预算",
    "Long-term Memory": "长期记忆", "Session Memory": "会话记忆", "Recall Memory": "检索记忆", "Forget Memory": "遗忘记忆", "Clear Agent Memory": "清除智能体记忆", "User Preferences": "用户偏好", "Project Context": "项目上下文", "System Memory": "系统记忆",
    "Open Diff in Editor": "在编辑器中打开差异", "Accept File": "接受文件", "Reject File": "拒绝文件", "Accept Hunk": "接受代码块", "Reject Hunk": "拒绝代码块", "Show Inline Diff": "显示行内差异", "Hide Diff": "隐藏差异", "Jump to Change": "跳转到更改", "Next Change": "下一个更改", "Previous Change": "上一个更改",
    "Diagnostics": "诊断信息", "System Health": "系统运行状况", "Export Diagnostics": "导出诊断信息", "Server Status": "服务器状态", "Connection Latency": "连接延迟", "Network Diagnostic": "网络诊断",
    // 2.22.x - 2.28.x Localization entries
    "Automations": "自动化",
    "Show All": "显示全部",
    "Split": "拆分",
    "Copy Project Name": "复制项目名称",
    "Project Settings": "项目设置",
    "Show in File Explorer": "在文件资源管理器中显示",
    "Delete Project": "删除项目",
    "Application": "应用程序",
    "Manage Antigravity app settings.": "管理 Antigravity 应用设置。",
    "Remote Control": "远程控制",
    "Enable Remote Control": "启用远程控制",
    "Work with local agents from another device.": "允许从其他设备访问本机智能体。",
    "Keep in Menu Bar": "保留在菜单栏",
    "The app will be accessible from the menu bar and will keep running in the background when all windows are closed.": "应用将可从菜单栏访问，关闭所有窗口后仍在后台运行。",
    "Prevent the computer from sleeping while the app is running.": "在应用运行时阻止计算机进入睡眠状态。",
    "Automation": "自动化", "Automate": "自动化", "Schedule": "计划",
    "Trigger": "触发器", "Triggers": "触发器", "Condition": "条件",
    "Run on Schedule": "按计划运行", "Run Now": "立即运行", "Last Run": "上次运行",
    "Next Run": "下次运行", "Automation Log": "自动化日志", "Automation History": "自动化历史",
    // General Settings: Global Permissions & Agent Behavior
    "Global Permissions": "全局权限",
    "Controls the actions the agent can take.": "控制智能体可以执行的操作。",
    "Controls the actions the agent can take": "控制智能体可以执行的操作",
    "Tool Permissions": "工具权限",
    "Modify permissions for file, terminal, and MCP tools.": "修改文件、终端和 MCP 工具的权限。",
    "Modify permissions for file, terminal, and MCP tools": "修改文件、终端和 MCP 工具的权限",
    "Plan Review Policy": "计划审阅策略",
    "Whether the agent asks you to review its documents.": "智能体是否请求您审阅其创建的文档。",
    "Whether the agent asks you to review its documents": "智能体是否请求您审阅其创建的文档",
    "Type / and select plan to have the agent generate a plan.": "输入 / 并选择 plan 让智能体生成计划。",
    "Type / and select plan to have the agent generate a plan": "输入 / 并选择 plan 让智能体生成计划",
    "and select": "并选择",
    "to have the agent generate a plan.": "让智能体生成计划。",
    "to have the agent generate a plan": "让智能体生成计划",
    "Modified in 1 project": "在 1 个项目中已修改",
    "Modified in 1 projects": "在 1 个项目中已修改",
    "Modified in 1 项目": "在 1 个项目中已修改",
    "Modified in 2 projects": "在 2 个项目中已修改",
    "Modified in 2 项目": "在 2 个项目中已修改",
    "Modified in 3 projects": "在 3 个项目中已修改",
    "Modified in 3 项目": "在 3 个项目中已修改",
    "Modified in 4 projects": "在 4 个项目中已修改",
    "Modified in 4 项目": "在 4 个项目中已修改",
    "Modified in 5 projects": "在 5 个项目中已修改",
    "Modified in 5 项目": "在 5 个项目中已修改",
    // Context Menu & Split options
    "Split Right": "向右拆分",
    "Split Down": "向下拆分",
    "Split Left": "向左拆分",
    "Split Up": "向上拆分",
    "Split in Editor": "在编辑器中拆分",
    "Replace With New": "替换为新对话",
    "Replace with New": "替换为新对话",
    "Replace with new": "替换为新对话",
    // Appearance Tab Contrast
    "Contrast": "对比度",
    "Strong": "高对比度",
    "Strong Contrast": "高对比度",
    "High Contrast": "高对比度",
    // Sidebar & Navigation
    "Show Less": "收起",
    "Show less": "收起",
    // Project Folders & Actions
    "+ Add Folder": "+ 添加文件夹",
    "Add Folder": "添加文件夹",
    "Remove Folder": "移除文件夹",
    // Agent Settings & Policy Dropdown options
    "Always Proceed": "始终继续",
    "Inherit Global": "继承全局设置",
    "Inherit global": "继承全局设置",
    "Allow": "允许",
    "Deny": "拒绝",
    // Security & Access Policies
    "Outside of folders file access policy": "工作文件夹之外的文件访问策略",
    "Outside of folder file access policy": "工作文件夹之外的文件访问策略",
    "Configures how the agent tries to access files outside of its working folders.": "配置智能体尝试访问其工作文件夹之外的文件时的方式。",
    "Terminal Command Auto Execution": "终端命令自动执行",
    "Controls whether terminal commands require your approval before running.": "控制终端命令在运行前是否需要您的批准。",
    "Enable Sandbox Mode (Preview)": "启用沙盒模式 (预览)",
    "Enable Sandbox Mode": "启用沙盒模式",
    "Sandbox Mode (Preview)": "沙盒模式 (预览)",
    "Sandbox Mode": "沙盒模式",
    "Restricts agent tools to a secure, isolated local sandbox.": "将智能体工具限制在安全、隔离的本地沙盒中。",
    // Model Selector & Usage Flyout
    "Leaving Soon": "即将下线",
    "Leaving soon": "即将下线",
    "Notice": "提示",
    "View Usage": "查看用量",
    "View usage": "查看用量",
    "Weekly Limit Remaining": "每周剩余额度",
    "Five Hour Limit Remaining": "五小时剩余额度",
    "Daily Limit Remaining": "每日剩余额度",
    "Monthly Limit Remaining": "每月剩余额度",
    "Session Limit Remaining": "会话剩余额度",
    "Limit Remaining": "剩余额度",
    // Project and App Settings (2.22.x - 2.28.x)
    "Manage project folders, agent settings, and permissions.": "管理项目文件夹、智能体设置以及权限。",
    "No folders added yet.": "尚未添加文件夹。",
    "No folders added yet": "尚未添加文件夹",
    "The breakdown below shows token usage from customizations like rules, skills, and MCP. If a budget is exceeded, large rules are demoted to path pointers and large customizations are excluded automatically.": "下方的明细展示了来自规则、技能和 MCP 等自定义项的 Token 使用情况。如果超出预算，大型规则将被降级为路径指针，大型自定义项将被自动排除。",
    "Keep the app accessible from the menu bar and running in the background when all windows are closed.": "保持应用可从菜单栏访问，并在所有窗口关闭后仍在后台运行。",
    "App version": "应用版本",
    "App Version": "应用版本",
    "Global": "全局",
    // Release & Updates (2.23.x - 2.42.0)
    "Release Notes": "版本说明",
    "Release notes": "版本说明",
    "What's New": "新功能与变化",
    "What's new": "新功能与变化",
    "Changelog": "更新日志",
    "Update Available": "有可用更新",
    "Check for updates": "检查更新",
    // Customizations & Security Presets (2.23.x - 2.42.0)
    "Other Customizations": "其他自定义项",
    "Other customizations": "其他自定义项",
    "Every command requires approval.": "每条命令都需要批准。",
    "Every command requires approval": "每条命令都需要批准",
    "Ask before sensitive operations.": "在执行敏感操作前进行询问。",
    "Ask before sensitive operations": "在执行敏感操作前进行询问",
    "Run all commands without restrictions.": "不受限制地运行所有命令。",
    "Run all commands without restrictions": "不受限制地运行所有命令",
    "Use Global Settings": "使用全局设置",
    "Use global settings": "使用全局设置",
    "Turbo": "极速模式",
    "Local": "本地",
    // Artifacts & Overview Panel
    "Implementation Plan": "实施计划",
    "Implementation plan": "实施计划",
    "implementation plan": "实施计划",
    "Walkthrough": "演练指南",
    "walkthrough": "演练指南",
    "Task List": "任务清单",
    "Analysis Results": "分析结果",
    "Research Notes": "调研笔记",
    "Experiment Results": "实验结果",
    // Overview Panel & Customize Sections (2.23.x - 2.42.0)
    "Customize Sections": "自定义版块",
    "Customize sections": "自定义版块",
    "customize sections": "自定义版块",
    "Subagents": "子智能体",
    "subagents": "子智能体",
    "Subagent": "子智能体",
    "Documents": "文档",
    "documents": "文档",
    "Links": "链接",
    "links": "链接",
    "Modified Files": "已修改文件",
    "Modified files": "已修改文件",
    "modified files": "已修改文件",
    "Uploads": "上传文件",
    "uploads": "上传文件",
    "Skills Used": "已使用技能",
    "Skills used": "已使用技能",
    "skills used": "已使用技能",
    "Rules Used": "已使用规则",
    "Rules used": "已使用规则",
    "rules used": "已使用规则",
    "Tools Used": "已使用工具",
    "Tools used": "已使用工具",
    "tools used": "已使用工具",
    // Search & Navigation Tooltips (2.23.x - 2.42.0)
    "Search Conversations Ctrl+K": "搜索对话 Ctrl+K",
    "Search conversations Ctrl+K": "搜索对话 Ctrl+K",
    "Search Conversations ⌘K": "搜索对话 ⌘K",
    "Search conversations ⌘K": "搜索对话 ⌘K",
    "Search Conversations Cmd+K": "搜索对话 Cmd+K",
    "Search conversations Cmd+K": "搜索对话 Cmd+K",
    "Search Conversations": "搜索对话",
    "Search conversations": "搜索对话",
    "Search Conversation": "搜索对话",
    "Search conversation": "搜索对话",
    "Search Conversations...": "搜索对话...",
    "Search conversations...": "搜索对话...",
    "Search Projects or Conversations": "搜索项目或对话",
    "Search projects or conversations": "搜索项目或对话",
    "Search Projects or Conversations...": "搜索项目或对话...",
    "Search projects or conversations...": "搜索项目或对话...",
    "Search by title or content": "按标题或内容搜索",
    "Search by title or content...": "按标题或内容搜索...",
    "No conversations found": "未找到对话",
    "No conversations found.": "未找到对话。",
    "Toggle Sidebar": "切换侧边栏",
    "Toggle sidebar": "切换侧边栏",
    "Collapse Sidebar": "折叠侧边栏",
    "Expand Sidebar": "展开侧边栏",
    "Go Back": "后退",
    "Go back": "后退",
    "Go Forward": "前进",
    "Go forward": "前进",
    // Overview Panel & Top Bar Tooltips (2.23.x - 2.42.0)
    "Toggle Overview Panel": "切换概览面板",
    "Toggle overview panel": "切换概览面板",
    "Toggle Overview": "切换概览",
    "Toggle overview": "切换概览",
    "Overview Panel": "概览面板",
    "Overview panel": "概览面板",
    "Toggle Artifacts Panel": "切换工件面板",
    "Toggle artifacts panel": "切换工件面板",
    "Toggle Artifacts": "切换工件",
    "Toggle artifacts": "切换工件",
    "Toggle Review Panel": "切换审阅面板",
    "Toggle review panel": "切换审阅面板",
    "Toggle Review": "切换审阅",
    "Toggle review": "切换审阅",
    "Toggle Terminal Panel": "切换终端面板",
    "Toggle terminal panel": "切换终端面板",
    "Toggle Panel": "切换面板",
    "Toggle panel": "切换面板",
    "Thinking": "思考过程",
    "thinking": "思考过程",
    "Analyzed": "已分析",
    "analyzed": "已分析",
    // Project Selector & Context Menu (2.26.0 - 2.42.0)
    "No Project": "无项目",
    "No project": "无项目",
    "no project": "无项目",
    "Mentions": "提及",
    "mentions": "提及",
    "Mention": "提及",
    "mention": "提及",
    "Actions": "操作",
    "actions": "操作",
    "Action": "操作",
    "action": "操作",
    // History Migration Notice (2.26.0 - 2.42.0)
    "This page is going away soon": "此页面即将下线",
    "This page is going away soon.": "此页面即将下线。",
    "This page is going away soon!": "此页面即将下线！",
    "Search conversations with 🔍 in the top left.": "在左上角使用 🔍 搜索对话。",
    "Search conversations with 🔍 in the top left": "在左上角使用 🔍 搜索对话",
    "搜索对话 with 🔍 in the top left.": "在左上角使用 🔍 搜索对话。",
    "搜索对话 with 🔍 in the top left": "在左上角使用 🔍 搜索对话",
    "with 🔍 in the top left.": "使用左上角的 🔍。",
    "with 🔍 in the top left": "使用左上角的 🔍",
    "in the top left.": "在左上角。",
    "in the top left": "在左上角",
    "View archived in the sidebar (☵ menu).": "在侧边栏中查看已归档项 (☵ 菜单)。",
    "View archived in the sidebar (☵ menu)": "在侧边栏中查看已归档项 (☵ 菜单)",
    "View archived in the sidebar.": "在侧边栏中查看已归档项。",
    "View archived in the sidebar": "在侧边栏中查看已归档项",
    "View archived": "查看已归档项",
    // Automations (2.26.0 - 2.42.0)
    "Create with Prompt": "使用提示词创建",
    "Create with prompt": "使用提示词创建",
    "create with prompt": "使用提示词创建",
    "Search automations...": "搜索自动化...",
    "Search automations": "搜索自动化",
    "Search Automations...": "搜索自动化...",
    "Search Automations": "搜索自动化",
    "No automations configured.": "尚未配置自动化。",
    "No automations configured": "尚未配置自动化",
    // Sidebar Sort & Options Menu (2.26.0 - 2.42.0)
    "Sort Projects": "项目排序",
    "Sort projects": "项目排序",
    "sort projects": "项目排序",
    "Custom Order": "自定义顺序",
    "Custom order": "自定义顺序",
    "custom order": "自定义顺序",
    "Display": "显示",
    "display": "显示",
    "Auto Pin": "自动置顶",
    "Auto pin": "自动置顶",
    "auto pin": "自动置顶",
    "Archived Only": "仅已归档",
    "Archived only": "仅已归档",
    "archived only": "仅已归档",
    "Mark All as Read": "全部标记为已读",
    "Mark all as read": "全部标记为已读",
    "mark all as read": "全部标记为已读",
    // Permissions & Settings (2.26.0 - 2.42.0)
    "Configure global allowed and denied resource permissions.": "配置全局允许和拒绝的资源权限。",
    "Configure global allowed and denied resource permissions": "配置全局允许和拒绝的资源权限",
    "Permission Preset": "权限预设",
    "Permission preset": "权限预设",
    "permission preset": "权限预设",
    "Auto (Preview)": "自动 (预览版)",
    "Auto (preview)": "自动 (预览版)",
    "Automatically decide if commands run.": "自动决定是否运行命令。",
    "Automatically decide if commands run": "自动决定是否运行命令",
    "Modified in": "已在",
    "Modified in ": "已在 ",
    "modified in": "已在",
    // Notifications & Sounds (2.26.0 - 2.42.0)
    "Manage your notification preferences.": "管理您的通知偏好设置。",
    "Manage your notification preferences": "管理您的通知偏好设置",
    "Enable Notifications for Agent": "启用智能体通知",
    "Enable notifications for agent": "启用智能体通知",
    "Show system notifications when your action is needed or the agent finishes.": "当需要您执行操作或智能体完成时显示系统通知。",
    "Show system notifications when your action is needed or the agent finishes": "当需要您执行操作或智能体完成时显示系统通知",
    "Sound": "声音",
    "sound": "声音",
    "Sounds": "声音",
    "sounds": "声音",
    "Enable Sounds for Agent": "启用智能体声音",
    "Enable sounds for agent": "启用智能体声音",
    "Play a sound when your action is needed or the agent finishes.": "当需要您执行操作或智能体完成时播放声音。",
    "Play a sound when your action is needed or the agent finishes": "当需要您执行操作或智能体完成时播放声音",
    "Volume": "音量",
    "volume": "音量",
    "Set the volume of agent sounds.": "设置智能体提示音的音量。",
    "Set the volume of agent sounds": "设置智能体提示音的音量",
    // Extensions & Overview Submenu (2.26.0 - 2.42.0)
    "Extensions": "扩展",
    "extensions": "扩展",
    "Extension": "扩展",
    "extension": "扩展",
    "Android Compose Preview": "Android Compose 预览",
    "Android Device Hub": "Android 设备中心",
    // Browser Settings & Tabs (Image 1)
    "Built-in Browser": "内置浏览器",
    "Built-in browser": "内置浏览器",
    "built-in browser": "内置浏览器",
    "Configure link opening and built-in browser preferences.": "配置链接打开方式和内置浏览器偏好设置。",
    "Configure link opening and built-in browser preferences": "配置链接打开方式和内置浏览器偏好设置",
    "Open Links In": "打开链接方式",
    "Open links in": "打开链接方式",
    "Choose where links open by default when clicked.": "选择点击链接时默认打开的位置。",
    "Choose where links open by default when clicked": "选择点击链接时默认打开的位置",
    "External Browser": "外部浏览器",
    "External browser": "外部浏览器",
    "external browser": "外部浏览器",
    "Browser Subagent": "浏览器子智能体",
    "Browser subagent": "浏览器子智能体",
    // Feedback & Legal (Image 2 & 4)
    "Give Feedback": "提供反馈",
    "Give feedback": "提供反馈",
    "give feedback": "提供反馈",
    "Remote Control Issue": "远程控制问题",
    "Remote control issue": "远程控制问题",
    "Legal Help": "法律帮助",
    "legal help": "法律帮助",
    "Visit Legal Help to ask for content changes for legal reasons.": "因法律原因申请更改内容，请访问 法律帮助。",
    "Visit Legal Help to ask for content changes for legal reasons": "因法律原因申请更改内容，请访问 法律帮助",
    "to ask for content changes for legal reasons.": "因法律原因申请更改内容。",
    "to ask for content changes for legal reasons": "因法律原因申请更改内容",
    // Keyboard Shortcuts (Image 3)
    "New Tab": "新建标签页",
    "new tab": "新建标签页",
    "Reopen Closed Tab": "重新打开关闭的标签页",
    "reopen closed tab": "重新打开关闭的标签页",
    "Move Conversation Up": "向上移动对话",
    "Move conversation up": "向上移动对话",
    "Move Conversation Down": "向下移动对话",
    "Move conversation down": "向下移动对话",
    "Previous Aux Pane Tab": "上一个辅助面板标签",
    "previous aux pane tab": "上一个辅助面板标签",
    "Next Aux Pane Tab": "下一个辅助面板标签",
    "next aux pane tab": "下一个辅助面板标签",
    "Archive This Conversation": "归档此对话",
    "archive this conversation": "归档此对话",
    "Toggle Maximize Auxiliary Pane": "切换最大化辅助面板",
    "toggle maximize auxiliary pane": "切换最大化辅助面板",
    "Toggle Terminal": "切换终端",
    "toggle terminal": "切换终端",
    // 2.42.0 Additions
    "No automations yet": "暂无自动化",
    "no automations yet": "暂无自动化",
    "Run a prompt on a schedule, like a morning summary of yesterday's changes. Runs show up here.": "按计划定时运行提示词，例如在早晨对昨日的变更生成摘要。运行记录会在此处显示。",
    "Run a prompt on a schedule, like a morning summary of yesterday's changes. Runs show up here": "按计划定时运行提示词，例如在早晨对昨日的变更生成摘要。运行记录会在此处显示",
    "Download Location": "下载位置",
    "download location": "下载位置",
    "Folder where files downloaded in the built-in browser are saved.": "内置浏览器下载的文件所保存的文件夹。",
    "Folder where files downloaded in the built-in browser are saved": "内置浏览器下载的文件所保存的文件夹",
    "Browsing History": "浏览历史",
    "browsing history": "浏览历史",
    "Clear visited URLs and autocomplete suggestions from the built-in browser.": "清除内置浏览器的访问 URL 及自动补全建议。",
    "Clear visited URLs and autocomplete suggestions from the built-in browser": "清除内置浏览器的访问 URL 及自动补全建议",
    "Change...": "更改...",
    "Voice mode": "语音模式",
    "Voice Mode": "语音模式",
    "voice mode": "语音模式",
    "Microphone": "麦克风",
    "microphone": "麦克风",
    "Input device for voice mode and dictation.": "用于语音模式和听写的输入设备。",
    "Input device for voice mode and dictation": "用于语音模式和听写的输入设备",
    "Conversation Steps": "对话步骤",
    "conversation steps": "对话步骤",
    "Choose how much detail is shown during a conversation.": "选择对话期间显示的详细程度。",
    "Choose how much detail is shown during a conversation": "选择对话期间显示的详细程度",
    "Verbose": "详细",
    "verbose": "详细",
    "Font": "字体",
    "font": "字体",
    "Chat Width": "对话宽度",
    "chat width": "对话宽度",
    "Fill": "填满",
    "fill": "填满",
    "Accessibility": "无障碍",
    "accessibility": "无障碍",
    "Screen Reader Mode": "屏幕阅读器模式",
    "screen reader mode": "屏幕阅读器模式",
    "Optimize the interface and terminal output for screen readers.": "为屏幕阅读器优化界面和终端输出。",
    "Optimize the interface and terminal output for screen readers": "为屏幕阅读器优化界面和终端输出",
    "Search shortcuts...": "搜索快捷键...",
    "Search shortcuts": "搜索快捷键",
    "search shortcuts...": "搜索快捷键...",
    "search shortcuts": "搜索快捷键",
    "Previous Side Panel Tab": "上一个侧边面板标签",
    "previous side panel tab": "上一个侧边面板标签",
    "Next Side Panel Tab": "下一个侧边面板标签",
    "next side panel tab": "下一个侧边面板标签",
    "Toggle Side Panel": "切换侧边面板",
    "toggle side panel": "切换侧边面板",
    "Toggle Maximize Side Panel": "切换最大化侧边面板",
    "toggle maximize side panel": "切换最大化侧边面板",
    // 2.42.0 Interface & Layout Additions
    "Configure built-in browser, link opening, and browser subagent preferences.": "配置内置浏览器、链接打开方式及浏览器子智能体偏好设置。",
    "Configure built-in browser, link opening, and browser subagent preferences": "配置内置浏览器、链接打开方式及浏览器子智能体偏好设置",
    "Configure allowed and denied URLs for the browser subagent (invoked with /browser). Requires Google Chrome.": "配置浏览器子智能体（通过 /browser 调用）允许和拒绝访问的 URL。需要 Google Chrome。",
    "Configure allowed and denied URLs for the browser subagent (invoked with /browser). Requires Google Chrome": "配置浏览器子智能体（通过 /browser 调用）允许和拒绝访问的 URL。需要 Google Chrome",
    "Configure allowed and denied URLs for the browser subagent": "配置浏览器子智能体允许和拒绝访问的 URL",
    "Welcome back": "欢迎回来",
    "Where should we pick up?": "我们该从哪里继续？",
    "Where should we pick up": "我们该从哪里继续？",
    "Local Permissions": "本地权限",
    "Local permissions": "本地权限",
    "Interface Layout": "界面布局",
    "interface layout": "界面布局",
    "Knowledge Work": "知识工作",
    "knowledge work": "知识工作",
    "Simplified interface for research, writing, and everyday tasks.": "适用于研究、写作和日常任务的精简界面。",
    "Simplified interface for research, writing, and everyday tasks": "适用于研究、写作和日常任务的精简界面",
    "Software Engineering": "软件工程",
    "software engineering": "软件工程",
    "Full interface for coding, developer tools, and managing agents.": "包含编码、开发者工具和智能体管理的完整界面。",
    "Full interface for coding, developer tools, and managing agents": "包含编码、开发者工具和智能体管理的完整界面",
    "Permission Details": "权限详情",
    "permission details": "权限详情",
    "Modify permissions for file and terminal tools.": "修改文件和终端工具的权限。",
    "Modify permissions for file and terminal tools": "修改文件和终端工具的权限",
    "Voice": "语音声音",
    "voice": "语音声音",
    "Not set": "未设置",
    "not set": "未设置",
    "The voice used in 语音模式. Powered by Gemini Live.": "在语音模式下使用的声音。由 Gemini Live 提供支持。",
    "The voice used in 语音模式. Powered by Gemini Live": "在语音模式下使用的声音。由 Gemini Live 提供支持",
    "The voice used in voice mode. Powered by Gemini Live.": "在语音模式下使用的声音。由 Gemini Live 提供支持。",
    "The voice used in voice mode. Powered by Gemini Live": "在语音模式下使用的声音。由 Gemini Live 提供支持",
    "How loud Antigravity's voice is.": "Antigravity 的语音音量大小。",
    "How loud Antigravity's voice is": "Antigravity 的语音音量大小",
    "Mute Voice Mic": "静音语音麦克风",
    "mute voice mic": "静音语音麦克风",
    "Mute Voice Speaker": "静音语音扬声器",
    "mute voice speaker": "静音语音扬声器",
    "Chat Layout": "对话布局",
    "chat layout": "对话布局",
    // 2.42.0 New Additions (Images 1-3)
    "Swarm": "蜂群协作 (Swarm)",
    "swarm": "蜂群协作 (Swarm)",
    "System default": "跟随系统",
    "system default": "跟随系统",
    "Submit Prompt (Alternate to Enter)": "提交提示词（回车备选键）",
    "submit prompt (alternate to enter)": "提交提示词（回车备选键）",
    "Enter always submits. This adds a second shortcut.": "回车键始终用于提交。此项可添加第二个快捷键。",
    "Enter always submits. This adds a second shortcut": "回车键始终用于提交。此项可添加第二个快捷键",
    "Jump to Previous Prompt": "跳转到上一个提示词",
    "jump to previous prompt": "跳转到上一个提示词",
    "Jump to Next Prompt": "跳转到下一个提示词",
    "jump to next prompt": "跳转到下一个提示词",
    "Pin / Unpin Conversation": "置顶 / 取消置顶对话",
    "pin / unpin conversation": "置顶 / 取消置顶对话",
    "what should we build today": "今天我们要做些什么",
    "what should we build today?": "今天我们要做些什么？",
    // 2.42.0 UI Additions (Input Box, Permissions, Shortcuts & Search Menu)
    "Input Box": "输入框",
    "input box": "输入框",
    "Queued messages": "排队消息",
    "queued messages": "排队消息",
    "Choose which key sends a message in the chat composer.": "选择在对话编辑框中发送消息的按键。",
    "Choose which key sends a message in the chat composer": "选择在对话编辑框中发送消息的按键",
    "Tool permissions": "工具权限",
    "tool permissions": "工具权限",
    "Network access rules": "网络访问规则",
    "network access rules": "网络访问规则",
    "Open Command Palette": "打开命令面板",
    "open command palette": "打开命令面板",
    "Close Tab": "关闭标签页",
    "close tab": "关闭标签页",
    "Open Keyboard Shortcuts": "打开键盘快捷键",
    "open keyboard shortcuts": "打开键盘快捷键",
    "Cancel Generation": "取消生成",
    "cancel generation": "取消生成",
    "Toggle Project Selector": "切换项目选择器",
    "toggle project selector": "切换项目选择器",
    "Find in Conversation": "在对话中查找",
    "find in conversation": "在对话中查找",
    "Comment on Selection": "评论所选内容",
    "comment on selection": "评论所选内容",
    "Side Question Selection": "辅助提问所选内容",
    "side question selection": "辅助提问所选内容",
    "Split Conversation Horizontally": "水平拆分对话",
    "split conversation horizontally": "水平拆分对话",
    "Split Conversation Vertically": "垂直拆分对话",
    "split conversation vertically": "垂直拆分对话",
    "Search or enter a URL": "搜索或输入 URL",
    "search or enter a url": "搜索或输入 URL",
    "Open File": "打开文件",
    "open file": "打开文件",
    "Side Question": "辅助提问",
    "side question": "辅助提问",
    "See all": "查看全部",
    "see all": "查看全部",
    "See All": "查看全部",
    "Change": "更改",
    "change": "更改",
    // Artifact Context Menu
    "Export Artifact": "导出工件",
    "export artifact": "导出工件",
    "Export as PDF": "导出为 PDF",
    "export as pdf": "导出为 PDF",
    "Export As PDF": "导出为 PDF",
    "Export as Markdown": "导出为 Markdown",
    "export as markdown": "导出为 Markdown",
    "Export as HTML": "导出为 HTML",
    "export as html": "导出为 HTML",
    // 2.42.0 Settings & Model & Browser Additions
    "Prevent sleep": "阻止休眠",
    "prevent sleep": "阻止休眠",
    "Keep in menu bar": "常驻菜单栏",
    "keep in menu bar": "常驻菜单栏",
    "Notification settings": "通知设置",
    "notification settings": "通知设置",
    "Automatic check for updates": "自动检查更新",
    "automatic check for updates": "自动检查更新",
    "Font size": "字体大小",
    "font size": "字体大小",
    "Conversation width": "对话宽度",
    "conversation width": "对话宽度",
    "Your plan: Google AI Pro": "当前计划：Google AI Pro",
    "your plan: google ai pro": "当前计划：Google AI Pro",
    "Enable AI credit overages": "启用 AI 积分超额使用",
    "enable ai credit overages": "启用 AI 积分超额使用",
    "Browser actuation rules": "浏览器操作规则",
    "browser actuation rules": "浏览器操作规则",
    "Configure allowed and denied URLs for the browser subagent. It runs in the built-in browser, so no separate browser install is needed.": "配置浏览器子智能体允许和拒绝访问的 URL。它在内置浏览器中运行，因此无需另行安装浏览器。",
    "Configure allowed and denied URLs for the browser subagent. It runs in the built-in browser, so no separate browser install is needed": "配置浏览器子智能体允许和拒绝访问的 URL。它在内置浏览器中运行，因此无需另行安装浏览器",
    // 2.42.0 Model Thinking Effort & Badge Additions
    "Thinking effort": "思考强度",
    "thinking effort": "思考强度",
    "Thinking Effort": "思考强度",
    "Extra High": "极高",
    "extra high": "极高",
    "Extra high": "极高",
    "Paid Pro": "付费 Pro",
    "paid pro": "付费 Pro",
    "Paid pro": "付费 Pro",
    "Controls how much time and quota the model spends reasoning before responding. Higher effort improves accuracy on hard problems, at the cost of slower responses and higher quota use.": "控制模型在响应前花费在推理上的时间和配额。较高的强度可以提高解决复杂难题的准确率，但代价是响应更慢且消耗更多配额。",
    "Controls how much time and quota the model spends reasoning before responding. Higher effort improves accuracy on hard problems, at the cost of slower responses and higher quota use": "控制模型在响应前花费在推理上的时间和配额。较高的强度可以提高解决复杂难题的准确率，但代价是响应更慢且消耗更多配额",
    // Slash Command Descriptions
    "Run until the specified goal is completely finished.": "持续运行直到指定目标完全达成。",
    "Run until the specified goal is completely finished": "持续运行直到指定目标完全达成",
    "Compact the conversation now (summarize history to free up the context window).": "立即压缩对话（汇总历史以释放上下文窗口）。",
    "Compact the conversation now (summarize history to free up the context window)": "立即压缩对话（汇总历史以释放上下文窗口）",
    "Run an instruction on a recurring schedule or as a one-time timer.": "按周期性计划或单次定时器运行指令。",
    "Run an instruction on a recurring schedule or as a one-time timer": "按周期性计划或单次定时器运行指令",
    "Invoke a browser agent for web tasks.": "调用浏览器智能体执行网页相关任务。",
    "Invoke a browser agent for web tasks": "调用浏览器智能体执行网页相关任务",
    "Plan carefully before executing a task.": "在执行任务前进行周密的计划。",
    "Plan carefully before executing a task": "在执行任务前进行周密的计划",
    "Interview me to align on a plan.": "通过提问访谈与我对齐方案设计。",
    "Interview me to align on a plan": "通过提问访谈与我对齐方案设计",
    "Invoke a team of agents to autonomously tackle large projects.": "调用智能体团队自主协作处理大型项目。",
    "Invoke a team of agents to autonomously tackle large projects": "调用智能体团队自主协作处理大型项目",
    "Reflect on recent successes or corrections to capture reusable skills or rules.": "反思近期成功或纠错经验，提炼可复用的技能或规则。",
    "Reflect on recent successes or corrections to capture reusable skills or rules": "反思近期成功或纠错经验，提炼可复用的技能或规则",
    "Invoke the Boost multi-agent orchestrator for complex tasks.": "针对复杂任务调用 Boost 多智能体编排器。",
    "Invoke the Boost multi-agent orchestrator for complex tasks": "针对复杂任务调用 Boost 多智能体编排器",
    // Skill Categories
    "Genomics": "基因组学",
    "genomics": "基因组学",
    "Chemistry": "化学",
    "chemistry": "化学",
    "Structural Biology": "结构生物学",
    "structural biology": "结构生物学",
    "Scientific Literature": "科学文献",
    "scientific literature": "科学文献",
    // Customizations & Marketplace UI (2.42.0)
    "Marketplace": "插件市场",
    "marketplace": "插件市场",
    "Installed": "已安装",
    "installed": "已安装",
    "Search customizations...": "搜索自定义项...",
    "Search customizations": "搜索自定义项",
    "search customizations...": "搜索自定义项...",
    "search customizations": "搜索自定义项",
    "Featured": "精选",
    "featured": "精选",
    "Details": "详情",
    "details": "详情",
    "+ Add": "+ 添加",
    "Build with Google": "基于 Google 构建",
    "Design, Creative & Media": "设计、创意与媒体",
    "Design, creative, and media tools.": "设计、创意和媒体工具。",
    "Design, creative, and media tools": "设计、创意和媒体工具",
    "Science": "科学研究",
    "science": "科学研究",
    "Agent skills, databases, and interactive viewers for scientific research.": "用于科学研究的智能体技能、数据库和交互式查看器。",
    "Agent skills, databases, and interactive viewers for scientific research": "用于科学研究的智能体技能、数据库和交互式查看器",
    "Productivity & Project Management": "效率与项目管理",
    "Plan work, track issues, sign documents, and manage your tasks and files.": "规划工作、跟踪问题、签署文档并管理您的任务与文件。",
    "Plan work, track issues, sign documents, and manage your tasks and files": "规划工作、跟踪问题、签署文档并管理您的任务与文件",
    "Cloud Hosting & Deployment": "云托管与部署",
    "Deploy and host your apps, sites, and their backends.": "部署并托管您的应用、网站及其后端服务。",
    "Deploy and host your apps, sites, and their backends": "部署并托管您的应用、网站及其后端服务",
    "APIs, services, and tools to build, test, secure, and run your apps.": "用于构建、测试、保护和运行应用的 API、服务和工具。",
    "APIs, services, and tools to build, test, secure, and run your apps": "用于构建、测试、保护和运行应用的 API、服务和工具",
    "Business": "商业与办公",
    "business": "商业与办公",
    "Payments, CRM, accounting, data, identity, customer support, marketing, and workflow automation.": "支付、CRM、财务、数据、身份认证、客服支持、营销和工作流自动化。",
    "Payments, CRM, accounting, data, identity, customer support, marketing, and workflow automation": "支付、CRM、财务、数据、身份认证、客服支持、营销和工作流自动化",
    "More Plugins": "更多插件",
    "Explore other marketplace customizations": "探索市场中的其他自定义扩展",
    "Connect to Google Workspace, including Docs, Sheets, Slides, Drive, Calendar, and Gmail.": "连接到 Google Workspace，包括 Docs、Sheets、Slides、Drive、Calendar 和 Gmail。",
    "Connect to Google Workspace, including Docs, Sheets, Slides, Drive, Calendar, and Gmail": "连接到 Google Workspace，包括 Docs、Sheets、Slides、Drive、Calendar 和 Gmail",
    "Build on Google's developer platforms, including Android, Chrome, Gemini, and Google Cloud.": "基于 Google 开发者平台进行构建，包括 Android、Chrome、Gemini 和 Google Cloud。",
    "Build on Google's developer platforms, including Android, Chrome, Gemini, and Google Cloud": "基于 Google 开发者平台进行构建，包括 Android、Chrome、Gemini 和 Google Cloud",
    // Plugin Details & Customizations UI (2.42.0)
    "Added": "已添加",
    "added": "已添加",
    "Context usage": "上下文用量",
    "Context Usage": "上下文用量",
    "context usage": "上下文用量",
    "MCP servers": "MCP 服务器",
    "mcp servers": "MCP 服务器",
    "UI plugins": "UI 插件",
    "ui plugins": "UI 插件",
    "UI Plugins": "UI 插件",
    "Mcp Tools": "MCP 工具",
    "mcp tools": "MCP 工具",
    "Prerequisites": "前置条件",
    "prerequisites": "前置条件",
    "Usage": "使用说明",
    "usage": "使用说明",
    "Data Handling and External Online Services": "数据处理与外部在线服务",
    "Terms of Use and Licensing": "使用条款与许可协议",
    "Licensing & Disclaimer": "许可与免责声明",
    "Science Overview": "科学研究概览 (Science Overview)",
    "Mass Spectrometry": "质谱分析 (Mass Spectrometry)",
    "Antigravity for science highlights, and an overview of the main science plugins.": "Antigravity 科学研究亮点及主要科学插件概览。",
    "Antigravity for science highlights, and an overview of the main science plugins": "Antigravity 科学研究亮点及主要科学插件概览",
    "AlphaGenome and major genetics databases to analyze DNA variants, gene regulation, and links between genes and disease.": "利用 AlphaGenome 与主流遗传学数据库分析 DNA 变体、基因调控以及基因与疾病之间的关联。",
    "AlphaFold, 3D visualization tools, and protein databases to explore protein structures, sequences, pathways, and drug interactions.": "AlphaFold、3D 可视化工具与蛋白质数据库，用于探索蛋白质结构、序列、通路及药物相互作用。",
    "Search scientific papers, clinical trials, FDA records, and historical texts.": "检索科学论文、临床试验、FDA 安全监管记录及古代文献。",
    "RDKit cheminformatics, reaction and property tools, plus ChEMBL and PubChem, to work with molecules, their properties, and bioactivity data.": "RDKit 化学信息学、反应与性质计算工具，以及 ChEMBL 与 PubChem 数据库，用于分子、理化性质及生物活性分析。",
    // 2.42.0 Permissions / Orchestrator / API Keys / Limits
    "Permissions": "权限",
    "Configure what the agent can do in local and remote conversations.": "配置智能体在本地和远程对话中可以执行的操作。",
    "Configure what the agent can do in local and remote conversations": "配置智能体在本地和远程对话中可以执行的操作",
    "This computer": "本机",
    "this computer": "本机",
    "Remote": "远程",
    "Controls permissions for remote conversations.": "控制远程对话的权限。",
    "Controls permissions for remote conversations": "控制远程对话的权限",
    "Upgrade to AI Ultra": "升级至 AI Ultra",
    "Orchestrator Settings": "编排器设置",
    "Choose the models Orchestrator uses. A larger, smarter orchestrator model with a faster, cheaper executor gives high quality for fewer tokens.": "选择编排器使用的模型。搭配更大更智能的编排模型与更快更便宜的执行模型，可用更少的 Token 获得高质量结果。",
    "Orchestrator Model": "编排器模型",
    "Plans the work, makes design decisions, and reviews the result. Pick a top-tier model. You can also pick one per conversation from the Orchestrator row in the model menu.": "负责规划工作、做出设计决策并审查结果。请选择顶级模型。您也可以在模型菜单的“编排器”行中为每个对话单独选择。",
    "Executor Model": "执行器模型",
    "Carries out the plan: searches, edits, builds, and tests. Pick a faster, cheaper model.": "负责执行计划：搜索、编辑、构建和测试。请选择更快、更便宜的模型。",
    "API Keys": "API 密钥",
    "your Google AI Studio key": "您的 Google AI Studio 密钥",
    "to use Gemini models at API pricing for chats on this computer.": "以便在本机的对话中按 API 定价使用 Gemini 模型。",
    "to use Gemini models at API pricing for chats on this computer": "以便在本机的对话中按 API 定价使用 Gemini 模型",
    "Gemini API Key": "Gemini API 密钥",
    "Enter API key": "输入 API 密钥",
    // 2.42.0 Additions
    "Update Ready": "更新已就绪",
    "Update Ready to Install": "更新已就绪，可以安装",
    "Install Update": "安装更新",
    "Skip This Version": "跳过此版本",
    "Copy Diagnostics": "复制诊断信息",
    "Reset All Settings": "重置所有设置",
    "Close Other Tabs": "关闭其他标签页",
    "Close Tabs to the Right": "关闭右侧标签页",
    "Close All Tabs": "关闭所有标签页",
    "Open in New Window": "在新窗口中打开",
    "Good response": "回答有帮助",
    "Bad response": "回答需改进",
    "Copy Response": "复制回复",
    "Regenerate": "重新生成",
    "Edit Message": "编辑消息",
    "Delete Message": "删除消息",
    "Attach File": "附加文件",
    "Attach Image": "附加图片",
    "Voice Input": "语音输入",
    "Stop Recording": "停止录制",
    "Focus Mode": "专注模式",
    "Compact Mode": "紧凑模式",
    // 2.42.0 UI Screenshots Additions
    "Seasonal touches": "节日装饰",
    "seasonal touches": "节日装饰",
    "Small holiday details through Jan 1": "至 1 月 1 日的小型节日细节装饰",
    "Small holiday details through Jan 1.": "至 1 月 1 日的小型节日细节装饰。",
    "Context and quota indicator": "上下文与配额指示器",
    "context and quota indicator": "上下文与配额指示器",
    "Show how full the context window is next to the send button. Click it for a breakdown and to see your model quota.": "在发送按钮旁显示上下文窗口的占用情况。点击可查看明细及模型配额。",
    "Show how full the context window is next to the send button. Click it for a breakdown and to see your model quota": "在发送按钮旁显示上下文窗口的占用情况。点击可查看明细及模型配额",
    "Side Panel": "侧边面板",
    "side panel": "侧边面板",
    "Floating chat input": "悬浮对话输入框",
    "floating chat input": "悬浮对话输入框",
    "Show a floating input bar at the bottom when the side panel is maximized.": "当侧边面板最大化时，在底部显示悬浮输入栏。",
    "Show a floating input bar at the bottom when the side panel is maximized": "当侧边面板最大化时，在底部显示悬浮输入栏",
    "Search Settings": "搜索设置",
    "search settings": "搜索设置",
    "Change…": "更改…",
    "Browsing data": "浏览数据",
    "browsing data": "浏览数据",
    "Clear history, cookies and site data from the built-in browser, or manage cookies for each site.": "清除内置浏览器的历史记录、Cookie 和网站数据，或按网站管理 Cookie。",
    "Clear history, cookies and site data from the built-in browser, or manage cookies for each site": "清除内置浏览器的历史记录、Cookie 和网站数据，或按网站管理 Cookie",
    "Manage": "管理",
    "manage": "管理",
    "Fork": "派生分支",
    "fork": "派生分支",
    "Fork conversation in this folder": "在此文件夹中派生对话分支",
    "Fork conversation in this folder.": "在此文件夹中派生对话分支。",
    // 2.42.0 Settings Additions
    "PREFERENCES": "偏好设置",
    "Preferences": "偏好设置",
    "preferences": "偏好设置",
    "Configure your interface layout, chat input, application behavior, and workspace defaults.": "配置界面布局、对话输入、应用行为和工作区默认设置。",
    "Configure your interface layout, chat input, application behavior, and workspace defaults": "配置界面布局、对话输入、应用行为和工作区默认设置",
    "Environments": "环境",
    "environments": "环境",
    "Configure remote control, network secrets, environment variables, and runtime settings for your local and remote environments.": "配置本地和远程环境的远程控制、网络密钥、环境变量及运行时设置。",
    "Configure remote control, network secrets, environment variables, and runtime settings for your local and remote environments": "配置本地和远程环境的远程控制、网络密钥、环境变量及运行时设置",
    "Configure voice mode and speech dictation preferences.": "配置语音模式和语音听写偏好设置。",
    "Configure voice mode and speech dictation preferences": "配置语音模式和语音听写偏好设置",
    "Device name": "设备名称",
    "Device Name": "设备名称",
    "device name": "设备名称",
    "Scan the code to open this device in Remote Control, or copy link.": "扫描二维码在远程控制中打开此设备，或复制链接。",
    "Scan the code to open this device in Remote Control, or copy link": "扫描二维码在远程控制中打开此设备，或复制链接",
    "Scan the code to open this device in Remote Control, or": "扫描二维码在远程控制中打开此设备，或",
    "copy link": "复制链接",
    "Copy link": "复制链接",
    "Copy Link": "复制链接"
  };

  const coreWords = {
    "create": "创建", "delete": "删除", "new": "新建", "edit": "编辑", "save": "保存", "cancel": "取消", "confirm": "确认",
    "close": "关闭", "open": "打开", "stop": "停止", "start": "启动", "run": "运行", "add": "添加", "remove": "移除",
    "update": "更新", "select": "选择", "clear": "清除", "search": "搜索", "find": "查找", "view": "查看", "show": "显示", "hide": "隐藏",
    "copy": "复制", "paste": "粘贴", "cut": "剪切", "rename": "重命名", "duplicate": "制作副本",
    "agent": "智能体", "agents": "智能体", "subagent": "子智能体", "subagents": "子智能体", "task": "任务", "tasks": "任务",
    "workspace": "工作区", "workspaces": "工作区", "directory": "目录", "folder": "文件夹", "file": "文件", "files": "文件",
    "command": "命令", "commands": "命令", "terminal": "终端", "console": "控制台", "output": "输出", "input": "输入",
    "error": "错误", "warning": "警告", "info": "信息", "success": "成功", "failed": "失败", "pending": "等待中", "running": "运行中",
    "yes": "是", "true": "真", "false": "假", "on": "开", "off": "关", "enable": "启用", "disable": "禁用"
  };

  function translateText(text, node) {
    if (!text || typeof text !== 'string') return text;
    let trimmed = text.trim();
    if (!trimmed) return text;

    if (dictionary[trimmed]) {
      return text.replace(trimmed, dictionary[trimmed]);
    }
    
    // Dynamic Regex Translations
    let m;
    if ((m = trimmed.match(/^Built-in Browser$/i))) {
      return text.replace(trimmed, "内置浏览器");
    }
    if ((m = trimmed.match(/^External Browser$/i))) {
      return text.replace(trimmed, "外部浏览器");
    }
    if ((m = trimmed.match(/^Open Links In$/i))) {
      return text.replace(trimmed, "打开链接方式");
    }
    if ((m = trimmed.match(/^Browser Subagent$/i))) {
      return text.replace(trimmed, "浏览器子智能体");
    }
    if ((m = trimmed.match(/^Give Feedback$/i))) {
      return text.replace(trimmed, "提供反馈");
    }
    if ((m = trimmed.match(/^Remote Control Issue$/i))) {
      return text.replace(trimmed, "远程控制问题");
    }
    if ((m = trimmed.match(/^New Tab$/i))) {
      return text.replace(trimmed, "新建标签页");
    }
    if ((m = trimmed.match(/^Reopen Closed Tab$/i))) {
      return text.replace(trimmed, "重新打开关闭的标签页");
    }
    if ((m = trimmed.match(/^Move Conversation Up$/i))) {
      return text.replace(trimmed, "向上移动对话");
    }
    if ((m = trimmed.match(/^Move Conversation Down$/i))) {
      return text.replace(trimmed, "向下移动对话");
    }
    if ((m = trimmed.match(/^Previous Aux Pane Tab$/i))) {
      return text.replace(trimmed, "上一个辅助面板标签");
    }
    if ((m = trimmed.match(/^Next Aux Pane Tab$/i))) {
      return text.replace(trimmed, "下一个辅助面板标签");
    }
    if ((m = trimmed.match(/^Archive This Conversation$/i))) {
      return text.replace(trimmed, "归档此对话");
    }
    if ((m = trimmed.match(/^Toggle Maximize Auxiliary Pane$/i))) {
      return text.replace(trimmed, "切换最大化辅助面板");
    }
    if ((m = trimmed.match(/^Toggle Terminal$/i))) {
      return text.replace(trimmed, "切换终端");
    }
    // 2.42.0 Regex
    if ((m = trimmed.match(/^(?:Hi|Hello)\s+([^,]+),\s+what can we get done today\??$/i))) {
      return text.replace(trimmed, "您好 " + m[1] + "，今天我们可以做些什么？");
    }
    if ((m = trimmed.match(/^what can we get done today\??$/i))) {
      return text.replace(trimmed, "今天我们可以做些什么？");
    }
    if ((m = trimmed.match(/^(?:否|No)\s+automations yet$/i))) {
      return text.replace(trimmed, "暂无自动化");
    }
    if ((m = trimmed.match(/^automations yet$/i))) {
      return text.replace(trimmed, "暂无自动化");
    }
    if ((m = trimmed.match(/^Previous Side Panel Tab$/i))) {
      return text.replace(trimmed, "上一个侧边面板标签");
    }
    if ((m = trimmed.match(/^Next Side Panel Tab$/i))) {
      return text.replace(trimmed, "下一个侧边面板标签");
    }
    if ((m = trimmed.match(/^Toggle Side Panel$/i))) {
      return text.replace(trimmed, "切换侧边面板");
    }
    if ((m = trimmed.match(/^Toggle Maximize Side Panel$/i))) {
      return text.replace(trimmed, "切换最大化侧边面板");
    }
    if ((m = trimmed.match(/^Search shortcuts(?:\.\.\.)?$/i))) {
      return text.replace(trimmed, "搜索快捷键...");
    }
    if ((m = trimmed.match(/^Voice [Mm]ode$/i))) {
      return text.replace(trimmed, "语音模式");
    }
    if ((m = trimmed.match(/^Conversation Steps$/i))) {
      return text.replace(trimmed, "对话步骤");
    }
    if ((m = trimmed.match(/^Screen Reader Mode$/i))) {
      return text.replace(trimmed, "屏幕阅读器模式");
    }
    if ((m = trimmed.match(/^Download Location$/i))) {
      return text.replace(trimmed, "下载位置");
    }
    if ((m = trimmed.match(/^Browsing History$/i))) {
      return text.replace(trimmed, "浏览历史");
    }
    if ((m = trimmed.match(/^Chat Width$/i))) {
      return text.replace(trimmed, "对话宽度");
    }
    if ((m = trimmed.match(/^Accessibility$/i))) {
      return text.replace(trimmed, "无障碍");
    }
    if ((m = trimmed.match(/^Microphone$/i))) {
      return text.replace(trimmed, "麦克风");
    }
    if ((m = trimmed.match(/^Welcome back,\s*([^,\s]+@[^,\s]+)\.\s*Where should we pick up\??$/i))) {
      return text.replace(trimmed, "欢迎回来，" + m[1] + "。我们该从哪里继续？");
    }
    if ((m = trimmed.match(/^Welcome back,\s*(.+?)\.\s*Where should we pick up\??$/i))) {
      return text.replace(trimmed, "欢迎回来，" + m[1] + "。我们该从哪里继续？");
    }
    if ((m = trimmed.match(/^Where should we pick up\??$/i))) {
      return text.replace(trimmed, "我们该从哪里继续？");
    }
    if ((m = trimmed.match(/^(?:Hey|Hi|Hello)\s+([^,\s]+@[^,\s]+),\s*what should we build today\??$/i))) {
      return text.replace(trimmed, "您好 " + m[1] + "，今天我们要做些什么？");
    }
    if ((m = trimmed.match(/^(?:Hey|Hi|Hello)\s+(.+?),\s*what should we build today\??$/i))) {
      return text.replace(trimmed, "您好 " + m[1] + "，今天我们要做些什么？");
    }
    if ((m = trimmed.match(/^what should we build today\??$/i))) {
      return text.replace(trimmed, "今天我们要做些什么？");
    }
    if ((m = trimmed.match(/^Submit Prompt\s*\((?:Alternate to Enter|替代回车)\)$/i))) {
      return text.replace(trimmed, "提交提示词（回车备选键）");
    }
    if ((m = trimmed.match(/^Jump to Previous Prompt$/i))) {
      return text.replace(trimmed, "跳转到上一个提示词");
    }
    if ((m = trimmed.match(/^Jump to Next Prompt$/i))) {
      return text.replace(trimmed, "跳转到下一个提示词");
    }
    if ((m = trimmed.match(/^Pin\s*\/\s*Unpin Conversation$/i))) {
      return text.replace(trimmed, "置顶 / 取消置顶对话");
    }
    if ((m = trimmed.match(/^Swarm$/i))) {
      return text.replace(trimmed, "蜂群协作 (Swarm)");
    }
    if ((m = trimmed.match(/^System default$/i))) {
      return text.replace(trimmed, "跟随系统");
    }
    // 2.42.0 Regex Additions
    if ((m = trimmed.match(/^Tool permissions(?:\s+(\d+))?$/i))) {
      return text.replace(trimmed, m[1] ? "工具权限 " + m[1] : "工具权限");
    }
    if ((m = trimmed.match(/^Network access rules(?:\s+(\d+))?$/i))) {
      return text.replace(trimmed, m[1] ? "网络访问规则 " + m[1] : "网络访问规则");
    }
    if ((m = trimmed.match(/^Input Box$/i))) {
      return text.replace(trimmed, "输入框");
    }
    if ((m = trimmed.match(/^Queued messages$/i))) {
      return text.replace(trimmed, "排队消息");
    }
    if ((m = trimmed.match(/^Open Command Palette$/i))) {
      return text.replace(trimmed, "打开命令面板");
    }
    if ((m = trimmed.match(/^Close Tab$/i))) {
      return text.replace(trimmed, "关闭标签页");
    }
    if ((m = trimmed.match(/^Open Keyboard Shortcuts$/i))) {
      return text.replace(trimmed, "打开键盘快捷键");
    }
    if ((m = trimmed.match(/^Cancel Generation$/i))) {
      return text.replace(trimmed, "取消生成");
    }
    if ((m = trimmed.match(/^Toggle Project Selector$/i))) {
      return text.replace(trimmed, "切换项目选择器");
    }
    if ((m = trimmed.match(/^Find in Conversation$/i))) {
      return text.replace(trimmed, "在对话中查找");
    }
    if ((m = trimmed.match(/^Comment on Selection$/i))) {
      return text.replace(trimmed, "评论所选内容");
    }
    if ((m = trimmed.match(/^Side Question Selection$/i))) {
      return text.replace(trimmed, "辅助提问所选内容");
    }
    if ((m = trimmed.match(/^Split Conversation Horizontally$/i))) {
      return text.replace(trimmed, "水平拆分对话");
    }
    if ((m = trimmed.match(/^Split Conversation Vertically$/i))) {
      return text.replace(trimmed, "垂直拆分对话");
    }
    if ((m = trimmed.match(/^Search or enter a URL$/i))) {
      return text.replace(trimmed, "搜索或输入 URL");
    }
    if ((m = trimmed.match(/^Open File$/i))) {
      return text.replace(trimmed, "打开文件");
    }
    if ((m = trimmed.match(/^Side Question$/i))) {
      return text.replace(trimmed, "辅助提问");
    }
    if ((m = trimmed.match(/^See all$/i))) {
      return text.replace(trimmed, "查看全部");
    }
    if ((m = trimmed.match(/^Export Artifact$/i))) {
      return text.replace(trimmed, "导出工件");
    }
    if ((m = trimmed.match(/^Export as PDF$/i))) {
      return text.replace(trimmed, "导出为 PDF");
    }
    if ((m = trimmed.match(/^Export as (Markdown|HTML)$/i))) {
      return text.replace(trimmed, "导出为 " + m[1]);
    }
    // 2.42.0 Regex Additions
    if ((m = trimmed.match(/^Prevent sleep$/i))) {
      return text.replace(trimmed, "阻止休眠");
    }
    if ((m = trimmed.match(/^Device name$/i))) {
      return text.replace(trimmed, "设备名称");
    }
    if ((m = trimmed.match(/^Scan the code to open this device in Remote Control, or copy link\.?$/i))) {
      return text.replace(trimmed, "扫描二维码在远程控制中打开此设备，或复制链接。");
    }
    if ((m = trimmed.match(/^Scan the code to open this device in Remote Control, or$/i))) {
      return text.replace(trimmed, "扫描二维码在远程控制中打开此设备，或");
    }
    if ((m = trimmed.match(/^copy link$/i))) {
      return text.replace(trimmed, "复制链接");
    }
    if ((m = trimmed.match(/^Keep in menu bar$/i))) {
      return text.replace(trimmed, "常驻菜单栏");
    }
    if ((m = trimmed.match(/^Notification settings$/i))) {
      return text.replace(trimmed, "通知设置");
    }
    if ((m = trimmed.match(/^Automatic check for updates$/i))) {
      return text.replace(trimmed, "自动检查更新");
    }
    if ((m = trimmed.match(/^Font size$/i))) {
      return text.replace(trimmed, "字体大小");
    }
    if ((m = trimmed.match(/^Conversation width$/i))) {
      return text.replace(trimmed, "对话宽度");
    }
    if ((m = trimmed.match(/^Your plan:\s*(.+)$/i))) {
      return text.replace(trimmed, "当前计划：" + m[1]);
    }
    if ((m = trimmed.match(/^Enable AI credit overages$/i))) {
      return text.replace(trimmed, "启用 AI 积分超额使用");
    }
    if ((m = trimmed.match(/^Browser actuation rules$/i))) {
      return text.replace(trimmed, "浏览器操作规则");
    }
    // 2.42.0 Thinking Effort & Badges
    if ((m = trimmed.match(/^Thinking effort$/i))) {
      return text.replace(trimmed, "思考强度");
    }
    if ((m = trimmed.match(/^Extra High$/i))) {
      return text.replace(trimmed, "极高");
    }
    if ((m = trimmed.match(/^Paid Pro$/i))) {
      return text.replace(trimmed, "付费 Pro");
    }
    if ((m = trimmed.match(/^Genomics$/i))) {
      return text.replace(trimmed, "基因组学");
    }
    if ((m = trimmed.match(/^Chemistry$/i))) {
      return text.replace(trimmed, "化学");
    }
    if ((m = trimmed.match(/^Structural Biology$/i))) {
      return text.replace(trimmed, "结构生物学");
    }
    if ((m = trimmed.match(/^Scientific Literature$/i))) {
      return text.replace(trimmed, "科学文献");
    }
    // Customizations & Marketplace Regex
    if ((m = trimmed.match(/^\+\s*See\s+(\d+)\s+more$/i))) {
      return text.replace(trimmed, "+ 查看其余 " + m[1] + " 项");
    }
    if ((m = trimmed.match(/^See\s+(\d+)\s+more$/i))) {
      return text.replace(trimmed, "查看其余 " + m[1] + " 项");
    }
    if ((m = trimmed.match(/^Search customizations(?:\.\.\.)?$/i))) {
      return text.replace(trimmed, "搜索自定义项...");
    }
    if ((m = trimmed.match(/^Controls how much time and quota the model spends reasoning before responding\. Higher effort improves accuracy on hard problems, at the cost of slower responses and higher quota use\.?$/i))) {
      return text.replace(trimmed, "控制模型在响应前花费在推理上的时间和配额。较高的强度可以提高解决复杂难题的准确率，但代价是响应更慢且消耗更多配额。");
    }
    if ((m = trimmed.match(/^Welcome back,\s*([^,\s]+@[^,\s]+)\.?$/i))) {
      return text.replace(trimmed, "欢迎回来，" + m[1] + "。");
    }
    if ((m = trimmed.match(/^Welcome back,\s*(.+?)\.?$/i))) {
      return text.replace(trimmed, "欢迎回来，" + m[1] + "。");
    }
    if ((m = trimmed.match(/^Welcome back\??$/i))) {
      return text.replace(trimmed, "欢迎回来");
    }
    if ((m = trimmed.match(/^Interface Layout$/i))) {
      return text.replace(trimmed, "界面布局");
    }
    if ((m = trimmed.match(/^Knowledge Work$/i))) {
      return text.replace(trimmed, "知识工作");
    }
    if ((m = trimmed.match(/^Software Engineering$/i))) {
      return text.replace(trimmed, "软件工程");
    }
    if ((m = trimmed.match(/^Permission Details$/i))) {
      return text.replace(trimmed, "权限详情");
    }
    if ((m = trimmed.match(/^Chat Layout$/i))) {
      return text.replace(trimmed, "对话布局");
    }
    if ((m = trimmed.match(/^Mute Voice Mic$/i))) {
      return text.replace(trimmed, "静音语音麦克风");
    }
    if ((m = trimmed.match(/^Mute Voice Speaker$/i))) {
      return text.replace(trimmed, "静音语音扬声器");
    }
    if ((m = trimmed.match(/^Not set$/i))) {
      return text.replace(trimmed, "未设置");
    }
    if ((m = trimmed.match(/^The voice used in (?:voice mode|语音模式)\.\s*Powered by Gemini Live\.?$/i))) {
      return text.replace(trimmed, "在语音模式下使用的声音。由 Gemini Live 提供支持。");
    }
    if ((m = trimmed.match(/^How loud Antigravity's voice is\.?$/i))) {
      return text.replace(trimmed, "Antigravity 的语音音量大小。");
    }
    if ((m = trimmed.match(/^Auto\s*\(Preview\)$/i))) {
      return text.replace(trimmed, "自动 (预览版)");
    }
    if ((m = trimmed.match(/^Permission Preset$/i))) {
      return text.replace(trimmed, "权限预设");
    }
    if ((m = trimmed.match(/^Enable Notifications for Agent$/i))) {
      return text.replace(trimmed, "启用智能体通知");
    }
    if ((m = trimmed.match(/^Enable Sounds for Agent$/i))) {
      return text.replace(trimmed, "启用智能体声音");
    }
    if ((m = trimmed.match(/^Android Compose Preview$/i))) {
      return text.replace(trimmed, "Android Compose 预览");
    }
    if ((m = trimmed.match(/^Android Device Hub$/i))) {
      return text.replace(trimmed, "Android 设备中心");
    }
    if ((m = trimmed.match(/^Biomolecular Structure Viewer$/i))) {
      return text.replace(trimmed, "生物分子结构查看器");
    }
    if ((m = trimmed.match(/^(?:Search conversations|搜索对话)\s+with\s+(.*?)\s+in the top left\.?$/i))) {
      return text.replace(trimmed, "在左上角使用 " + m[1] + " 搜索对话。");
    }
    if ((m = trimmed.match(/^with\s+(.*?)\s+in the top left\.?$/i))) {
      return text.replace(trimmed, "使用左上角的 " + m[1] + "。");
    }
    if ((m = trimmed.match(/^View archived in the sidebar\s*\(([^\)]+)\)\.?$/i))) {
      return text.replace(trimmed, "在侧边栏中查看已归档项 (" + m[1] + ")。");
    }
    if ((m = trimmed.match(/^Create with Prompt$/i))) {
      return text.replace(trimmed, "使用提示词创建");
    }
    if ((m = trimmed.match(/^Search automations(?:\.\.\.)?$/i))) {
      return text.replace(trimmed, "搜索自动化...");
    }
    if ((m = trimmed.match(/^No automations configured\.?$/i))) {
      return text.replace(trimmed, "尚未配置自动化。");
    }
    if ((m = trimmed.match(/^Sort Projects$/i))) {
      return text.replace(trimmed, "项目排序");
    }
    if ((m = trimmed.match(/^Custom Order$/i))) {
      return text.replace(trimmed, "自定义顺序");
    }
    if ((m = trimmed.match(/^Mark All as Read$/i))) {
      return text.replace(trimmed, "全部标记为已读");
    }
    if ((m = trimmed.match(/^Auto Pin$/i))) {
      return text.replace(trimmed, "自动置顶");
    }
    if ((m = trimmed.match(/^Archived Only$/i))) {
      return text.replace(trimmed, "仅已归档");
    }
    if ((m = trimmed.match(/^Toggle Overview Panel(?:\s*[\(\[]?([A-Za-z0-9\+\-\^⌘⌥⇧]+)[\)\]]?)?$/i))) {
      return text.replace(trimmed, m[1] ? "切换概览面板 " + m[1] : "切换概览面板");
    }
    if ((m = trimmed.match(/^Toggle Artifacts Panel(?:\s*[\(\[]?([A-Za-z0-9\+\-\^⌘⌥⇧]+)[\)\]]?)?$/i))) {
      return text.replace(trimmed, m[1] ? "切换工件面板 " + m[1] : "切换工件面板");
    }
    if ((m = trimmed.match(/^Analyzed\s+(.+)$/))) {
      return text.replace(trimmed, "已分析 " + m[1]);
    }
    if ((m = trimmed.match(/^Search Conversations(?:\s*[\(\[]?([A-Za-z0-9\+\-\^⌘⌥⇧]+)[\)\]]?)?$/i))) {
      return text.replace(trimmed, m[1] ? "搜索对话 " + m[1] : "搜索对话");
    }
    if ((m = trimmed.match(/^Customize Sections$/i))) {
      return text.replace(trimmed, "自定义版块");
    }
    if ((m = trimmed.match(/^Documents(?:\s+(\d+))?$/i))) {
      return text.replace(trimmed, m[1] ? "文档 " + m[1] : "文档");
    }
    if ((m = trimmed.match(/^Links(?:\s+(\d+))?$/i))) {
      return text.replace(trimmed, m[1] ? "链接 " + m[1] : "链接");
    }
    if ((m = trimmed.match(/^Modified Files(?:\s+(\d+))?$/i))) {
      return text.replace(trimmed, m[1] ? "已修改文件 " + m[1] : "已修改文件");
    }
    if ((m = trimmed.match(/^Uploads(?:\s+(\d+))?$/i))) {
      return text.replace(trimmed, m[1] ? "上传文件 " + m[1] : "上传文件");
    }
    if ((m = trimmed.match(/^Skills Used(?:\s+(\d+))?$/i))) {
      return text.replace(trimmed, m[1] ? "已使用技能 " + m[1] : "已使用技能");
    }
    if ((m = trimmed.match(/^Rules Used(?:\s+(\d+))?$/i))) {
      return text.replace(trimmed, m[1] ? "已使用规则 " + m[1] : "已使用规则");
    }
    if ((m = trimmed.match(/^Tools Used(?:\s+(\d+))?$/i))) {
      return text.replace(trimmed, m[1] ? "已使用工具 " + m[1] : "已使用工具");
    }
    if ((m = trimmed.match(/^Modified in (\d+)(?:\s*(?:projects?|项目))?$/i))) {
      return text.replace(trimmed, "在 " + m[1] + " 个项目中已修改");
    }
    if ((m = trimmed.match(/^Resets? in (.+)$/i))) {
      let timeStr = m[1]
        .replace(/(\d+)\s*d(ays?)?/gi, "$1天 ")
        .replace(/(\d+)\s*h(ours?)?/gi, "$1小时 ")
        .replace(/(\d+)\s*m(in(utes?)?)?/gi, "$1分钟 ")
        .replace(/(\d+)\s*s(ec(onds?)?)?/gi, "$1秒 ")
        .trim();
      return text.replace(trimmed, timeStr + "后重置");
    }
    if ((m = trimmed.match(/^(\d+(\.\d+)?)% of the customization budget is available\.$/))) {
      return text.replace(trimmed, "自定义项预算可用额度为 " + m[1] + "%。");
    }
    if ((m = trimmed.match(/^Show (\d+) breakdown$/))) {
      return text.replace(trimmed, "显示 " + m[1] + " 项明细");
    }
    if ((m = trimmed.match(/^Show (\d+) breakdowns$/))) {
      return text.replace(trimmed, "显示 " + m[1] + " 项明细");
    }
    if ((m = trimmed.match(/^Learn more about (.+)$/))) {
      return text.replace(trimmed, "了解更多关于 " + (dictionary[m[1]] || m[1]) + " 的信息");
    }
    if ((m = trimmed.match(/^You have used some of your weekly limit, it will fully refresh in (.*)\.$/))) {
      let timeStr = m[1].replace(/days?/g, "天").replace(/hours?/g, "小时").replace(/minutes?/g, "分钟").replace(/,/g, "");
      return text.replace(trimmed, "您已使用部分每周限额，它将在 " + timeStr + " 后完全重置。");
    }
    if ((m = trimmed.match(/^You have used some of your 5-hour limit, it will fully refresh in (.*)\.$/))) {
      let timeStr = m[1].replace(/days?/g, "天").replace(/hours?/g, "小时").replace(/minutes?/g, "分钟").replace(/,/g, "");
      return text.replace(trimmed, "您已使用部分五小时限额，它将在 " + timeStr + " 后完全重置。");
    }
    if ((m = trimmed.match(/^Available AI Credits: ([\d,]+)$/))) {
      return text.replace(trimmed, "可用 AI 积分: " + m[1]);
    }
    if ((m = trimmed.match(/^Send feedback as (.+)$/))) {
      return text.replace(trimmed, "以 " + m[1] + " 的身份发送反馈");
    }
    if ((m = trimmed.match(/^(\+?\d+) more lines$/))) {
      return text.replace(trimmed, "更多 " + m[1] + " 行");
    }
    if ((m = trimmed.match(/^(\d+) files? changed$/))) {
      return text.replace(trimmed, m[1] + " 个文件已修改");
    }
    // Bulletproof fallback replacements for stubborn text fragments
    if (text.indexOf("Controls the actions the agent can take") !== -1) {
      text = text.replace(/Controls the actions the agent can take\.?/g, "控制智能体可以执行的操作。");
    }
    if (text.indexOf("Whether the agent asks you to review its documents") !== -1) {
      text = text.replace(/Whether the agent asks you to review its documents\.?/g, "智能体是否请求您审阅其创建的文档。");
    }
    if (text.indexOf("Modified in") !== -1) {
      text = text.replace(/Modified in\s+(\d+)\s*(?:projects?|项目)?/gi, "在 $1 个项目中已修改");
      text = text.replace(/Modified in\s*/gi, "在 ");
    }
    if (node && node.parentElement && (node.parentElement.textContent.indexOf("Modified in") !== -1 || node.parentElement.textContent.indexOf("已在") !== -1 || node.parentElement.textContent.indexOf("在") !== -1)) {
      if (trimmed === "项目" || trimmed === "projects" || trimmed === "project") {
        return text.replace(trimmed, "个项目中修改");
      }
    }
    if (text.indexOf("to have the agent generate a plan") !== -1) {
      text = text.replace(/Type\s*(\/?)\s*and select\s*([a-zA-Z0-9_\-]+)\s*to have the agent generate a plan\.?/gi, "输入 $1 并选择 $2 让智能体生成计划。");
      text = text.replace(/to have the agent generate a plan\.?/gi, "让智能体生成计划。");
    }
    if (trimmed === "Type" && node && node.parentElement && (node.parentElement.textContent.indexOf("plan") !== -1 || node.parentElement.textContent.indexOf("generate") !== -1)) {
      return text.replace(trimmed, "输入");
    }
    if (text.indexOf("Restricts agent tools to a secure") !== -1) {
      text = text.replace(/Restricts agent tools to a secure, isolated local sandbox\.?/g, "将智能体工具限制在安全、隔离的本地沙盒中。");
    }
    if (text.indexOf("Controls whether terminal commands require your approval") !== -1) {
      text = text.replace(/Controls whether terminal commands require your approval before running\.?/g, "控制终端命令在运行前是否需要您的批准。");
    }
    if (text.indexOf("Configures how the agent tries to access files outside") !== -1) {
      text = text.replace(/Configures how the agent tries to access files outside of its working folders\.?/g, "配置智能体尝试访问其工作文件夹之外的文件时的方式。");
    }
    if (text.indexOf("Resets in") !== -1 || text.indexOf("resets in") !== -1) {
      text = text.replace(/Resets? in\s+([0-9a-zA-Z\s]+)/gi, function(match, timePart) {
        let timeStr = timePart
          .replace(/(\d+)\s*d(ays?)?/gi, "$1天 ")
          .replace(/(\d+)\s*h(ours?)?/gi, "$1小时 ")
          .replace(/(\d+)\s*m(in(utes?)?)?/gi, "$1分钟 ")
          .replace(/(\d+)\s*s(ec(onds?)?)?/gi, "$1秒 ")
          .trim();
        return timeStr + "后重置";
      });
    }
    if (text.indexOf("Every command requires approval") !== -1) {
      text = text.replace(/Every command requires approval\.?/g, "每条命令都需要批准。");
    }
    if (text.indexOf("Ask before sensitive operations") !== -1) {
      text = text.replace(/Ask before sensitive operations\.?/g, "在执行敏感操作前进行询问。");
    }
    if (text.indexOf("Run all commands without restrictions") !== -1) {
      text = text.replace(/Run all commands without restrictions\.?/g, "不受限制地运行所有命令。");
    }
    if (text.indexOf("Other Customizations") !== -1 || text.indexOf("Other customizations") !== -1) {
      text = text.replace(/Other [Cc]ustomizations/g, "其他自定义项");
    }
    if (text.indexOf("Use Global Settings") !== -1 || text.indexOf("Use global settings") !== -1) {
      text = text.replace(/Use [Gg]lobal [Ss]ettings/g, "使用全局设置");
    }
    if (text.indexOf("Replace With New") !== -1 || text.indexOf("Replace with New") !== -1 || text.indexOf("Replace with new") !== -1) {
      text = text.replace(/Replace [Ww]ith [Nn]ew/g, "替换为新对话");
    }
    if (text.indexOf("Only the conversation will be rewound") !== -1) {
      text = text.replace(/Only the conversation will be rewound;\s*your files will be left as-is\.?/g, "仅会倒回对话记录；您的文件将保持原样。");
    }
    if (text.indexOf("Revert file changes") !== -1 || text.indexOf("revert file changes") !== -1) {
      text = text.replace(/Revert file changes/gi, "还原文件更改");
    }
    if (text.indexOf("Confirm Undo") !== -1 || text.indexOf("confirm undo") !== -1) {
      text = text.replace(/Confirm Undo/gi, "确认撤销");
    }
    if (text.indexOf("Implementation Plan") !== -1 || text.indexOf("Implementation plan") !== -1) {
      text = text.replace(/Implementation [Pp]lan/g, "实施计划");
    }
    if (text.indexOf("Walkthrough") !== -1 || text.indexOf("walkthrough") !== -1) {
      text = text.replace(/[Ww]alkthrough/g, "演练指南");
    }
    if (text.indexOf("Customize Sections") !== -1 || text.indexOf("Customize sections") !== -1) {
      text = text.replace(/Customize [Ss]ections/g, "自定义版块");
    }
    if (text.indexOf("Toggle Overview Panel") !== -1 || text.indexOf("Toggle overview panel") !== -1) {
      text = text.replace(/Toggle [Oo]verview [Pp]anel/g, "切换概览面板");
    }
    if (text.indexOf("Overview Panel") !== -1 || text.indexOf("Overview panel") !== -1) {
      text = text.replace(/[Oo]verview [Pp]anel/g, "概览面板");
    }
    if (text.indexOf("Toggle Artifacts Panel") !== -1 || text.indexOf("Toggle artifacts panel") !== -1) {
      text = text.replace(/Toggle [Aa]rtifacts [Pp]anel/g, "切换工件面板");
    }
    if (text.indexOf("Search Conversations") !== -1 || text.indexOf("Search conversations") !== -1) {
      text = text.replace(/Search [Cc]onversations(?:\.\.\.)?/g, "搜索对话");
    }
    if (text.indexOf("This page is going away soon") !== -1) {
      text = text.replace(/This page is going away soon\.?/gi, "此页面即将下线。");
    }
    if (text.indexOf("in the top left") !== -1) {
      text = text.replace(/(?:Search conversations|搜索对话)\s+with\s+(.*?)\s+in the top left\.?/gi, "在左上角使用 $1 搜索对话。");
      text = text.replace(/with\s+(.*?)\s+in the top left\.?/gi, "使用左上角的 $1。");
      text = text.replace(/in the top left\.?/gi, "在左上角。");
    }
    if (text.indexOf("View archived in the sidebar") !== -1) {
      text = text.replace(/View archived in the sidebar\s*\(([^\)]+)\)\.?/gi, "在侧边栏中查看已归档项 ($1)。");
      text = text.replace(/View archived in the sidebar\.?/gi, "在侧边栏中查看已归档项。");
    }
    if (text.indexOf("Create with Prompt") !== -1 || text.indexOf("Create with prompt") !== -1) {
      text = text.replace(/Create with [Pp]rompt/g, "使用提示词创建");
    }
    if (text.indexOf("Search automations") !== -1) {
      text = text.replace(/Search automations(?:\.\.\.)?/gi, "搜索自动化...");
    }
    if (text.indexOf("No automations configured") !== -1) {
      text = text.replace(/No automations configured\.?/gi, "尚未配置自动化。");
    }
    if (text.indexOf("Sort Projects") !== -1 || text.indexOf("Sort projects") !== -1) {
      text = text.replace(/Sort [Pp]rojects/g, "项目排序");
    }
    if (text.indexOf("Custom Order") !== -1 || text.indexOf("Custom order") !== -1) {
      text = text.replace(/Custom [Oo]rder/g, "自定义顺序");
    }
    if (text.indexOf("Auto Pin") !== -1 || text.indexOf("Auto pin") !== -1) {
      text = text.replace(/Auto [Pp]in/g, "自动置顶");
    }
    if (text.indexOf("Archived Only") !== -1 || text.indexOf("Archived only") !== -1) {
      text = text.replace(/Archived [Oo]nly/g, "仅已归档");
    }
    if (text.indexOf("Mark All as Read") !== -1 || text.indexOf("Mark all as read") !== -1) {
      text = text.replace(/Mark [Aa]ll as [Rr]ead/g, "全部标记为已读");
    }
    if (text.indexOf("Configure global allowed and denied resource permissions") !== -1) {
      text = text.replace(/Configure global allowed and denied resource permissions\.?/g, "配置全局允许和拒绝的资源权限。");
    }
    if (text.indexOf("Permission Preset") !== -1 || text.indexOf("Permission preset") !== -1) {
      text = text.replace(/Permission [Pp]reset/g, "权限预设");
    }
    if (text.indexOf("Automatically decide if commands run") !== -1) {
      text = text.replace(/Automatically decide if commands run\.?/g, "自动决定是否运行命令。");
    }
    if (text.indexOf("Auto (Preview)") !== -1 || text.indexOf("Auto (preview)") !== -1) {
      text = text.replace(/Auto \([Pp]review\)/g, "自动 (预览版)");
    }
    if (text.indexOf("Manage your notification preferences") !== -1) {
      text = text.replace(/Manage your notification preferences\.?/g, "管理您的通知偏好设置。");
    }
    if (text.indexOf("Enable Notifications for Agent") !== -1 || text.indexOf("Enable notifications for agent") !== -1) {
      text = text.replace(/Enable [Nn]otifications for [Aa]gent/g, "启用智能体通知");
    }
    if (text.indexOf("Show system notifications when your action is needed") !== -1) {
      text = text.replace(/Show system notifications when your action is needed or the agent finishes\.?/g, "当需要您执行操作或智能体完成时显示系统通知。");
    }
    if (text.indexOf("Enable Sounds for Agent") !== -1 || text.indexOf("Enable sounds for agent") !== -1) {
      text = text.replace(/Enable [Ss]ounds for [Aa]gent/g, "启用智能体声音");
    }
    if (text.indexOf("Play a sound when your action is needed") !== -1) {
      text = text.replace(/Play a sound when your action is needed or the agent finishes\.?/g, "当需要您执行操作或智能体完成时播放声音。");
    }
    if (text.indexOf("Set the volume of agent sounds") !== -1) {
      text = text.replace(/Set the volume of agent sounds\.?/g, "设置智能体提示音的音量。");
    }
    if (text.indexOf("Android Compose Preview") !== -1) {
      text = text.replace(/Android Compose Preview/g, "Android Compose 预览");
    }
    if (text.indexOf("Android Device Hub") !== -1) {
      text = text.replace(/Android Device Hub/g, "Android 设备中心");
    }
    if (text.indexOf("Biomolecular Structure Viewer") !== -1) {
      text = text.replace(/Biomolecular Structure Viewer/g, "生物分子结构查看器");
    }
    if (text.indexOf("Built-in Browser") !== -1 || text.indexOf("Built-in browser") !== -1) {
      text = text.replace(/Built-in [Bb]rowser/g, "内置浏览器");
    }
    if (text.indexOf("External Browser") !== -1 || text.indexOf("External browser") !== -1) {
      text = text.replace(/External [Bb]rowser/g, "外部浏览器");
    }
    if (text.indexOf("Open Links In") !== -1 || text.indexOf("Open links in") !== -1) {
      text = text.replace(/Open [Ll]inks [Ii]n/g, "打开链接方式");
    }
    if (text.indexOf("Configure link opening and built-in browser preferences") !== -1) {
      text = text.replace(/Configure link opening and built-in browser preferences\.?/g, "配置链接打开方式和内置浏览器偏好设置。");
    }
    if (text.indexOf("Choose where links open by default when clicked") !== -1) {
      text = text.replace(/Choose where links open by default when clicked\.?/g, "选择点击链接时默认打开的位置。");
    }
    if (text.indexOf("Browser Subagent") !== -1 || text.indexOf("Browser subagent") !== -1) {
      text = text.replace(/Browser [Ss]ubagent/g, "浏览器子智能体");
    }
    if (text.indexOf("Give Feedback") !== -1 || text.indexOf("Give feedback") !== -1) {
      text = text.replace(/Give [Ff]eedback/g, "提供反馈");
    }
    if (text.indexOf("Remote Control Issue") !== -1 || text.indexOf("Remote control issue") !== -1) {
      text = text.replace(/Remote [Cc]ontrol [Ii]ssue/g, "远程控制问题");
    }
    if (text.indexOf("to ask for content changes for legal reasons") !== -1) {
      text = text.replace(/Visit\s+Legal Help\s+to ask for content changes for legal reasons\.?/gi, "因法律原因申请更改内容，请访问 法律帮助。");
      text = text.replace(/to ask for content changes for legal reasons\.?/gi, "因法律原因申请更改内容。");
    }
    if (text.indexOf("Legal Help") !== -1) {
      text = text.replace(/Legal Help/g, "法律帮助");
    }
    if (text.indexOf("Toggle Maximize Auxiliary Pane") !== -1) {
      text = text.replace(/Toggle Maximize Auxiliary Pane/g, "切换最大化辅助面板");
    }
    if (text.indexOf("Toggle Terminal") !== -1) {
      text = text.replace(/Toggle Terminal/g, "切换终端");
    }
    if (text.indexOf("Previous Aux Pane Tab") !== -1) {
      text = text.replace(/Previous Aux Pane Tab/g, "上一个辅助面板标签");
    }
    if (text.indexOf("Next Aux Pane Tab") !== -1) {
      text = text.replace(/Next Aux Pane Tab/g, "下一个辅助面板标签");
    }
    // 2.42.0 Side Panel & Automations & Greeting
    if (text.indexOf("what can we get done today") !== -1) {
      text = text.replace(/(?:Hi|Hello)\s+([^,]+),\s+what can we get done today\??/gi, "您好 $1，今天我们可以做些什么？");
      text = text.replace(/what can we get done today\??/gi, "今天我们可以做些什么？");
    }
    if (text.indexOf("automations yet") !== -1) {
      text = text.replace(/(?:否|No)\s+automations yet/gi, "暂无自动化");
      text = text.replace(/automations yet/gi, "暂无自动化");
    }
    if (text.indexOf("Run a prompt on a schedule") !== -1) {
      text = text.replace(/Run a prompt on a schedule, like a morning summary of yesterday's changes\. Runs show up here\.?/gi, "按计划定时运行提示词，例如在早晨对昨日的变更生成摘要。运行记录会在此处显示。");
    }
    if (text.indexOf("Previous Side Panel Tab") !== -1) {
      text = text.replace(/Previous Side Panel Tab/g, "上一个侧边面板标签");
    }
    if (text.indexOf("Next Side Panel Tab") !== -1) {
      text = text.replace(/Next Side Panel Tab/g, "下一个侧边面板标签");
    }
    if (text.indexOf("Toggle Side Panel") !== -1) {
      text = text.replace(/Toggle Side Panel/g, "切换侧边面板");
    }
    if (text.indexOf("Toggle Maximize Side Panel") !== -1) {
      text = text.replace(/Toggle Maximize Side Panel/g, "切换最大化侧边面板");
    }
    if (text.indexOf("Download Location") !== -1) {
      text = text.replace(/Download Location/g, "下载位置");
    }
    if (text.indexOf("Folder where files downloaded in the built-in browser are saved") !== -1) {
      text = text.replace(/Folder where files downloaded in the built-in browser are saved\.?/gi, "内置浏览器下载的文件所保存的文件夹。");
    }
    if (text.indexOf("Browsing History") !== -1) {
      text = text.replace(/Browsing History/g, "浏览历史");
    }
    if (text.indexOf("Clear visited URLs and autocomplete suggestions from the built-in browser") !== -1) {
      text = text.replace(/Clear visited URLs and autocomplete suggestions from the built-in browser\.?/gi, "清除内置浏览器的访问 URL 及自动补全建议。");
    }
    if (text.indexOf("Voice mode") !== -1 || text.indexOf("Voice Mode") !== -1) {
      text = text.replace(/Voice [Mm]ode/g, "语音模式");
    }
    if (text.indexOf("Input device for voice mode and dictation") !== -1) {
      text = text.replace(/Input device for voice mode and dictation\.?/gi, "用于语音模式和听写的输入设备。");
    }
    if (text.indexOf("Conversation Steps") !== -1) {
      text = text.replace(/Conversation Steps/g, "对话步骤");
    }
    if (text.indexOf("Choose how much detail is shown during a conversation") !== -1) {
      text = text.replace(/Choose how much detail is shown during a conversation\.?/gi, "选择对话期间显示的详细程度。");
    }
    if (text.indexOf("Optimize the interface and terminal output for screen readers") !== -1) {
      text = text.replace(/Optimize the interface and terminal output for screen readers\.?/gi, "为屏幕阅读器优化界面和终端输出。");
    }
    if (text.indexOf("Screen Reader Mode") !== -1) {
      text = text.replace(/Screen Reader Mode/g, "屏幕阅读器模式");
    }
    if (text.indexOf("Search shortcuts") !== -1) {
      text = text.replace(/Search shortcuts(?:\.\.\.)?/gi, "搜索快捷键...");
    }
    // 2.42.0 Browser Subagent, Layout & Voice
    if (text.indexOf("Configure built-in browser") !== -1) {
      text = text.replace(/Configure built-in browser, link opening, and browser subagent preferences\.?/gi, "配置内置浏览器、链接打开方式及浏览器子智能体偏好设置。");
    }
    if (text.indexOf("Configure allowed and denied URLs for the browser subagent") !== -1) {
      text = text.replace(/Configure allowed and denied URLs for the browser subagent \(invoked with \/browser\)\. Requires Google Chrome\.?/gi, "配置浏览器子智能体（通过 /browser 调用）允许和拒绝访问的 URL。需要 Google Chrome。");
      text = text.replace(/Configure allowed and denied URLs for the browser subagent/gi, "配置浏览器子智能体允许和拒绝访问的 URL");
    }
    if (text.indexOf("Where should we pick up") !== -1) {
      text = text.replace(/Welcome back,\s*([^,\s]+@[^,\s]+)\.\s*Where should we pick up\??/gi, "欢迎回来，$1。我们该从哪里继续？");
      text = text.replace(/Welcome back,\s*(.+?)\.\s*Where should we pick up\??/gi, "欢迎回来，$1。我们该从哪里继续？");
      text = text.replace(/Where should we pick up\??/gi, "我们该从哪里继续？");
    }
    if (text.indexOf("what should we build today") !== -1) {
      text = text.replace(/(?:Hey|Hi|Hello)\s+([^,\s]+@[^,\s]+),\s*what should we build today\??/gi, "您好 $1，今天我们要做些什么？");
      text = text.replace(/(?:Hey|Hi|Hello)\s+(.+?),\s*what should we build today\??/gi, "您好 $1，今天我们要做些什么？");
      text = text.replace(/what should we build today\??/gi, "今天我们要做些什么？");
    }
    if (text.indexOf("Submit Prompt (Alternate to Enter)") !== -1) {
      text = text.replace(/Submit Prompt\s*\(Alternate to Enter\)/gi, "提交提示词（回车备选键）");
    }
    if (text.indexOf("Enter always submits. This adds a second shortcut") !== -1) {
      text = text.replace(/Enter always submits\.\s*This adds a second shortcut\.?/gi, "回车键始终用于提交。此项可添加第二个快捷键。");
    }
    if (text.indexOf("Jump to Previous Prompt") !== -1) {
      text = text.replace(/Jump to Previous Prompt/g, "跳转到上一个提示词");
    }
    if (text.indexOf("Jump to Next Prompt") !== -1) {
      text = text.replace(/Jump to Next Prompt/g, "跳转到下一个提示词");
    }
    if (text.indexOf("Pin / Unpin Conversation") !== -1) {
      text = text.replace(/Pin\s*\/\s*Unpin Conversation/g, "置顶 / 取消置顶对话");
    }
    if (text.indexOf("System default") !== -1) {
      text = text.replace(/System default/g, "跟随系统");
    }
    // 2.42.0 Input Box & Permissions & Shortcuts & Search Menu
    if (text.indexOf("Choose which key sends a message in the chat composer") !== -1) {
      text = text.replace(/Choose which key sends a message in the chat composer\.?/gi, "选择在对话编辑框中发送消息的按键。");
    }
    if (text.indexOf("Queued messages") !== -1) {
      text = text.replace(/Queued messages/gi, "排队消息");
    }
    if (text.indexOf("Input Box") !== -1) {
      text = text.replace(/Input Box/g, "输入框");
    }
    if (text.indexOf("Tool permissions") !== -1) {
      text = text.replace(/Tool permissions(?:\s+(\d+))?/gi, function(match, num) {
        return num ? "工具权限 " + num : "工具权限";
      });
    }
    if (text.indexOf("Network access rules") !== -1) {
      text = text.replace(/Network access rules(?:\s+(\d+))?/gi, function(match, num) {
        return num ? "网络访问规则 " + num : "网络访问规则";
      });
    }
    // 2.42.0 Model Thinking Effort & Badges
    if (text.indexOf("Controls how much time and quota the model spends reasoning before responding") !== -1) {
      text = text.replace(/Controls how much time and quota the model spends reasoning before responding\. Higher effort improves accuracy on hard problems, at the cost of slower responses and higher quota use\.?/gi, "控制模型在响应前花费在推理上的时间和配额。较高的强度可以提高解决复杂难题的准确率，但代价是响应更慢且消耗更多配额。");
    }
    if (text.indexOf("Thinking effort") !== -1) {
      text = text.replace(/Thinking effort/gi, "思考强度");
    }
    if (text.indexOf("Extra High") !== -1) {
      text = text.replace(/Extra High/gi, "极高");
    }
    if (text.indexOf("Paid Pro") !== -1) {
      text = text.replace(/Paid Pro/gi, "付费 Pro");
    }
    if (text.indexOf("Open Command Palette") !== -1) {
      text = text.replace(/Open Command Palette/g, "打开命令面板");
    }
    if (text.indexOf("Close Tab") !== -1) {
      text = text.replace(/Close Tab/g, "关闭标签页");
    }
    if (text.indexOf("Open Keyboard Shortcuts") !== -1) {
      text = text.replace(/Open Keyboard Shortcuts/g, "打开键盘快捷键");
    }
    if (text.indexOf("Cancel Generation") !== -1) {
      text = text.replace(/Cancel Generation/g, "取消生成");
    }
    if (text.indexOf("Toggle Project Selector") !== -1) {
      text = text.replace(/Toggle Project Selector/g, "切换项目选择器");
    }
    if (text.indexOf("Find in Conversation") !== -1) {
      text = text.replace(/Find in Conversation/g, "在对话中查找");
    }
    if (text.indexOf("Comment on Selection") !== -1) {
      text = text.replace(/Comment on Selection/g, "评论所选内容");
    }
    if (text.indexOf("Side Question Selection") !== -1) {
      text = text.replace(/Side Question Selection/g, "辅助提问所选内容");
    }
    if (text.indexOf("Split Conversation Horizontally") !== -1) {
      text = text.replace(/Split Conversation Horizontally/g, "水平拆分对话");
    }
    if (text.indexOf("Split Conversation Vertically") !== -1) {
      text = text.replace(/Split Conversation Vertically/g, "垂直拆分对话");
    }
    if (text.indexOf("Search or enter a URL") !== -1) {
      text = text.replace(/Search or enter a URL/gi, "搜索或输入 URL");
    }
    if (text.indexOf("Open File") !== -1) {
      text = text.replace(/Open File/g, "打开文件");
    }
    if (text.indexOf("Side Question") !== -1) {
      text = text.replace(/Side Question/g, "辅助提问");
    }
    if (text.indexOf("See all") !== -1) {
      text = text.replace(/See all/gi, "查看全部");
    }
    if (text.indexOf("Export Artifact") !== -1) {
      text = text.replace(/Export Artifact/g, "导出工件");
    }
    if (text.indexOf("Export as PDF") !== -1) {
      text = text.replace(/Export as PDF/gi, "导出为 PDF");
    }
    if (text.indexOf("Welcome back") !== -1) {
      text = text.replace(/Welcome back,\s*([^,\s]+@[^,\s]+)\.?/gi, "欢迎回来，$1。");
      text = text.replace(/Welcome back,\s*(.+?)\.?/gi, "欢迎回来，$1。");
      text = text.replace(/Welcome back/gi, "欢迎回来");
    }
    if (text.indexOf("Interface Layout") !== -1) {
      text = text.replace(/Interface Layout/g, "界面布局");
    }
    if (text.indexOf("Knowledge Work") !== -1) {
      text = text.replace(/Knowledge Work/g, "知识工作");
    }
    if (text.indexOf("Simplified interface for research, writing, and everyday tasks") !== -1) {
      text = text.replace(/Simplified interface for research, writing, and everyday tasks\.?/gi, "适用于研究、写作和日常任务的精简界面。");
    }
    if (text.indexOf("Software Engineering") !== -1) {
      text = text.replace(/Software Engineering/g, "软件工程");
    }
    if (text.indexOf("Full interface for coding, developer tools, and managing agents") !== -1) {
      text = text.replace(/Full interface for coding, developer tools, and managing agents\.?/gi, "包含编码、开发者工具和智能体管理的完整界面。");
    }
    if (text.indexOf("Permission Details") !== -1) {
      text = text.replace(/Permission Details/g, "权限详情");
    }
    if (text.indexOf("Modify permissions for file and terminal tools") !== -1) {
      text = text.replace(/Modify permissions for file and terminal tools\.?/gi, "修改文件和终端工具的权限。");
    }
    if (text.indexOf("The voice used in") !== -1) {
      text = text.replace(/The voice used in (?:voice mode|语音模式)\.\s*Powered by Gemini Live\.?/gi, "在语音模式下使用的声音。由 Gemini Live 提供支持。");
    }
    if (text.indexOf("How loud Antigravity's voice is") !== -1) {
      text = text.replace(/How loud Antigravity's voice is\.?/gi, "Antigravity 的语音音量大小。");
    }
    if (text.indexOf("Mute Voice Mic") !== -1) {
      text = text.replace(/Mute Voice Mic/g, "静音语音麦克风");
    }
    if (text.indexOf("Mute Voice Speaker") !== -1) {
      text = text.replace(/Mute Voice Speaker/g, "静音语音扬声器");
    }
    if (text.indexOf("Chat Layout") !== -1) {
      text = text.replace(/Chat Layout/g, "对话布局");
    }
    if (text.indexOf("Archive This Conversation") !== -1) {
      text = text.replace(/Archive This Conversation/g, "归档此对话");
    }
    if (text.indexOf("Move Conversation Up") !== -1) {
      text = text.replace(/Move Conversation Up/g, "向上移动对话");
    }
    if (text.indexOf("Move Conversation Down") !== -1) {
      text = text.replace(/Move Conversation Down/g, "向下移动对话");
    }
    if (text.indexOf("Reopen Closed Tab") !== -1) {
      text = text.replace(/Reopen Closed Tab/g, "重新打开关闭的标签页");
    }
    if (text.indexOf("New Tab") !== -1) {
      text = text.replace(/New Tab/g, "新建标签页");
    }
    if (text.indexOf("Modified Files") !== -1 || text.indexOf("Modified files") !== -1) {
      text = text.replace(/Modified [Ff]iles/g, "已修改文件");
    }
    if (text.indexOf("Skills Used") !== -1 || text.indexOf("Skills used") !== -1) {
      text = text.replace(/Skills [Uu]sed/g, "已使用技能");
    }
    if (text.indexOf("Rules Used") !== -1 || text.indexOf("Rules used") !== -1) {
      text = text.replace(/Rules [Uu]sed/g, "已使用规则");
    }
    if (text.indexOf("Tools Used") !== -1 || text.indexOf("Tools used") !== -1) {
      text = text.replace(/Tools [Uu]sed/g, "已使用工具");
    }
    if (text.indexOf("Configure the browser subagent") !== -1) {
      text = text.replace(/Configure the browser subagent\.?/g, "配置浏览器子智能体。");
    }
    if (text.indexOf("It requires") !== -1 && text.indexOf("Configure") === -1) {
      text = text.replace(/It requires\s?/g, "需要安装 ");
    }
    if (text.indexOf("to be installed.") !== -1) {
      text = text.replace(/\s?to be installed\./g, "");
    }
    if (text.indexOf("The browser subagent can be invoked by typing") !== -1) {
      text = text.replace(/The browser subagent can be invoked by typing \/browser in the conversation input box\./g, "您可以在对话输入框中输入 /browser 来调用浏览器子智能体。");
    }
    if (text.indexOf("You currently don't have any MCP Servers installed.") !== -1) {
      text = text.replace(/You currently don't have any MCP Servers installed\./g, "您目前尚未安装任何 MCP 服务器。");
    }
    if (text.indexOf("Add an MCP server above") !== -1) {
      text = text.replace(/Add an MCP server above or add a custom one via the MCP Config\./g, "请在上方添加 MCP 服务器，或通过 MCP 配置添加自定义服务器。");
    }
    if (text.indexOf("of the customization budget is available") !== -1) {
      text = text.replace(/(\d+(?:\.\d+)?)% of the customization budget is available\.?/g, "自定义项预算可用额度为 $1%。");
      text = text.replace(/%\s*of the customization budget is available\.?/g, "% 的自定义项预算可用额度。");
      text = text.replace(/(^\s*)of the customization budget is available\.?/g, "$1的自定义项预算可用额度。");
    }
    if (text.indexOf("Worked for") !== -1) {
      text = text.replace(/Worked for ([\d\.a-z ]+)/gi, function(match, timeStr) {
        let translatedTime = timeStr.replace(/ms/g, "毫秒").replace(/s/g, "秒").replace(/m/g, "分").replace(/h/g, "小时");
        return "运行耗时 " + translatedTime;
      });
    }
    if (text.indexOf("Working") !== -1) {
      text = text.replace(/Working(\.*)/g, "运行中$1");
    }
    if (text.indexOf("Thought for") !== -1) {
      text = text.replace(/Thought for ([\d\.a-z ]+)/gi, function(match, timeStr) {
        let translatedTime = timeStr.replace(/ms/g, "毫秒").replace(/s/g, "秒").replace(/m/g, "分").replace(/h/g, "小时");
        return "思考耗时 " + translatedTime;
      });
    }
    
    if (text.indexOf("demoted to path pointers") !== -1 || (text.indexOf("token usage from customizations") !== -1 && text.indexOf("rules, skills, and MCP") !== -1)) {
      text = text.replace(/The breakdown below shows token usage from customizations like rules, skills, and MCP\. If a budget is exceeded, large rules are demoted to path pointers and large customizations are excluded automatically\.?/g, "下方的明细展示了来自规则、技能和 MCP 等自定义项的 Token 使用情况。如果超出预算，大型规则将被降级为路径指针，大型自定义项将被自动排除。");
    }
    if (text.indexOf("Keep the app accessible from the menu bar") !== -1) {
      text = text.replace(/Keep the app accessible from the menu bar and running in the background when all windows are closed\.?/g, "保持应用可从菜单栏访问，并在所有窗口关闭后仍在后台运行。");
    }
    
    // Bulletproof skill description match
    if (text.indexOf("guide and reference for the Antigravity Customization System") !== -1 || (text.indexOf("Provides a comprehensive guide") !== -1 && text.indexOf("quick reference") !== -1)) {
      return "提供 Google Antigravity (AGY) 的综合指南、快速参考和站点地图，包括 Antigravity CLI、Antigravity 2.0、IDE、Python SDK、斜杠命令、快捷键和自定义项。";
    }

    // Slash Commands
    if (text.indexOf("Run until the specified goal is completely finished") !== -1) {
      return "持续运行直到指定目标完全达成。";
    }
    if (text.indexOf("Compact the conversation now") !== -1 || text.indexOf("summarize history to free up the context window") !== -1) {
      return "立即压缩对话（汇总历史以释放上下文窗口）。";
    }
    if (text.indexOf("Run an instruction on a recurring schedule") !== -1 || text.indexOf("recurring schedule or as a one-time timer") !== -1) {
      return "按周期性计划或单次定时器运行指令。";
    }
    if (text.indexOf("Invoke a browser agent for web tasks") !== -1) {
      return "调用浏览器智能体执行网页相关任务。";
    }
    if (text.indexOf("Plan carefully before executing a task") !== -1) {
      return "在执行任务前进行周密的计划。";
    }
    if (text.indexOf("Interview me to align on a plan") !== -1) {
      return "通过提问访谈与我对齐方案设计。";
    }
    if (text.indexOf("Invoke a team of agents to autonomously tackle large projects") !== -1) {
      return "调用智能体团队自主协作处理大型项目。";
    }
    if (text.indexOf("Reflect on recent successes or corrections") !== -1 || text.indexOf("capture reusable skills or rules") !== -1) {
      return "反思近期成功或纠错经验，提炼可复用的技能或规则。";
    }
    if (text.indexOf("Invoke the Boost multi-agent orchestrator") !== -1) {
      return "针对复杂任务调用 Boost 多智能体编排器。";
    }

    // Skills
    if (text.indexOf("Constructs deep-links and URLs for the AlphaGenome Atlas") !== -1) {
      return "为 AlphaGenome Atlas 网站构建深层链接与 URL，支持单变体探索及基因座视图。";
    }
    if (text.indexOf("Analyzes genetic variant effects on gene expression") !== -1) {
      return "利用 AlphaGenome API 分析遗传变体对基因表达、染色质可及性及转录因子的影响。";
    }
    if (text.indexOf("Score, annotate, and analyze the functional impact of genetic variants") !== -1) {
      return "使用 AlphaGenome 变体影响评分评估并注释遗传变体的功能影响。";
    }
    if (text.indexOf("installing and using the 'android' CLI") !== -1 || text.indexOf("installing and using the android CLI") !== -1) {
      return "提供安装与使用 android CLI 的指南，用于创建、调试及管理 Android 项目和虚拟设备。";
    }
    if (text.indexOf("Instructions for working with the Android Device Hub sidecar") !== -1 || text.indexOf("Instructions for working with the Android 设备中心 sidecar") !== -1) {
      return "配合 Android 设备中心侧边栏使用，支持列出、启动、控制和镜像 AVD 虚拟及实体设备。";
    }
    if (text.indexOf("Query the ChEMBL database for bioactive molecules") !== -1) {
      return "查询 ChEMBL 数据库中的生物活性分子、药物靶标、生物活性数据及批准药物。";
    }
    if (text.indexOf("Co-folds protein-ligand, protein-DNA/RNA") !== -1 || (text.indexOf("covalent inhibitor complexes") !== -1 && text.indexOf("prepares") !== -1)) {
      return "蛋白质-配体及核酸复合物共折叠，准备 AF3/Boltz 输入并计算 3D 相互作用指纹。";
    }
    if (text.indexOf("Computes RDKit physicochemical descriptors") !== -1) {
      return "计算 RDKit 物理化学描述符、结构警示、电离状态并进行同系物系列管理与分析。";
    }
    if (text.indexOf("Query the ENCODE Registry of cis-Regulatory Elements") !== -1) {
      return "通过 SCREEN GraphQL API 查询 ENCODE 顺式调控元件注册库 (cCREs)。";
    }
    if (text.indexOf("Query the Ensembl database") !== -1 && text.indexOf("transcript") !== -1) {
      return "查询 Ensembl 数据库解析基因/转录本/蛋白 ID、获取序列及变体效应预测 (VEP)。";
    }
    if (text.indexOf("Performs 3D structural searches of proteins") !== -1) {
      return "使用 Foldseek API 在各大数据库中对蛋白质结构文件进行 3D 结构相似性搜索。";
    }
    if (text.indexOf("render rich interactive HTML widgets") !== -1 || text.indexOf("How to render rich interactive HTML") !== -1) {
      return "在对话中内联或作为独立工件渲染丰富的交互式 HTML 小部件与数据可视化界面。";
    }
    if (text.indexOf("Query the Genome Aggregation Database") !== -1 || (text.indexOf("gnomAD") !== -1 && text.indexOf("determining the rarity") !== -1)) {
      return "查询 gnomAD 数据库获取等位基因频率、罕见性以及基因受约束程度指标。";
    }
    if (text.indexOf("quantitative RNA expression data and variant eQTL") !== -1 || (text.indexOf("GTEx") !== -1 && text.indexOf("RNA expression") !== -1)) {
      return "从 GTEx 项目中获取跨 54 个非患病组织位点的定量 RNA 表达及变体 eQTL 数据。";
    }
    if (text.indexOf("retrieve semi-quantitative protein expression") !== -1 || text.indexOf("Human Protein Atlas") !== -1) {
      return "从人类蛋白质图谱 (HPA) 获取蛋白质表达与亚细胞空间定位数据。";
    }
    if (text.indexOf("Identify domains, families, and sites in proteins") !== -1) {
      return "识别蛋白质中的结构域、家族与活性位点，并进行功能注释与结构域架构搜索。";
    }
    if (text.indexOf("Search for scientific papers, preprints, and publications on arXiv") !== -1) {
      return "在 arXiv 上检索科学论文与预印本，提取元数据、摘要并下载全文 PDF/HTML。";
    }
    if (text.indexOf("Build, package, and debug MCP Apps for Antigravity") !== -1) {
      return "构建、打包与调试 Antigravity MCP 应用，将其工具结果呈现为对话中的交互式 UI。";
    }
    if (text.indexOf("Migrates the user's MCP servers, skills, slash commands") !== -1) {
      return "从其他编程智能体（Claude Code、Cursor 等）迁移 MCP 服务、技能及指令配置。";
    }
    if (text.indexOf("Automatically migrate legacy workflows to modern skills") !== -1) {
      return "将全局和工作区旧版工作流自动迁移为现代技能 (SKILL.md) 并安全归档。";
    }
    if (text.indexOf("Retrieve protein and nucleotide sequences from NCBI databases") !== -1) {
      return "使用 E-utilities 从 NCBI 数据库检索蛋白质和核苷酸序列。";
    }
    if (text.indexOf("multiple sequence alignment of proteins with EBI Clustal Omega") !== -1) {
      return "使用 EBI Clustal Omega 执行蛋白质多序列比对，评估保守性与相似度。";
    }
    if (text.indexOf("Searches for homologous protein sequences using MMseqs2") !== -1) {
      return "使用 MMseqs2 或 BLAST 搜索同源蛋白质序列并比对匹配。";
    }
    if (text.indexOf("Query the QuickGO and Evidence & Conclusion Ontology") !== -1) {
      return "查询 QuickGO REST API，将基因映射到生物学过程、分子功能及细胞组分 GO 术语。";
    }
    if (text.indexOf("Generates 2D chemical structure depictions") !== -1) {
      return "生成符合 ACS 规范的 2D 化学结构图 (PNG/SVG)、交互式化合物网格及可视化文档。";
    }
    if (text.indexOf("Query the Reactome database") !== -1) {
      return "查询 Reactome 数据库进行通路富集分析、参与者映射及通路层次检索。";
    }
    if (text.indexOf("Queries the UniBind database for experimentally validated") !== -1) {
      return "查询 UniBind 数据库中经实验验证的转录因子 (TF) 结合位点数据集。";
    }
    if (text.indexOf("Access protein metadata, function, taxonomy, and sequences across UniProtKB") !== -1) {
      return "访问 UniProtKB/UniRef 获取蛋白质元数据、功能注释、分类学信息与序列。";
    }
    if (text.indexOf("Checks whether the uv Python package manager is installed") !== -1) {
      return "检测并自动安装 uv Python 包管理器，确保其位于系统 PATH 中。";
    }
    if (text.indexOf("Distills a completed user workflow or interaction into a reusable agent skill") !== -1) {
      return "将已完成的用户工作流或交互提炼打包为可复用的智能体技能。";
    }

    // Plugin UI Labels & Headers
    if (trimmed === "Added") {
      return text.replace(trimmed, "已添加");
    }
    if (trimmed === "Context usage" || trimmed === "Context Usage") {
      return text.replace(trimmed, "上下文用量");
    }
    if (trimmed === "MCP servers") {
      return text.replace(trimmed, "MCP 服务器");
    }
    if (trimmed === "UI plugins" || trimmed === "UI Plugins") {
      return text.replace(trimmed, "UI 插件");
    }
    if (trimmed === "Mcp Tools") {
      return text.replace(trimmed, "MCP 工具");
    }
    if (trimmed === "Science Overview") {
      return text.replace(trimmed, "科学研究概览 (Science Overview)");
    }
    if (trimmed === "Mass Spectrometry") {
      return text.replace(trimmed, "质谱分析 (Mass Spectrometry)");
    }
    if (text.indexOf("Antigravity for science highlights") !== -1) {
      return "Antigravity 科学研究亮点及主要科学插件概览。";
    }
    if (text.indexOf("AlphaGenome and major genetics databases to analyze DNA variants") !== -1) {
      return "利用 AlphaGenome 与主流遗传学数据库分析 DNA 变体、基因调控以及基因与疾病之间的关联。";
    }
    if (text.indexOf("AlphaFold, 3D visualization tools, and protein databases to explore protein structures") !== -1) {
      return "AlphaFold、3D 可视化工具与蛋白质数据库，用于探索蛋白质结构、序列、通路及药物相互作用。";
    }
    if (text.indexOf("Search scientific papers, clinical trials, FDA records, and historical texts") !== -1) {
      return "检索科学论文、临床试验、FDA 安全监管记录及古代文献。";
    }
    if (text.indexOf("RDKit cheminformatics, reaction and property tools, plus ChEMBL and PubChem") !== -1) {
      return "RDKit 化学信息学、反应与性质计算工具，以及 ChEMBL 与 PubChem 数据库，用于分子、理化性质及生物活性分析。";
    }
    if (text.indexOf("Collection of tools for tandem mass spectrometry (MS/MS) analysis") !== -1) {
      return "用于串联质谱 (MS/MS) 分析的工具集，涵盖谱图预处理、GNPS 与 MoNA 谱库检索、SIRIUS 分子式预测以及 MetFrag/MAGMa 碎片注释。";
    }

    // Remaining Science & Chemistry & Literature Skills
    if (text.indexOf("Use when needing clinical significance, pathogenicity classifications") !== -1) {
      return "查询 ClinVar 数据库获取人类基因组变体的临床意义与致病性分类证据。";
    }
    if (text.indexOf("Instructions for handling API keys and credentials safely") !== -1) {
      return "安全处理与验证 API 密钥及凭据的指南，并在缺失时安全引导用户配置。";
    }
    if (text.indexOf("look up, map, and search for short genetic variants (SNPs, indels)") !== -1 || text.indexOf("NCBI's dbSNP") !== -1) {
      return "查询 NCBI dbSNP 数据库映射并检索短遗传变体（SNPs、InDels）。";
    }
    if (text.indexOf("Query and search the EMBL-EBI Ontology Lookup Service (OLS)") !== -1) {
      return "查询 EMBL-EBI 本体查找服务 (OLS)，检索生物医学本体层级与术语。";
    }
    if (text.indexOf("Query the JASPAR database for Transcription Factor (TF) binding profiles") !== -1) {
      return "查询 JASPAR 数据库获取转录因子结合谱（PFM/PWM 矩阵）。";
    }
    if (text.indexOf("Query Open Targets Platform for target-disease associations") !== -1) {
      return "查询 Open Targets 平台探索靶点-疾病关联、成药性及基因组学证据。";
    }
    if (text.indexOf("Fetch Evolutionary Conservation scores (phyloP, phastCons)") !== -1) {
      return "从 UCSC 基因组浏览器获取进化保守性评分与转录因子结合位点。";
    }
    if (text.indexOf("Retrieve and analyze AlphaFold predicted structures for a protein") !== -1) {
      return "检索并分析 AlphaFold 蛋白质预测结构、pLDDT 置信度及结构域边界。";
    }
    if (text.indexOf("Interactive 3D biomolecular structure viewer via Mol*") !== -1) {
      return "基于 Mol* 的交互式 3D 生物分子结构查看器，支持渲染 3D 分子结构、高亮与残基标注。";
    }
    if (text.indexOf("search for or download experimentally-determined 3D structures for biomolecules") !== -1) {
      return "检索并下载 RCSB PDB 实验测定的生物大分子 3D 结构及配体数据。";
    }
    if (text.indexOf("Visualize, analyze, and render protein and molecular structures using PyMOL") !== -1) {
      return "使用 PyMOL 可视化、分析与渲染蛋白质及分子 3D 结构、执行结构比对和测量距离。";
    }
    if (text.indexOf("Query the STRING database for protein-protein interactions") !== -1) {
      return "查询 STRING 数据库获取蛋白质相互作用 (PPI) 网络与功能富集分析。";
    }
    if (text.indexOf("Query ClinicalTrials.gov via APIv2") !== -1) {
      return "查询 ClinicalTrials.gov 获取临床试验进展、入排标准与试验状态。";
    }
    if (text.indexOf("Browse, filter, and download life sciences, biology, and medical preprints") !== -1) {
      return "浏览、筛选并下载 bioRxiv 和 medRxiv 生命科学与医学预印本。";
    }
    if (text.indexOf("Search Europe PMC for scientific literature and download open-access") !== -1) {
      return "在 Europe PMC 检索科学文献并下载开放获取的全文与 PDF。";
    }
    if (text.indexOf("Query the OpenAlex scholarly database for research papers") !== -1) {
      return "查询 OpenAlex 学术数据库获取论文、作者、机构、引用及主题层级。";
    }
    if (text.indexOf("Query, search, and download data from the openFDA API") !== -1) {
      return "查询 openFDA API 获取药品、器械不良事件、召回、审批及说明书数据。";
    }
    if (text.indexOf("Ancient text restoration, attribution, dating, contextualization") !== -1) {
      return "通过 Aeneas（拉丁语）/ Ithaca（古希腊语）进行古代文献修复、归属、断代与语境分析。";
    }
    if (text.indexOf("Search PubMed for scientific literature, including published clinical trials") !== -1) {
      return "在 PubMed 检索生物医药文献、提取摘要并关联 NCBI 基因组数据库。";
    }
    if (text.indexOf("Extracts and curates validated chemical structures from patents") !== -1) {
      return "从专利、文献、合成步骤及马库什结构表中提取并校对化学结构，解析 IUPAC 名称。";
    }
    if (text.indexOf("Trains, benchmarks, and evaluates predictive SAR and QSAR/ADMET") !== -1) {
      return "针对化学系列训练、评估预测性 SAR 及 QSAR/ADMET 模型，支持交叉验证与评分。";
    }
    if (text.indexOf("Simulates 3D molecular physics, conformer ensembles, and CADD") !== -1) {
      return "模拟 3D 分子物理、构象系综与 CADD 工作流：质子化、分子对接、二面角扫描与动力学模拟。";
    }
    if (text.indexOf("Proposes and models organic reactions, retrosynthesis") !== -1) {
      return "提出并建模有机反应、逆合成、多步合成路线、立体化学验证及 2D 弯曲箭头机理渲染。";
    }
    if (text.indexOf("Query PubChem, search by name/CID/SMILES") !== -1) {
      return "查询 PubChem 数据库，按名称/CID/SMILES 搜索化合物、检索理化性质与生物活性。";
    }

    // Mass Spectrometry Skills
    if (text.indexOf("Convert between observed precursor m/z and neutral monoisotopic mass") !== -1) {
      return "在 45 种常见加合离子之间转换观测前体 m/z 与中性单同位素质量。";
    }
    if (text.indexOf("Queries public GNPS reference libraries for experimental MS2") !== -1) {
      return "使用修饰余弦相似度查询公开 GNPS 参考谱库以匹配实验 MS2 谱图。";
    }
    if (text.indexOf("Annotates the MS2 fragment peaks of a candidate structure SMILES with substructures") !== -1) {
      return "使用 MAGMa 生成的子结构对候选 SMILES 结构的 MS2 碎片峰进行注释。";
    }
    if (text.indexOf("Ranks candidate structures for an unknown MS2 spectrum from PubChem") !== -1) {
      return "从 PubChem 或自定义 SMILES 列表中为未知 MS2 谱图对候选结构进行排序。";
    }
    if (text.indexOf("Queries the MassBank of North America (MoNA)") !== -1) {
      return "查询北美质谱数据库 (MoNA) MS2 参考谱库进行实验匹配。";
    }
    if (text.indexOf("Matches Neutral Loss/Fragmentation patterns from a curated list") !== -1) {
      return "基于精选的 66 种常见中性丢失与特征碎片离子列表匹配中性丢失模式。";
    }
    if (text.indexOf("Validates a SMILES string with RDKit and reports canonical") !== -1) {
      return "使用 RDKit 验证 SMILES 字符串并报告规范同分异构体 SMILES、分子式与拓扑信息。";
    }
    if (text.indexOf("Predicts candidate molecular formulas for one single charged MS2 spectrum using SIRIUS") !== -1) {
      return "使用 SIRIUS 预测单个带电 MS2 谱图的候选分子式与碎片树。";
    }
    if (text.indexOf("Computes the fraction of matched MS2 peaks, peak count, and summed intensity") !== -1) {
      return "计算已解释碎片峰占 MS2 谱图总峰数及总强度的覆盖率。";
    }
    if (text.indexOf("Cleans and standardizes an MS2 fragment peak list") !== -1) {
      return "对 MS2 碎片峰列表进行清洗与标准化（归一化、降噪、前体去除与去重）。";
    }

    if ((m = trimmed.match(/^You have hit your weekly limit, it refreshes in (.*?)\. If on a supported paid plan, you can use AI credits in the interim or upgrade to a higher tier\.?$/))) {
      let timeStr = m[1].replace(/days?/g, "天").replace(/hours?/g, "小时").replace(/minutes?/g, "分钟").replace(/,/g, "");
      return text.replace(trimmed, "您已达到每周限额，将在 " + timeStr + " 后刷新。如果您使用的是受支持的付费套餐，可在此期间使用 AI 积分或升级到更高等级。");
    }
    if ((m = trimmed.match(/^You have hit your weekly limit, the 5-hour limit does not currently apply\. Your weekly limit will fully refresh in (.*?)\.?$/))) {
      let timeStr = m[1].replace(/days?/g, "天").replace(/hours?/g, "小时").replace(/minutes?/g, "分钟").replace(/,/g, "");
      return text.replace(trimmed, "您已达到每周限额，五小时限额目前不适用。您的每周限额将在 " + timeStr + " 后完全重置。");
    }
    if ((m = trimmed.match(/^Version ([\d\.]+(-\w+)?)$/))) {
      return text.replace(trimmed, "版本 v" + m[1]);
    }
    if ((m = trimmed.match(/^Change(?:\.\.\.|…)$/i))) {
      return text.replace(trimmed, "更改...");
    }
    if ((m = trimmed.match(/^Seasonal touches$/i))) {
      return text.replace(trimmed, "节日装饰");
    }
    if ((m = trimmed.match(/^Small holiday details through (.+)$/i))) {
      return text.replace(trimmed, "至 " + m[1] + " 的小型节日细节装饰");
    }
    if ((m = trimmed.match(/^Context and quota indicator$/i))) {
      return text.replace(trimmed, "上下文与配额指示器");
    }
    if ((m = trimmed.match(/^Side Panel$/i))) {
      return text.replace(trimmed, "侧边面板");
    }
    if ((m = trimmed.match(/^Floating chat input$/i))) {
      return text.replace(trimmed, "悬浮对话输入框");
    }
    if ((m = trimmed.match(/^Search Settings$/i))) {
      return text.replace(trimmed, "搜索设置");
    }
    if ((m = trimmed.match(/^Browsing data$/i))) {
      return text.replace(trimmed, "浏览数据");
    }
    if ((m = trimmed.match(/^Manage$/i))) {
      return text.replace(trimmed, "管理");
    }
    if ((m = trimmed.match(/^Fork$/i))) {
      return text.replace(trimmed, "派生分支");
    }
    if ((m = trimmed.match(/^Fork conversation in this folder$/i))) {
      return text.replace(trimmed, "在此文件夹中派生对话分支");
    }
    if ((m = trimmed.match(/^Preferences$/i))) {
      return text.replace(trimmed, "偏好设置");
    }
    if ((m = trimmed.match(/^Environments$/i))) {
      return text.replace(trimmed, "环境");
    }
    if ((m = trimmed.match(/^Configure your interface layout, chat input, application behavior, and workspace defaults\.?$/i))) {
      return text.replace(trimmed, "配置界面布局、对话输入、应用行为和工作区默认设置。");
    }
    if ((m = trimmed.match(/^Configure remote control, network secrets, environment variables, and runtime settings for your local and remote environments\.?$/i))) {
      return text.replace(trimmed, "配置本地和远程环境的远程控制、网络密钥、环境变量及运行时设置。");
    }
    if ((m = trimmed.match(/^Configure voice mode and speech dictation preferences\.?$/i))) {
      return text.replace(trimmed, "配置语音模式和语音听写偏好设置。");
    }
    if ((m = trimmed.match(/^(\d+)s$/))) {
      return text.replace(trimmed, m[1] + "秒前");
    }
    if ((m = trimmed.match(/^(\d+)m$/))) {
      return text.replace(trimmed, m[1] + "分钟前");
    }
    if ((m = trimmed.match(/^(\d+)h$/))) {
      return text.replace(trimmed, m[1] + "小时前");
    }
    if ((m = trimmed.match(/^(\d+)d$/))) {
      return text.replace(trimmed, m[1] + "天前");
    }

    let wordsCount = trimmed.split(/\s+/).length;
    if (wordsCount > 3) return text;

    let lowerText = trimmed.toLowerCase();
    if (coreWords[lowerText]) {
      return text.replace(trimmed, coreWords[lowerText]);
    }
    
    return text;
  }

  function processNode(node) {
    if (node.nodeType === Node.TEXT_NODE) {
      const translated = translateText(node.textContent, node);
      if (translated !== node.textContent) {
        node.textContent = translated;
      }
    } else if (node.nodeType === Node.ELEMENT_NODE) {
      if (node.tagName === 'SCRIPT' || node.tagName === 'STYLE') return;
      if (node.placeholder) {
        const translated = translateText(node.placeholder, node);
        if (translated !== node.placeholder) {
          node.placeholder = translated;
        }
      }
      if (node.title) {
        const translated = translateText(node.title, node);
        if (translated !== node.title) {
          node.title = translated;
        }
      }
      if (node.getAttribute) {
        const ariaLabel = node.getAttribute('aria-label');
        if (ariaLabel) {
          const translated = translateText(ariaLabel, node);
          if (translated !== ariaLabel) {
            node.setAttribute('aria-label', translated);
          }
        }
        const dataTooltip = node.getAttribute('data-tooltip');
        if (dataTooltip) {
          const translated = translateText(dataTooltip, node);
          if (translated !== dataTooltip) {
            node.setAttribute('data-tooltip', translated);
          }
        }
        const dataTitle = node.getAttribute('data-title');
        if (dataTitle) {
          const translated = translateText(dataTitle, node);
          if (translated !== dataTitle) {
            node.setAttribute('data-title', translated);
          }
        }
      }
      // Recursively process child nodes
      Array.from(node.childNodes).forEach(processNode);
    }
  }

  const observer = new MutationObserver((mutations) => {
    mutations.forEach(mutation => {
      if (mutation.type === 'childList') {
        mutation.addedNodes.forEach(node => {
          processNode(node);
        });
      } else if (mutation.type === 'characterData') {
        processNode(mutation.target);
      } else if (mutation.type === 'attributes') {
        processNode(mutation.target);
      }
    });
  });

  document.addEventListener('DOMContentLoaded', () => {
    processNode(document.body);
    observer.observe(document.body, {
      childList: true,
      subtree: true,
      characterData: true,
      attributes: true,
      attributeFilter: ['title', 'placeholder', 'aria-label', 'data-tooltip', 'data-title', 'tooltip']
    });
  });
})();
"""

MENU_TRANSLATOR_INJECTION = r"""
// Antigravity Chinese Localization Engine - Menu
(function() {
  const menuTranslationMap = {
    'File': '文件', 'Edit': '编辑', 'View': '视图', 'Window': '窗口', 'Help': '帮助',
    'New Window': '新建窗口', 'Close Window': '关闭窗口', 'Docs': '官方文档',
    'New Conversation': '新建对话',
    'Check for Updates': '检查更新', 'Checking for Updates...': '正在检查更新...',
    'Downloading Update...': '正在下载更新...', 'Restart to Update': '重启以应用更新',
    'Undo': '撤销', 'Confirm Undo': '确认撤销', 'Revert file changes': '还原文件更改', 'Redo': '重做', 'Cut': '剪切', 'Copy': '复制', 'Paste': '粘贴',
    'Select All': '全选', 'Minimize': '最小化', 'Close': '关闭', 'Quit Antigravity': '退出 Antigravity',
    'About Antigravity': '关于 Antigravity', 'Services': '服务', 'Hide Antigravity': '隐藏 Antigravity',
    'Hide Others': '隐藏其他', 'Show All': '显示全部', 'Force Reload': '强制重新加载',
    'Reload': '重新加载', 'Actual Size': '实际大小', 'Zoom In': '放大', 'Zoom Out': '缩小',
    'Toggle Full Screen': '切换全屏', 'Toggle Developer Tools': '切换开发者工具',
    'Preferences': '偏好设置', 'Settings': '设置', 'Reset Zoom': '重置缩放',
    'Bring All to Front': '前置全部窗口', 'Zoom': '缩放',
    'Connect to WSL': '连接到 WSL', 'Reopen Locally': '在本地重新打开',
    // Context Menus
    'Rename': '重命名', 'Mark Unread': '标记为未读', 'Mark Read': '标记为已读',
    'Duplicate': '制作副本', 'Split': '拆分', 'Split Right': '向右拆分', 'Split Down': '向下拆分',
    'Split Left': '向左拆分', 'Split Up': '向上拆分', 'Replace With New': '替换为新对话',
    'Replace with New': '替换为新对话', 'Replace with new': '替换为新对话',
    'Conversation Name': '对话名称', 'Conversation ID': '对话 ID', 'Project Name': '项目名称',
    'Archive': '归档', 'Delete': '删除', 'Pin': '置顶', 'Unpin': '取消置顶',
    'Pin Conversation': '置顶对话', 'Unpin Conversation': '取消置顶对话',
    'Archive Conversation': '归档对话', 'Delete Conversation': '删除对话',
    'Copy Conversation Name': '复制对话名称', 'Copy Conversation ID': '复制对话 ID',
    'Copy Project Name': '复制项目名称', 'Show in File Explorer': '在文件资源管理器中显示',
    'Project Settings': '项目设置', 'Delete Project': '删除项目', 'Archive Project': '归档项目',
    'Show Less': '收起', 'Add Folder': '添加文件夹', '+ Add Folder': '+ 添加文件夹',
    'View Usage': '查看用量', 'Release Notes': '版本说明', "What's New": '新功能与变化',
    'Turbo': '极速模式', 'Use Global Settings': '使用全局设置', 'Local': '本地',
    // Customize Sections & Overview Panel (2.23.x - 2.42.0)
    'Customize Sections': '自定义版块', 'Customize sections': '自定义版块',
    'Subagents': '子智能体', 'Background Tasks': '后台任务', 'Goals': '目标',
    'Documents': '文档', 'Artifacts': '工件', 'Links': '链接',
    'Modified Files': '已修改文件', 'Uploads': '上传文件',
    'Skills Used': '已使用技能', 'Rules Used': '已使用规则', 'Tools Used': '已使用工具',
    // Search & Navigation
    'Search Conversations': '搜索对话', 'Search conversations': '搜索对话',
    'Search Conversations...': '搜索对话...', 'Search conversations...': '搜索对话...',
    'Toggle Sidebar': '切换侧边栏', 'Collapse Sidebar': '折叠侧边栏',
    'Go Back': '后退', 'Go Forward': '前进',
    'Toggle Overview Panel': '切换概览面板', 'Toggle overview panel': '切换概览面板',
    'Toggle Artifacts Panel': '切换工件面板', 'Toggle Review Panel': '切换审阅面板',
    'Overview Panel': '概览面板', 'Toggle Panel': '切换面板',
    // 2.26.0 - 2.42.0 Menus & Dropdown Options
    'No Project': '无项目', 'Mentions': '提及', 'Actions': '操作',
    'Sort Projects': '项目排序', 'Custom Order': '自定义顺序',
    'Display': '显示', 'Auto Pin': '自动置顶', 'Archived Only': '仅已归档',
    'Mark All as Read': '全部标记为已读', 'Mark all as read': '全部标记为已读',
    'Create with Prompt': '使用提示词创建',
    // 2.26.0 - 2.42.0 Items
    'Permission Preset': '权限预设',
    'Auto (Preview)': '自动 (预览版)',
    'Automatically decide if commands run.': '自动决定是否运行命令。',
    'Extensions': '扩展', 'Extension': '扩展',
    'Android Compose Preview': 'Android Compose 预览',
    'Android Device Hub': 'Android 设备中心',
    'Biomolecular Structure Viewer': '生物分子结构查看器',
    'Enable Notifications for Agent': '启用智能体通知',
    'Enable Sounds for Agent': '启用智能体声音',
    'Sound': '声音', 'Sounds': '声音', 'Volume': '音量',
    // Browser, Feedback & Shortcuts (2.28.0 - 2.42.0)
    'Built-in Browser': '内置浏览器', 'External Browser': '外部浏览器',
    'Open Links In': '打开链接方式', 'Browser Subagent': '浏览器子智能体',
    'Give Feedback': '提供反馈', 'Remote Control Issue': '远程控制问题',
    'Legal Help': '法律帮助',
    'New Tab': '新建标签页', 'Reopen Closed Tab': '重新打开关闭的标签页',
    'Move Conversation Up': '向上移动对话', 'Move Conversation Down': '向下移动对话',
    'Previous Aux Pane Tab': '上一个辅助面板标签', 'Next Aux Pane Tab': '下一个辅助面板标签',
    'Archive This Conversation': '归档此对话',
    'Toggle Maximize Auxiliary Pane': '切换最大化辅助面板',
    'Toggle Terminal': '切换终端',
    // 2.42.0 Side Panel & Settings
    'Previous Side Panel Tab': '上一个侧边面板标签', 'Next Side Panel Tab': '下一个侧边面板标签',
    'Toggle Side Panel': '切换侧边面板', 'Toggle Maximize Side Panel': '切换最大化侧边面板',
    'Search Shortcuts': '搜索快捷键', 'Voice Mode': '语音模式', 'Download Location': '下载位置',
    'Browsing History': '浏览历史', 'Conversation Steps': '对话步骤', 'Screen Reader Mode': '屏幕阅读器模式',
    'Mute Voice Mic': '静音语音麦克风', 'Mute Voice Speaker': '静音语音扬声器',
    'Interface Layout': '界面布局', 'Knowledge Work': '知识工作', 'Software Engineering': '软件工程',
    'Permission Details': '权限详情', 'Chat Layout': '对话布局',
    'Swarm': '蜂群协作 (Swarm)',
    'Submit Prompt (Alternate to Enter)': '提交提示词（回车备选键）',
    'Jump to Previous Prompt': '跳转到上一个提示词',
    'Jump to Next Prompt': '跳转到下一个提示词',
    'Pin / Unpin Conversation': '置顶 / 取消置顶对话',
    'System default': '跟随系统',
    'Open Command Palette': '打开命令面板',
    'Close Tab': '关闭标签页',
    'Open Keyboard Shortcuts': '打开键盘快捷键',
    'Cancel Generation': '取消生成',
    'Toggle Project Selector': '切换项目选择器',
    'Find in Conversation': '在对话中查找',
    'Comment on Selection': '评论所选内容',
    'Side Question Selection': '辅助提问所选内容',
    'Split Conversation Horizontally': '水平拆分对话',
    'Split Conversation Vertically': '垂直拆分对话',
    'Open File': '打开文件',
    'Side Question': '辅助提问',
    'See all': '查看全部',
    'Input Box': '输入框',
    'Queued messages': '排队消息',
    'Export Artifact': '导出工件',
    'Export as PDF': '导出为 PDF',
    'Export As PDF': '导出为 PDF',
    'Prevent sleep': '阻止休眠',
    'Keep in menu bar': '常驻菜单栏',
    'Notification settings': '通知设置',
    'Automatic check for updates': '自动检查更新',
    'Font size': '字体大小',
    'Conversation width': '对话宽度',
    'Browser actuation rules': '浏览器操作规则',
    'Thinking effort': '思考强度',
    'Thinking Effort': '思考强度',
    'Extra High': '极高',
    'Paid Pro': '付费 Pro',
    'Genomics': '基因组学',
    'Chemistry': '化学',
    'Structural Biology': '结构生物学',
    'Scientific Literature': '科学文献',
    // 2.42.0 Menu Additions
    'Close Other Tabs': '关闭其他标签页',
    'Close Tabs to the Right': '关闭右侧标签页',
    'Close All Tabs': '关闭所有标签页',
    'Open in New Window': '在新窗口中打开',
    'Install Update': '安装更新',
    'Skip This Version': '跳过此版本',
    'Copy Diagnostics': '复制诊断信息',
    'Focus Mode': '专注模式',
    'Compact Mode': '紧凑模式',
    'Search Settings': '搜索设置',
    'Side Panel': '侧边面板',
    'Fork': '派生分支',
    'Fork conversation in this folder': '在此文件夹中派生对话分支',
    'Manage': '管理',
    'Preferences': '偏好设置',
    'Environments': '环境'
  };
  function translateMenu(menuItem) {
    if (!menuItem) return;
    if (menuItem.label) {
      const trimmed = menuItem.label.trim();
      if (menuTranslationMap[trimmed]) {
        menuItem.label = menuItem.label.replace(trimmed, menuTranslationMap[trimmed]);
      }
    }
    if (menuItem.submenu && menuItem.submenu.items) {
      menuItem.submenu.items.forEach(translateMenu);
    }
    if (menuItem.submenu && Array.isArray(menuItem.submenu)) {
      menuItem.submenu.forEach(translateMenu);
    }
  }

  try {
    const { Menu } = require('electron');
    if (Menu && Menu.buildFromTemplate && !Menu.__isTranslated) {
      const originalBuildFromTemplate = Menu.buildFromTemplate;
      Menu.buildFromTemplate = function(template) {
        if (template && Array.isArray(template)) {
          template.forEach(translateMenu);
        }
        return originalBuildFromTemplate.call(this, template);
      };
      Menu.__isTranslated = true;
    }
  } catch(e) {
    console.error("Menu hooking failed:", e);
  }
})();
"""

def extract_asar(asar_path, dest_dir):
    import struct
    with open(asar_path, 'rb') as f:
        data = f.read(16)
        magic, size, u1, header_size = struct.unpack('<4I', data)
        header_json = f.read(header_size).decode('utf-8')
        header = json.loads(header_json)
        base_offset = 8 + size
        
        def extract_node(node, current_path):
            if not os.path.exists(current_path):
                os.makedirs(current_path)
            for name, info in node.items():
                path = os.path.join(current_path, name)
                if 'files' in info:
                    extract_node(info['files'], path)
                elif 'offset' in info:
                    f.seek(base_offset + int(info['offset']))
                    file_data = f.read(int(info['size']))
                    with open(path, 'wb') as out_f:
                        out_f.write(file_data)
        
        extract_node(header.get('files', {}), dest_dir)

def get_installed_version():
    try:
        pkg_path = os.path.join(UNPACKED_APP_DIR, "package.json")
        if os.path.exists(pkg_path):
            with open(pkg_path, "r", encoding="utf-8") as f:
                return json.load(f).get("version", TARGET_VERSION)
        if os.path.exists(ASAR_PATH):
            import struct
            with open(ASAR_PATH, 'rb') as f:
                data = f.read(16)
                magic, size, u1, header_size = struct.unpack('<4I', data)
                header = json.loads(f.read(header_size).decode('utf-8'))
                info = header.get('files', {}).get('package.json')
                if info:
                    f.seek(8 + size + int(info['offset']))
                    return json.loads(f.read(int(info['size'])).decode('utf-8')).get("version", TARGET_VERSION)
    except Exception:
        pass
    return TARGET_VERSION

def apply_patch():
    ver = get_installed_version()
    print("=======================================================")
    print(f"          Antigravity v{ver} 桌面端 一键汉化补丁")
    print("=======================================================")
    print("\n[执行] 正在为您关闭 Antigravity 程序...")
    os.system("taskkill /F /IM Antigravity.exe >nul 2>&1")

    # 1. 确保核心文件提取完整并与最新版本匹配
    need_extract = False
    if not os.path.exists(UNPACKED_APP_DIR):
        need_extract = True
    elif os.path.exists(ASAR_PATH):
        # 如果存在官方原版 app.asar，说明可能有新版本覆盖安装或更新
        # 检查 unpacked app 是否过时
        pkg_in_unpacked = os.path.join(UNPACKED_APP_DIR, "package.json")
        if not os.path.exists(pkg_in_unpacked):
            need_extract = True
        else:
            try:
                with open(pkg_in_unpacked, "r", encoding="utf-8") as f:
                    curr_v = json.load(f).get("version", "")
                if curr_v != ver:
                    print(f"[提示] 检测到应用已升级 (v{curr_v} -> v{ver})，将重新解包...")
                    shutil.rmtree(UNPACKED_APP_DIR, ignore_errors=True)
                    need_extract = True
            except Exception:
                need_extract = True

    if need_extract:
        if not os.path.exists(ASAR_PATH):
            print(f"[错误] 未找到 app.asar: {ASAR_PATH} 或解包目录: {UNPACKED_APP_DIR}")
            return False
        
        print(f"[执行] 正在提取 app.asar 核心文件 (v{ver})...")
        try:
            extract_asar(ASAR_PATH, UNPACKED_APP_DIR)
            print("[完成] 文件提取完毕.")
        except Exception as e:
            print(f"[错误] 提取 app.asar 失败: {e}")
            return False
    else:
        print(f"[状态] 发现已就绪的工作目录: {UNPACKED_APP_DIR}")

    # 2. 注入各个组件
    preload_path = os.path.join(UNPACKED_APP_DIR, "dist", "preload.js")
    menu_path = os.path.join(UNPACKED_APP_DIR, "dist", "menu.js")
    tray_path = os.path.join(UNPACKED_APP_DIR, "dist", "tray.js")
    main_path = os.path.join(UNPACKED_APP_DIR, "dist", "main.js")

    append_once(preload_path, DOM_TRANSLATOR_INJECTION, "Antigravity Chinese Localization Engine", "Web UI Injection")
    append_once(menu_path, MENU_TRANSLATOR_INJECTION, "Antigravity Chinese Localization Engine - Menu", "Menu Translator Injection")
    append_once(main_path, MENU_TRANSLATOR_INJECTION, "Antigravity Chinese Localization Engine - Menu", "Main Process Menu Translator Injection")

    # 汉化托盘与主程序对话框
    if os.path.exists(tray_path):
        # 兼容旧版及 2.11 / 2.12+ 托盘 agent count 替换
        replace_in_file(tray_path, "'Show Antigravity'", "'显示 Antigravity'")
        replace_in_file(tray_path, "'Quit'", "'退出'")
        replace_in_file(tray_path, "'No agents running'", "'暂无运行中的智能体'")
        
        # 2.11/2.12 多行拼接模式替换
        with open(tray_path, "r", encoding="utf-8") as f:
            tray_content = f.read()
        
        pattern = re.compile(
            r"countItem\.label\s*=\s*\(\s*count\s*>\s*0\s*\?\s*`\$\{count\}`\s*:\s*'No'\s*\)\s*\+\s*' agent'\s*\+\s*\(count\s*===\s*1\s*\?\s*''\s*:\s*'s'\)\s*\+\s*' running';",
            re.MULTILINE
        )
        if pattern.search(tray_content):
            tray_content = pattern.sub(
                "countItem.label = count > 0 ? `${count} 个智能体运行中` : '暂无运行中的智能体';",
                tray_content
            )
            with open(tray_path, "w", encoding="utf-8") as f:
                f.write(tray_content)
            print(f"[成功] 执行托盘计数逻辑汉化 ({os.path.basename(tray_path)})")
        elif "count > 0 ? `${count} 个智能体运行中`" in tray_content:
            print(f"[跳过] 托盘计数已汉化 ({os.path.basename(tray_path)})")

    if os.path.exists(main_path):
        replace_in_file(main_path, "label: 'No agents running'", "label: '暂无运行中的智能体'")
        replace_in_file(main_path, "label: 'Quit'", "label: '退出'")
        replace_in_file(main_path, "label: `Open ${electron_1.app.getName()}`", "label: `打开 ${electron_1.app.getName()}`")
        replace_in_file(main_path, "title: 'Confirm Quit'", "title: '确认退出'")
        replace_in_file(main_path, "message: 'Are you sure you want to quit?'", "message: '您确定要退出吗？'")
        replace_in_file(main_path, "detail: 'There may be agents or background tasks running.'", "detail: '可能仍有智能体或后台任务正在运行。'")
        replace_in_file(main_path, "buttons: ['Cancel', 'Quit']", "buttons: ['取消', '退出']")
        replace_in_file(main_path, "'WSL setup failed'", "'WSL 配置失败'")
        replace_in_file(main_path, "title: 'WSL distro not found'", "title: '未找到 WSL 分发版'")
        replace_in_file(main_path, "detail: 'Antigravity opened on Windows instead.'", "detail: 'Antigravity 已改为在 Windows 上打开。'")

    # 汉化 loadingOverlay (Splash Screen)
    loading_path = os.path.join(UNPACKED_APP_DIR, "dist", "loadingOverlay.js")
    if os.path.exists(loading_path):
        replace_in_file(loading_path, ">Loading Antigravity<", ">正在加载 Antigravity<")

    # 汉化 IDE Install Wizard
    wizard_path = os.path.join(UNPACKED_APP_DIR, "dist", "ideInstall", "wizardHtml.js")
    if os.path.exists(wizard_path):
        replace_in_file(wizard_path, "<title>Welcome to Antigravity</title>", "<title>欢迎使用 Antigravity</title>")
        replace_in_file(wizard_path, "Setting up…", "正在设置…")
        replace_in_file(wizard_path, "<h1>Welcome to the new Antigravity!</h1>", "<h1>欢迎使用全新 Antigravity！</h1>")
        replace_in_file(wizard_path, "Antigravity has been redesigned to put agents first with new capabilities. If you'd still like a code editor, you can download it as a separate app named <b>Antigravity IDE</b>.", "Antigravity 经过全新设计，以智能体优先并带来全新能力。如果您仍需要代码编辑器，可以单独下载 <b>Antigravity IDE</b>。")
        replace_in_file(wizard_path, "<span>Download the Antigravity IDE</span>", "<span>下载 Antigravity IDE</span>")
        replace_in_file(wizard_path, ">Explore the new Antigravity<", ">探索全新 Antigravity<")

    # 汉化 2.16 WSL 相关组件 (provisionSplash & wsl.js)
    provision_path = os.path.join(UNPACKED_APP_DIR, "dist", "provisionSplash.js")
    if os.path.exists(provision_path):
        replace_in_file(provision_path, "Setting up WSL:", "正在配置 WSL:")

    wsl_path = os.path.join(UNPACKED_APP_DIR, "dist", "wsl.js")
    if os.path.exists(wsl_path):
        replace_in_file(wsl_path, "Downloading the Antigravity binary", "正在下载 Antigravity 二进制组件")
        replace_in_file(wsl_path, "Installing into ${distro}", "正在安装到 ${distro}")

    # 3. 禁用原生 app.asar 以强制读取汉化代码
    if os.path.exists(ASAR_PATH):
        print("\n[执行] 正在禁用官方 app.asar，以强制读取汉化代码...")
        disabled_path = ASAR_PATH + ".disabled"
        if os.path.exists(disabled_path):
            try:
                os.remove(disabled_path)
            except Exception:
                pass
        os.rename(ASAR_PATH, disabled_path)
        print("[成功] app.asar -> app.asar.disabled")

    print("\n=======================================================")
    print(f"  汉化补丁注入成功！正在为您自动启动 Antigravity v{ver}...")
    print("=======================================================")
    exe_path = os.path.join(APP_DIR, "Antigravity.exe")
    if os.path.exists(exe_path):
        os.startfile(exe_path)
    return True

def append_once(file_path, content, marker, name):
    if not os.path.exists(file_path):
        print(f"[警告] 未找到文件 {os.path.basename(file_path)}，已跳过注入 {name}。")
        return
    
    with open(file_path, "r", encoding="utf-8") as f:
        existing = f.read()
    
    if marker in existing:
        print(f"[状态] 发现已存在的 {name}，正在热更新词典...")
        idx = existing.find("// " + marker)
        if idx == -1:
            idx = existing.find(marker)
        if idx != -1:
            clean_content = existing[:idx].rstrip()
            with open(file_path, "w", encoding="utf-8") as f:
                f.write(clean_content + "\n" + content + "\n")
            print(f"[成功] 词典热更新完成：{name} ({os.path.basename(file_path)})")
        return
    
    with open(file_path, "a", encoding="utf-8") as f:
        f.write("\n" + content + "\n")
    print(f"[成功] 注入完成：{name} ({os.path.basename(file_path)})")

def replace_in_file(file_path, target, replacement):
    if not os.path.exists(file_path):
        return
    with open(file_path, "r", encoding="utf-8") as f:
        content = f.read()
    if replacement in content:
        print(f"[跳过] 目标已替换 ({os.path.basename(file_path)})")
        return
    if target not in content:
        return
    content = content.replace(target, replacement)
    with open(file_path, "w", encoding="utf-8") as f:
        f.write(content)
    print(f"[成功] 执行目标替换 ({os.path.basename(file_path)})")

if __name__ == "__main__":
    apply_patch()
