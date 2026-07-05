#!/usr/bin/env python3
"""
================================================================
构建时代码生成：把 web/*.html 打包成 src/generated/*.h
================================================================
扮演的角色（"翻译桥" + "契约维护者"）：

  前端工程 (web/)             后端工程 (src/main.cpp)
  纯 HTML/CSS                C++ 控制逻辑
  VSCode 全套前端体验         PlatformIO 嵌入式工具链
       │                              │
       └────────┐    ┌────────────────┘
                ▼    ▼
           本脚本（翻译桥）
                │
                ▼
       src/generated/*.h
       （契约：const char INDEX_HTML[]）
                │
                ▼
       main.cpp #include 契约

体现的原则：
  - 关注点分离（SoC）：前端 / 后端 / 构建脚本各管各的
  - 组合优于继承：两端通过契约组合，互不包含
  - 为变化设计（MVP）：web/ 加文件 → 脚本自动扫 → 多个 .h

用法：
  python tools/embed_web.py        # 改完 web/*.html 跑一次
  然后 pio run -t upload          # PlatformIO 编译+烧录
================================================================
"""
from pathlib import Path

# 项目根目录（本脚本在 tools/，根是上一级）
ROOT = Path(__file__).resolve().parent.parent
WEB_DIR = ROOT / "web"
OUT_DIR = ROOT / "src" / "generated"

# 确保输出目录存在
OUT_DIR.mkdir(parents=True, exist_ok=True)

# 扫描 web/ 下所有 .html，逐个生成对应的 .h
html_files = list(WEB_DIR.glob("*.html"))
if not html_files:
    print("[embed] 警告：web/ 下没有 .html 文件")
    raise SystemExit(1)

for html_file in html_files:
    # index.html → 变量名 INDEX_HTML
    var_name = html_file.stem.upper() + "_HTML"
    content = html_file.read_text(encoding="utf-8")

    # 用 RAW 字符串 R"HTMLDELIM(...)HTMLDELIM"
    # 分隔符 HTMLDELIM 在 HTML 内容里几乎不会出现，避免冲突
    cpp = f'''#pragma once
// ============================================================
// 自动生成，请勿手改！
// 修改 web/{html_file.name} 后重跑 tools/embed_web.py
// 这是前后端的契约：const char {var_name}[]
// ============================================================
const char {var_name}[] = R"HTMLDELIM(
{content}
)HTMLDELIM";
'''

    out_path = OUT_DIR / f"{var_name.lower()}.h"  # 文件名跟变量名对齐：INDEX_HTML → index_html.h
    out_path.write_text(cpp, encoding="utf-8")
    print(f"[embed] web/{html_file.name}  ->  src/generated/{out_path.name}  ({len(content)} 字节)")

print(f"[embed] 完成，{len(html_files)} 个文件已生成到 src/generated/")
