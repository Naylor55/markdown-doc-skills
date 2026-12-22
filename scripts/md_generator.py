#!/usr/bin/env python3
"""Markdown 文档生成器核心脚本。

提供 MarkdownGenerator 类，支持链式调用，用于处理图片嵌入、
表格格式化、目录自动生成等确定性任务。
"""

import os
import base64
from pathlib import Path


class MarkdownGenerator:
    """流式 Markdown 文档构建器。

    用法:
        md = MarkdownGenerator()
        md.add_header("项目文档", 1)
        md.add_paragraph("项目简介")
        md.add_table(["方法", "说明"], [["getData()", "获取数据"]])
        md.save("output.md")
    """

    def __init__(self, config=None):
        self.config = config or {}
        self.content = []
        self.toc_entries = []

    # ── 标题 ──

    def add_header(self, text, level=1):
        """添加标题，H1~H2 自动记录锚点用于目录生成。"""
        anchor = text.lower().replace(' ', '-').replace('/', '-')
        self.content.append(f"\n{'#' * level} {text}\n")
        if level <= 2:
            self.toc_entries.append((level, text, anchor))
        return self

    # ── 段落与强调 ──

    def add_paragraph(self, text):
        """添加段落。"""
        self.content.append(f"\n{text}\n")
        return self

    @staticmethod
    def add_bold(text):
        return f"**{text}**"

    @staticmethod
    def add_italic(text):
        return f"*{text}*"

    @staticmethod
    def add_code_inline(code):
        return f"`{code}`"

    # ── 代码块 ──

    def add_code_block(self, code, language=''):
        """添加带语法高亮的代码块。"""
        self.content.append(f"\n```{language}\n{code}\n```\n")
        return self

    # ── 表格 ──

    def add_table(self, headers, rows, align=None):
        """添加格式化表格，支持左/中/右对齐。"""
        if align is None:
            align = ['left'] * len(headers)

        header_row = '| ' + ' | '.join(headers) + ' |'
        self.content.append(f"\n{header_row}")

        separators = []
        for a in align:
            if a == 'center':
                separators.append(':---:')
            elif a == 'right':
                separators.append('---:')
            else:
                separators.append('---')
        separator_row = '| ' + ' | '.join(separators) + ' |'
        self.content.append(separator_row)

        for row in rows:
            data_row = '| ' + ' | '.join(str(cell) for cell in row) + ' |'
            self.content.append(data_row)

        self.content.append('')
        return self

    # ── 图片 ──

    _MIME_MAP = {
        '.png': 'image/png',
        '.jpg': 'image/jpeg',
        '.jpeg': 'image/jpeg',
        '.gif': 'image/gif',
        '.svg': 'image/svg+xml',
        '.webp': 'image/webp',
    }

    def add_image(self, image_path, alt_text='', width=None, embed=False):
        """添加图片。

        embed=False: 使用文件引用
        embed=True:  Base64 内嵌（适合小图，单文件分发）
        """
        if embed and os.path.exists(image_path):
            with open(image_path, 'rb') as f:
                img_data = base64.b64encode(f.read()).decode()
            ext = Path(image_path).suffix.lower()
            mime = self._MIME_MAP.get(ext, 'image/png')
            if width:
                self.content.append(
                    f'\n<img src="data:{mime};base64,{img_data}" '
                    f'alt="{alt_text}" width="{width}">\n'
                )
            else:
                self.content.append(
                    f'\n![{alt_text}](data:{mime};base64,{img_data})\n'
                )
        else:
            if width:
                self.content.append(
                    f'\n<img src="{image_path}" alt="{alt_text}" '
                    f'width="{width}">\n'
                )
            else:
                self.content.append(f'\n![{alt_text}]({image_path})\n')
        return self

    def add_image_centered(self, image_path, alt_text='', width='80%', embed=False):
        """添加居中图片（HTML 方式）。"""
        if embed and os.path.exists(image_path):
            with open(image_path, 'rb') as f:
                img_data = base64.b64encode(f.read()).decode()
            ext = Path(image_path).suffix.lower()
            mime = self._MIME_MAP.get(ext, 'image/png')
            src = f"data:{mime};base64,{img_data}"
        else:
            src = image_path

        self.content.append(
            f'\n<div align="center">\n  '
            f'<img src="{src}" alt="{alt_text}" width="{width}">\n'
            f'</div>\n'
        )
        return self

    # ── Mermaid 图表 ──

    def add_mermaid(self, diagram_type, content):
        """添加 Mermaid 图表。"""
        self.content.append(f'\n```mermaid\n{diagram_type}\n{content}\n```\n')
        return self

    # ── 数学公式 ──

    def add_math(self, formula, block=False):
        """添加 LaTeX 数学公式。"""
        if block:
            self.content.append(f'\n$$\n{formula}\n$$\n')
        else:
            return f"${formula}$"
        return self

    # ── 列表 ──

    def add_list(self, items, ordered=False):
        """添加列表。"""
        self.content.append('')
        for i, item in enumerate(items):
            if ordered:
                self.content.append(f"{i + 1}. {item}")
            else:
                self.content.append(f"- {item}")
        self.content.append('')
        return self

    def add_task_list(self, items):
        """添加任务列表。

        items: [(任务文本, 是否完成), ...]
        """
        self.content.append('')
        for item, checked in items:
            mark = 'x' if checked else ' '
            self.content.append(f"- [{mark}] {item}")
        self.content.append('')
        return self

    # ── 引用、分隔线、折叠 ──

    def add_blockquote(self, text):
        """添加引用块。"""
        lines = text.split('\n')
        quoted = '\n'.join(f"> {line}" for line in lines)
        self.content.append(f"\n{quoted}\n")
        return self

    def add_horizontal_rule(self):
        """添加分隔线。"""
        self.content.append("\n---\n")
        return self

    def add_details(self, summary, content):
        """添加可折叠区块。"""
        self.content.append(
            f"\n<details>\n<summary>{summary}</summary>\n\n"
            f"{content}\n\n</details>\n"
        )
        return self

    # ── 徽章 ──

    @staticmethod
    def add_badge(text, color='blue'):
        """生成 GitHub 风格徽章。"""
        return (
            f"![{text}]"
            f"(https://img.shields.io/badge/-{text.replace(' ', '_')}-{color})"
        )

    # ── 目录 ──

    def generate_toc(self):
        """生成目录。"""
        toc = "\n## 目录\n\n"
        for level, text, anchor in self.toc_entries:
            indent = "  " * (level - 1)
            toc += f"{indent}- [{text}](#{anchor})\n"
        return toc

    # ── 渲染与保存 ──

    def render(self, include_toc=True):
        """拼装最终 Markdown。"""
        result = ""
        if include_toc and len(self.toc_entries) > 2:
            result += self.generate_toc()
            result += "\n---\n"
        result += '\n'.join(self.content)
        return result

    def save(self, output_path, include_toc=True):
        """保存到文件。"""
        content = self.render(include_toc)
        os.makedirs(os.path.dirname(output_path) or '.', exist_ok=True)
        with open(output_path, 'w', encoding='utf-8') as f:
            f.write(content)
        return output_path


# ── CLI 入口 ──

if __name__ == '__main__':
    md = MarkdownGenerator()
    md.add_header("示例文档", 1)
    md.add_paragraph("这是一个由 MarkdownGenerator 生成的示例文档。")
    md.add_header("功能列表", 2)
    md.add_list([
        "全语法 Markdown 支持",
        "图片智能嵌入（Base64 / 文件引用）",
        "Mermaid 图表与 LaTeX 公式",
        "自动目录生成",
    ])
    md.add_header("API 表格", 2)
    md.add_table(
        ["方法", "说明", "参数"],
        [
            ["getData()", "获取数据", "id: string"],
            ["setData()", "更新数据", "id, value"],
        ],
    )
    md.add_header("架构图", 2)
    md.add_mermaid('graph TD', '''
    A[客户端] --> B[服务端]
    B --> C[数据库]
    B --> D[缓存]
    ''')
    output = md.save("sample-output.md")
    print(f"Markdown 文档已生成：{output}")
