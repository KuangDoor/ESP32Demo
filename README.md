# ESP32Demo

> ESP32 Wi-Fi + Web 服务器：手机浏览器控制 LED。
> 入门项目，但实践了工业级工程方法论（前后端分离 + 代码生成）。

基于 **Arduino 框架 + PlatformIO**，跟 B 站 [Homepea《ESP32 超详细教程》](https://www.bilibili.com/video/BV1tv411w74d) 主线。

---

## ✨ 亮点

这不是普通的"点灯 demo"。它在入门阶段就实践了软件工程方法论：

| 方法论 | 体现 |
|--------|------|
| **关注点分离** | `web/`（前端）/ `src/`（后端）/ `tools/`（构建）三目录隔离 |
| **组合优于继承** | 后端通过 `#include` 组合前端契约，不内嵌 HTML |
| **契约式设计** | `embed_web.py` 生成稳定的 `.h` 契约，前后端独立演进 |
| **密码隔离** | `credentials.h` + `.gitignore`，密码永不进版本库 |
| **为变化设计（MVP）** | `web/` 加文件即可扩展，架构不变 |
| **约定式提交** | 所有 commit 遵循 [Conventional Commits](https://www.conventionalcommits.org/) |

---

## 📋 功能

- ✅ Wi-Fi 连接（2.4GHz）
- ✅ HTTP Web 服务器（端口 80）
- ✅ 手机浏览器控制 GPIO2 LED（开/关）
- ✅ 实时状态显示（网页 + 串口双验证）

---

## 🔧 硬件 / 软件

### 硬件
- ESP32 DevKitC V4（WROOM-32）
- **USB 数据线**（⚠️ 充电线不行，必须能传数据的）
- 可选：LED + 220Ω 电阻（接 GPIO2，看真实灯亮；没有也能用串口+网页验证）

### 软件
- [VS Code](https://code.visualstudio.com/)
- [PlatformIO IDE](https://platformio.org/)（VSCode 插件）
- Python 3（跑 `embed_web.py`）

---

## 📁 项目结构

```
ESP32Demo/
├── web/                        前端工程（纯 HTML，VSCode 全套编辑体验）
│   └── index.html
├── tools/                      构建脚本（翻译桥）
│   └── embed_web.py            HTML → C++ 契约（RAW 字符串）
├── src/
│   ├── main.cpp                后端控制逻辑（路由 + GPIO）
│   ├── credentials.h           Wi-Fi 密码（.gitignore，本地创建）
│   ├── credentials.h.example   密码模板
│   └── generated/              脚本生成（.gitignore）
├── platformio.ini              PlatformIO 工程配置
├── CLAUDE.md                   项目规则（含约定式提交规范）
└── .gitignore
```

---

## 🚀 快速开始

```bash
# 1. 克隆
git clone <repo-url>
cd ESP32Demo

# 2. 配置 Wi-Fi 密码（credentials.h 不进 git，要本地创建）
cp src/credentials.h.example src/credentials.h
# 编辑 credentials.h，填你自己的 Wi-Fi 名 + 密码

# 3. 生成前端契约（把 web/index.html 编译成 src/generated/index_html.h）
python tools/embed_web.py

# 4. 编译 + 烧录（USB 接板子）
pio run -t upload

# 5. 看串口拿 IP（115200 波特率）
pio device monitor
```

打开串口会看到：
```
✅ Wi-Fi 连上
🌐 ESP32 IP: 192.168.1.108
🚀 HTTP 服务已启动（端口 80）
```

**手机连同一个 Wi-Fi**，浏览器输入上面的 IP → 看到 LED 控制网页。

---

## 🛠️ 工作流（改前端 vs 改后端互不干扰）

```
改前端（HTML/CSS）：
  ① 编辑 web/index.html（VSCode 全套前端体验）
  ② python tools/embed_web.py    ← 重新生成契约
  ③ pio run -t upload            ← 烧录

改后端（控制逻辑）：
  ① 编辑 src/main.cpp
  ② pio run -t upload            ← 烧录（不用跑脚本）
```

> **高内聚低耦合**：改前端不动后端，改后端不动前端。

---

## 📐 架构：前后端如何组合

```
前端工程 (web/)             后端工程 (src/main.cpp)
纯 HTML/CSS                C++ 控制逻辑
VSCode 前端体验            PlatformIO 嵌入式工具链
     │                              │
     └────────┐    ┌────────────────┘
              ▼    ▼
         embed_web.py（翻译桥）
              │
              ▼
     src/generated/index_html.h
     （契约：const char INDEX_HTML[]）
              │
              ▼
     main.cpp #include 契约 → server.send()
```

---

## 📝 Git 提交规范

遵循 [Conventional Commits](https://www.conventionalcommits.org/)：

```
<type>(<scope>): <description>

type: feat | fix | docs | style | refactor | test | chore | perf | build | ci | revert
```

示例：`feat: 添加 Wi-Fi 连接`、`fix: 修复 GPIO2 启动电平`、`docs: 更新 README`

详见 [`CLAUDE.md`](./CLAUDE.md)。

---

## 📚 学习路线

跟 Homepea《ESP32 超详细教程》主线：

- ✅ P1 环境搭建（VSCode + PlatformIO）
- ✅ P2 引脚 + strapping pins + boot mode
- ✅ P5 Wi-Fi 连接
- ✅ Web 服务器（**本项目**）
- ⬜ B 站粉丝数监控（HTTP GET + JSON）
- ⬜ 大模型 API 对话（HTTPS + POST + AI）
- ⬜ 多线程 / BLE / 微信小程序

---

## 📄 License

MIT
