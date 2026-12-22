# Markdown 文档工坊（markdown-doc-skills）

专业 Markdown 文档生成技能，支持全语法覆盖、图片智能嵌入、Mermaid 图表、LaTeX 公式，中文优先输出，GitHub / GitLab / VS Code 兼容。

## 功能特性

- **全语法支持**：标题、强调、列表、任务列表、引用、分隔线、折叠区块
- **格式化表格**：支持左 / 中 / 右对齐
- **代码高亮**：100+ 语言语法高亮的代码块
- **数学公式**：LaTeX 行内 `$...$` 与块级 `$$...$$`
- **Mermaid 图表**：graph / flowchart / sequenceDiagram 等
- **图片处理**：小图（<100KB）Base64 内嵌，大图文件引用；支持居中 / 对齐 / 并排
- **自动目录**：H1~H2 自动生成锚点目录（章节 ≥ 3 时）
- **徽章**：GitHub 风格 shields.io 徽章
- **模板库**：README / 技术报告 / API 文档 / Wiki 4 套模板
- **中文优先**：默认输出中文文档

## 目录结构

```
markdown-doc-skills/
├── SKILL.md                        # 主指令：工作流 + 核心语法速查
├── scripts/
│   └── md_generator.py            # MarkdownGenerator 类：图片嵌入/表格/目录
└── references/
    ├── templates.md                # 文档模板库
    └── syntax-reference.md        # 完整语法参考
```

## 触发方式

在对话中说以下任意指令即可触发：

- `写Markdown文档` / `写md文档`（同时识别 markdown 和 md）
- `生成README`
- `写技术文档`
- `制作报告`
- `写Wiki`
- `markdown文档` / `md文档`

## 使用示例

```
帮我写一份 Spring Boot 项目的 README，包含项目简介、技术栈、
快速开始、API 文档和部署说明，需要有代码示例和表格。
```

```
生成一份 Markdown 格式的技术报告，标题是"性能优化报告"，
需要包含摘要、Mermaid 架构图、数据表格和 LaTeX 公式。
```

## Python 脚本用法

`scripts/md_generator.py` 提供 `MarkdownGenerator` 类，支持链式调用：

```python
from md_generator import MarkdownGenerator

md = MarkdownGenerator()
md.add_header("项目文档", 1)
md.add_paragraph("项目简介")
md.add_list(["特性一", "特性二", "特性三"])
md.add_table(["方法", "说明"], [["getData()", "获取数据"]])
md.add_code_block("npm install", "bash")
md.add_image("logo.png", embed=True)
md.save("output.md")
```

### 图片嵌入策略

| 模式 | 行为 | 适用场景 |
|------|------|----------|
| auto（默认） | <100KB 内嵌，≥100KB 引用 | 通用场景 |
| embed | 强制 Base64 内嵌 | 单文件分发 |
| reference | 强制文件引用 | 图片同目录管理 |

支持格式：PNG / JPG / JPEG / GIF / SVG / WebP



## 安装

支持 skill 的 Agent(Qoder、Claude Code 等)可以直接安装。把下面这段复制给它:

```
请从这个地址安装 markdown-doc-skills，并阅读 SKILL.md：
https://github.com/Naylor55/markdown-doc-skills

```

也可以手动放置:把整个目录放入 Agent 的 skills 目录(用户级或项目级),重启会话后生效。
