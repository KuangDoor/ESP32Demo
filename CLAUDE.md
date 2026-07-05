# ESP32Demo · 项目规则

> 遵循全局 `~/.claude/CLAUDE.md` 的核心哲学与方法论。本文件只写项目特定的技术选择与规则。

ESP32 入门项目，跟 B 站 Homepea《ESP32 超详细教程》主线，基于 Arduino 框架 + PlatformIO。

## 技术栈

- **硬件**：ESP32 DevKitC V4（WROOM-32）
- **框架**：Arduino + PlatformIO IDE（VSCode 插件）
- **后端**：C++（`src/main.cpp`）
- **前端**：HTML/CSS（`web/`）
- **构建**：Python 脚本（`tools/embed_web.py`）

## 项目结构

```
ESP32Demo/
├── web/                        前端工程（纯 HTML，VSCode 全套编辑）
│   └── index.html
├── tools/                      构建脚本（翻译桥）
│   └── embed_web.py            HTML → C++ 契约
├── src/
│   ├── main.cpp                后端控制逻辑
│   ├── credentials.h           Wi-Fi 密码（.gitignore）
│   ├── credentials.h.example   密码模板（入 git）
│   └── generated/              脚本生成（.gitignore）
├── platformio.ini
└── .gitignore
```

## 工作流

```bash
python tools/embed_web.py    # 改完 web/*.html 跑这个，重新生成契约
pio run -t upload            # 编译 + 烧录（或 VSCode 点 → 按钮）
```

---

## ⭐ 约定式提交（Conventional Commits）—— 强制规范

**本项目所有 git commit 必须遵循 [Conventional Commits](https://www.conventionalcommits.org/) 规范。**

### 提交格式

```
<type>(<scope>): <description>

[optional body]

[optional footer(s)]
```

### type 清单（必须用以下之一）

| type | 用途 | 示例 |
|------|------|------|
| `feat` | 新功能 | `feat: 添加 Wi-Fi 连接` |
| `fix` | bug 修复 | `fix: 修复 GPIO2 启动电平错误` |
| `docs` | 文档变更 | `docs: 写 ESP32 引脚学习笔记` |
| `style` | 格式化（不改逻辑） | `style: 格式化 main.cpp` |
| `refactor` | 重构（不改功能/不修 bug） | `refactor: HTML 拆到 web/` |
| `test` | 测试相关 | `test: 添加 GPIO 单元测试` |
| `chore` | 杂项（构建、依赖、配置） | `chore: 更新 platformio.ini` |
| `perf` | 性能优化 | `perf: 减少 loop 延迟` |
| `build` | 构建系统/依赖变更 | `build: 添加 ArduinoJson 库` |
| `ci` | CI 配置 | `ci: 配置 GitHub Actions` |
| `revert` | 回退某次提交 | `revert: feat: 添加 xxx` |

### 规则

1. **第一行**：`type: description`，≤ 72 字符
   - description 用**动词开头**（"添加"、"修复"、"重构"），**不加句号**
2. **scope 可选**：`feat(web): ...`、`fix(main): ...`（标注影响范围）
3. **body 可选**：解释"**为什么**这么做"（不是"做了什么"——diff 已经说明）
4. **破坏性变更**：footer 加 `BREAKING CHANGE: <说明>`，或 type 后加 `!`（如 `refactor!: ...`）
5. **footer 可选**：关联 issue（如 `Closes #12`）

### 示例

```
feat: 添加 ESP32 Wi-Fi + Web 服务器

后端 main.cpp 控制 GPIO2 LED；前端 web/index.html 独立编辑；
构建 embed_web.py 作为翻译桥；密码 credentials.h 隔离。

架构：关注点分离 + 组合优于继承 + 契约式设计
```

---

## 铁律

- **密码**（`credentials.h`）永不进 git
- **自动产物**（`src/generated/`）永不进 git
- **改前端只动 `web/`**，**改后端只动 `src/main.cpp`**（高内聚低耦合）
- **IDE 个人配置**（`.vscode/c_cpp_properties.json` 等）不进 git
- **改完 HTML 必须跑 `embed_web.py`** 重新生成契约，否则改动不生效
