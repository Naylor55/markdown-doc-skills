---
name: markdown-doc-skills
description: Professional Markdown document generator with full syntax support, image embedding, Mermaid diagrams, LaTeX math, and Chinese-first output. Use when creating README, technical docs, API docs, reports, Wiki pages, or any structured Markdown document. Triggers on "写Markdown文档", "写md文档", "生成README", "写技术文档", "制作报告", "写Wiki", "markdown文档", "md文档". Recognizes both "markdown" and "md" as triggers since md is the common abbreviation.
name_cn: Markdown 文档工坊
description_cn: 专业 Markdown 文档生成器，支持全语法、图片嵌入、Mermaid 图表、LaTeX 公式，中文优先输出，GitHub 兼容。
create_source: super-agent-skill-creator
---

# Markdown 文档工坊

专业 Markdown 文档生成技能，覆盖全语法、图片智能嵌入、Mermaid 图表、LaTeX 公式，默认中文输出，GitHub/GitLab/VS Code 兼容。

## 工作流程

### 1. 需求解析

收集以下信息（用户未指定时使用默认值）：

- 文档类型：README / API 文档 / 技术报告 / Wiki / 其他
- 文档标题与主要内容
- 图片需求：是否插入图片、图片路径
- 格式要求：GitHub 兼容（默认）
- 语言：中文（默认）/ 英文 / 双语
- 特殊需求：表格 / 代码高亮 / 数学公式 / Mermaid 图表

### 2. 内容构建

按以下顺序构建文档：

1. 标题与元信息（作者、日期、版本）
2. 目录（章节 ≥ 3 时自动生成）
3. 正文段落与列表
4. 表格、代码块、图片
5. Mermaid 图表 / LaTeX 公式
6. 折叠区块、引用、徽章

### 3. 落盘交付

- 输出 `.md` 文件，UTF-8 编码
- 图片处理：小图（<100KB）Base64 内嵌，大图文件引用
- 确保 GitHub 兼容渲染

## 核心语法速查

### 标题

```
# 一级标题
## 二级标题
### 三级标题
```

### 强调与列表

```
**粗体**  *斜体*  `行内代码`

- 无序列表项
1. 有序列表项
- [x] 已完成任务
- [ ] 未完成任务
```

### 链接与图片

```
[链接文本](URL)
![图片描述](图片路径)
```

### 代码块

```
```python
def hello():
    print("你好")
```
```

### 表格

```
| 左对齐 | 居中 | 右对齐 |
|:-------|:----:|------:|
| A      | B    | C     |
```

### 数学公式

```
行内公式：$E = mc^2$

块级公式：
$$
\sum_{i=1}^{n} x_i
$$
```

### Mermaid 图表

```
```mermaid
graph LR
A --> B --> C
```
```

### 折叠区块

```
<details>
<summary>点击展开</summary>

隐藏内容

</details>
```

详细语法参考见 [references/syntax-reference.md](references/syntax-reference.md)。
文档模板见 [references/templates.md](references/templates.md)。

## 图片处理

| 模式 | 行为 | 适用场景 |
|------|------|----------|
| auto（默认） | <100KB 内嵌，≥100KB 引用 | 通用场景 |
| embed | 强制 Base64 内嵌 | 单文件分发 |
| reference | 强制文件引用 | 图片同目录管理 |

支持格式：PNG / JPG / JPEG / GIF / SVG / WebP

## 脚本使用

核心生成脚本：`scripts/md_generator.py`

提供 `MarkdownGenerator` 类，支持链式调用，用于处理图片嵌入、表格格式化、目录生成等确定性任务：

```python
from md_generator import MarkdownGenerator

md = MarkdownGenerator()
md.add_header("项目文档", 1)
md.add_paragraph("项目简介")
md.add_table(["方法", "说明"], [["getData()", "获取数据"]])
md.add_code_block("npm install", "bash")
md.add_image("logo.png", embed=True)
md.save("output.md")
```

当任务涉及图片嵌入、批量表格格式化、目录自动生成等确定性操作时，优先使用脚本；复杂内容编排由 LLM 直接编写 Markdown。
