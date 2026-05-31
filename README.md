<div align="center">

# 🛠️ DevToolKit-CLI

**Lightweight Terminal AI-Powered Developer Toolkit**

Zero Dependencies • Pure Python Standard Library • Interactive TUI

[![Python 3.8+](https://img.shields.io/badge/Python-3.8%2B-blue.svg)](https://www.python.org/downloads/)
[![License: MIT](https://img.shields.io/badge/License-MIT-green.svg)](LICENSE)
[![Zero Dependencies](https://img.shields.io/badge/Dependencies-0-orange.svg)]()

---

**[简体中文](#简体中文) | [繁體中文](#繁體中文) | [English](#english)**

---

</div>

## English

### 🎉 About

**DevToolKit-CLI** is a lightweight, zero-dependency terminal developer toolkit that packs 60+ essential development tools into a beautiful interactive TUI interface. Built entirely with Python's standard library — no pip install required, no external packages, just pure productivity.

**💡 Inspiration**: Inspired by popular web-based developer toolboxes like CyberChef and IT-Tools, DevToolKit-CLI brings the same power directly to your terminal — fast, private, and always available.

**✨ What makes it different**:
- **Zero dependencies** — runs on any system with Python 3.8+
- **60+ tools** across 9 categories
- **Interactive TUI** with keyboard navigation
- **One-click clipboard copy** for all results
- **Pipe-friendly** — works with stdin/stdout
- **Offline-first** — no network required

### ✨ Core Features

| Category | Tools |
|----------|-------|
| 🔧 **JSON Tools** | Format, Minify, Validate, Path Query, JSON→CSV |
| 🔄 **Encode/Decode** | Base64, URL, HTML, Hex, ROT13, Binary, Unicode |
| 🛡️ **Hash & Crypto** | MD5, SHA-1/256/512, Password Generator, UUID, NanoID |
| 📝 **Text Tools** | Word Count, Case Convert, camelCase/snake_case, Extract Emails/URLs |
| 🎨 **Color Tools** | HEX/RGB/HSL Conversion, Palette Generator, WCAG Contrast |
| ⏰ **Time Tools** | Timestamp Convert, Date Diff, Countdown, Duration Format |
| 🔍 **Regex Tools** | Pattern Tester, Match Extractor, Common Patterns Library |
| 🌐 **Network Tools** | DNS Lookup, IP Info, Port Scanner, Network Info |
| 🔢 **Number Tools** | Base Converter (DEC/HEX/BIN/OCT), ASCII Table |

### 🚀 Quick Start

**Requirements**: Python 3.8+ (no other dependencies!)

```bash
# Clone the repository
git clone https://github.com/gitstq/DevToolKit-CLI.git
cd DevToolKit-CLI

# Run directly (no install needed!)
python -m devtoolkit

# Or install as a command
pip install .
devtoolkit
```

**That's it!** No npm, no pip install of 50 packages, no build tools. Just Python.

### 📖 Usage Guide

#### Interactive Mode
Launch the TUI and navigate with arrow keys:

```bash
python -m devtoolkit
```

**Navigation**:
- `↑/↓` — Navigate categories
- `Enter` — Select category/tool
- `1-9` — Jump to category
- `C` — Copy last result to clipboard
- `Q/ESC` — Back/Quit
- `H` — Help

#### Examples

**JSON Formatting**:
```
Enter JSON text: {"name":"DevToolKit","version":"1.0.0","features":["fast","lightweight"]}
→ Pretty-printed JSON output
```

**Hash Calculation**:
```
Enter text: hello world
→ MD5:     5eb63bbbe01eeed093cb22bb8f5acdc3
→ SHA-1:   2aae6c35c94fcfb415dbe95f408b9ce91ee846ed
→ SHA-256: b94d27b9934d3e08a52e52d7da7dabfac484efe37a5380ee9088f7ace2efcde9
→ SHA-512: 309ecc489c12d6eb4cc40f50c902f2b4d0ed77ee511a7c7a9bcd3ca86d4cd86f...
```

**Color Conversion**:
```
Enter color: #FF5733
→ HEX: #FF5733
→ RGB: RGB(255, 87, 51)
→ HSL: HSL(11.0°, 100.0%, 60.0%)
→ [█████] Preview
```

### 💡 Design Philosophy & Roadmap

**Design Principles**:
- **Simplicity First** — Every tool should work in 3 steps or less
- **Zero Friction** — No installation, no configuration, no accounts
- **Privacy** — All processing happens locally, nothing leaves your machine
- **Extensibility** — Easy to add new tools with a consistent pattern

**Roadmap**:
- [ ] Batch file processing mode
- [ ] Configuration file support (`.devtoolkitrc`)
- [ ] Plugin system for custom tools
- [ ] History of recent conversions
- [ ] Fuzzy search across all tools

### 📦 Installation & Deployment

```bash
# Method 1: Direct run (recommended for quick use)
git clone https://github.com/gitstq/DevToolKit-CLI.git
python DevToolKit-CLI/devtoolkit/__main__.py

# Method 2: pip install
pip install git+https://github.com/gitstq/DevToolKit-CLI.git

# Method 3: As a Python module
export PYTHONPATH=/path/to/DevToolKit-CLI
python -m devtoolkit
```

**Compatible Environments**:
- ✅ Linux (Ubuntu, Debian, Fedora, Arch, etc.)
- ✅ macOS
- ✅ Windows (WSL recommended)
- ✅ Any system with Python 3.8+

### 🤝 Contributing

Contributions are welcome! Please read our [Contributing Guide](CONTRIBUTING.md).

1. Fork the repository
2. Create your feature branch (`git checkout -b feature/amazing`)
3. Commit your changes (`git commit -m 'feat: add amazing feature'`)
4. Push to the branch (`git push origin feature/amazing`)
5. Open a Pull Request

### 📄 License

This project is licensed under the MIT License — see the [LICENSE](LICENSE) file for details.

---

## 简体中文

### 🎉 项目介绍

**DevToolKit-CLI** 是一个轻量级、零依赖的终端开发者工具箱，将60+种常用开发工具集成到一个精美的交互式TUI界面中。完全基于Python标准库构建——无需pip安装任何第三方包，开箱即用。

**💡 灵感来源**：借鉴了CyberChef、IT-Tools等热门Web端开发者工具箱的产品理念，将同样的强大功能直接带到你的终端中——快速、私密、随时可用。

**✨ 差异化亮点**：
- **零外部依赖** — 只要有Python 3.8+即可运行
- **60+工具** 覆盖9大类别
- **交互式TUI** 键盘导航，操作流畅
- **一键复制** 所有结果可直接复制到剪贴板
- **管道友好** — 支持stdin/stdout
- **离线优先** — 无需网络连接

### ✨ 核心特性

| 分类 | 工具 |
|------|------|
| 🔧 **JSON工具** | 格式化、压缩、验证、路径查询、JSON转CSV |
| 🔄 **编解码** | Base64、URL、HTML、Hex、ROT13、二进制、Unicode |
| 🛡️ **哈希加密** | MD5、SHA-1/256/512、密码生成器、UUID、NanoID |
| 📝 **文本工具** | 字数统计、大小写转换、驼峰/下划线命名、提取邮箱/URL |
| 🎨 **颜色工具** | HEX/RGB/HSL互转、调色板生成、WCAG对比度 |
| ⏰ **时间工具** | 时间戳转换、日期差计算、倒计时、时长格式化 |
| 🔍 **正则工具** | 正则测试器、匹配提取、常用正则库 |
| 🌐 **网络工具** | DNS查询、IP信息、端口扫描、网络信息 |
| 🔢 **数字工具** | 进制转换（十/十六/二/八进制）、ASCII码表 |

### 🚀 快速开始

**环境要求**：仅需Python 3.8+（无其他依赖！）

```bash
# 克隆仓库
git clone https://github.com/gitstq/DevToolKit-CLI.git
cd DevToolKit-CLI

# 直接运行（无需安装！）
python -m devtoolkit

# 或安装为命令行工具
pip install .
devtoolkit
```

**就这么简单！** 不需要npm，不需要安装50个pip包，不需要构建工具。只需要Python。

### 📖 详细使用指南

#### 交互模式
启动TUI界面，使用方向键导航：

```bash
python -m devtoolkit
```

**操作说明**：
- `↑/↓` — 上下导航分类
- `Enter` — 选择分类/工具
- `1-9` — 快速跳转到分类
- `C` — 复制上次结果到剪贴板
- `Q/ESC` — 返回/退出
- `H` — 帮助

#### 使用示例

**JSON格式化**：
```
输入JSON文本: {"name":"DevToolKit","version":"1.0.0","features":["fast","lightweight"]}
→ 输出格式化后的JSON
```

**哈希计算**：
```
输入文本: hello world
→ MD5:     5eb63bbbe01eeed093cb22bb8f5acdc3
→ SHA-256: b94d27b9934d3e08a52e52d7da7dabfac484efe37a5380ee9088f7ace2efcde9
```

**颜色转换**：
```
输入颜色: #FF5733
→ HEX: #FF5733
→ RGB: RGB(255, 87, 51)
→ HSL: HSL(11.0°, 100.0%, 60.0%)
→ [█████] 预览
```

### 💡 设计思路与迭代规划

**设计理念**：
- **极简优先** — 每个工具操作不超过3步
- **零摩擦** — 无需安装、无需配置、无需注册
- **隐私至上** — 所有处理在本地完成，数据不离开你的机器
- **可扩展** — 统一的工具模式，轻松添加新功能

**迭代规划**：
- [ ] 批量文件处理模式
- [ ] 配置文件支持（`.devtoolkitrc`）
- [ ] 插件系统
- [ ] 历史记录功能
- [ ] 全工具模糊搜索

### 📦 打包与部署指南

```bash
# 方式一：直接运行（推荐快速使用）
git clone https://github.com/gitstq/DevToolKit-CLI.git
python DevToolKit-CLI/devtoolkit/__main__.py

# 方式二：pip安装
pip install git+https://github.com/gitstq/DevToolKit-CLI.git

# 方式三：作为Python模块
export PYTHONPATH=/path/to/DevToolKit-CLI
python -m devtoolkit
```

**兼容环境**：
- ✅ Linux（Ubuntu、Debian、Fedora、Arch等）
- ✅ macOS
- ✅ Windows（推荐WSL）
- ✅ 任何安装了Python 3.8+的系统

### 🤝 贡献指南

欢迎贡献！请阅读我们的[贡献指南](CONTRIBUTING.md)。

### 📄 开源协议

本项目基于MIT开源协议 — 详见 [LICENSE](LICENSE) 文件。

---

## 繁體中文

### 🎉 專案介紹

**DevToolKit-CLI** 是一個輕量級、零依賴的終端開發者工具箱，將60+種常用開發工具整合到一個精美的互動式TUI介面中。完全基於Python標準函式庫構建——無需pip安裝任何第三方套件，開箱即用。

**💡 靈感來源**：借鑒了CyberChef、IT-Tools等熱門Web端開發者工具箱的產品理念，將同樣的強大功能直接帶到你的終端中——快速、私密、隨時可用。

**✨ 差異化亮點**：
- **零外部依賴** — 只要有Python 3.8+即可運行
- **60+工具** 涵蓋9大類別
- **互動式TUI** 鍵盤導航，操作流暢
- **一鍵複製** 所有結果可直接複製到剪貼簿
- **管道友好** — 支援stdin/stdout
- **離線優先** — 無需網路連接

### ✨ 核心特性

| 分類 | 工具 |
|------|------|
| 🔧 **JSON工具** | 格式化、壓縮、驗證、路徑查詢、JSON轉CSV |
| 🔄 **編解碼** | Base64、URL、HTML、Hex、ROT13、二進制、Unicode |
| 🛡️ **雜湊加密** | MD5、SHA-1/256/512、密碼產生器、UUID、NanoID |
| 📝 **文字工具** | 字數統計、大小寫轉換、駝峰/底線命名、提取郵箱/URL |
| 🎨 **顏色工具** | HEX/RGB/HSL互轉、調色板產生、WCAG對比度 |
| ⏰ **時間工具** | 時間戳轉換、日期差計算、倒計時、時長格式化 |
| 🔍 **正則工具** | 正則測試器、匹配提取、常用正則庫 |
| 🌐 **網路工具** | DNS查詢、IP資訊、連接埠掃描、網路資訊 |
| 🔢 **數字工具** | 進位轉換（十/十六/二/八進制）、ASCII碼表 |

### 🚀 快速開始

**環境要求**：僅需Python 3.8+（無其他依賴！）

```bash
# 克隆倉庫
git clone https://github.com/gitstq/DevToolKit-CLI.git
cd DevToolKit-CLI

# 直接運行（無需安裝！）
python -m devtoolkit

# 或安裝為命令列工具
pip install .
devtoolkit
```

### 📖 詳細使用指南

#### 互動模式
啟動TUI介面，使用方向鍵導航：

```bash
python -m devtoolkit
```

**操作說明**：
- `↑/↓` — 上下導航分類
- `Enter` — 選擇分類/工具
- `1-9` — 快速跳轉到分類
- `C` — 複製上次結果到剪貼簿
- `Q/ESC` — 返回/退出
- `H` — 幫助

### 💡 設計思路與迭代規劃

**設計理念**：
- **極簡優先** — 每個工具操作不超過3步
- **零摩擦** — 無需安裝、無需配置、無需註冊
- **隱私至上** — 所有處理在本地完成，資料不離開你的機器
- **可擴展** — 統一的工具模式，輕鬆添加新功能

**迭代規劃**：
- [ ] 批量檔案處理模式
- [ ] 設定檔支援（`.devtoolkitrc`）
- [ ] 外掛系統
- [ ] 歷史記錄功能
- [ ] 全工具模糊搜尋

### 📦 打包與部署指南

```bash
# 方式一：直接運行
git clone https://github.com/gitstq/DevToolKit-CLI.git
python DevToolKit-CLI/devtoolkit/__main__.py

# 方式二：pip安裝
pip install git+https://github.com/gitstq/DevToolKit-CLI.git

# 方式三：作為Python模組
export PYTHONPATH=/path/to/DevToolKit-CLI
python -m devtoolkit
```

**相容環境**：
- ✅ Linux（Ubuntu、Debian、Fedora、Arch等）
- ✅ macOS
- ✅ Windows（推薦WSL）
- ✅ 任何安裝了Python 3.8+的系統

### 🤝 貢獻指南

歡迎貢獻！請閱讀我們的[貢獻指南](CONTRIBUTING.md)。

### 📄 開源協議

本專案基於MIT開源協議 — 詳見 [LICENSE](LICENSE) 檔案。

---

<div align="center">

**Made with ❤️ by DevToolKit Team**

⭐ If you find this useful, please give it a star!

</div>
