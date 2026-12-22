# Markdown 语法参考

## 目录

- [标题](#标题)
- [强调](#强调)
- [列表](#列表)
- [链接与图片](#链接与图片)
- [代码](#代码)
- [表格](#表格)
- [数学公式](#数学公式)
- [Mermaid 图表](#mermaid-图表)
- [折叠区块](#折叠区块)
- [引用与分隔线](#引用与分隔线)
- [徽章](#徽章)
- [任务列表](#任务列表)

---

## 标题

```markdown
# 一级标题
## 二级标题
### 三级标题
#### 四级标题
##### 五级标题
###### 六级标题
```

GitHub 自动为标题生成锚点，空格转连字符。H1~H2 用于目录生成。

## 强调

```markdown
**粗体**
*斜体*
***粗斜体***
~~删除线~~
`行内代码`
```

## 列表

```markdown
- 无序列表项
- 另一项

1. 有序列表项
2. 另一项

- [ ] 未完成任务
- [x] 已完成任务
```

嵌套列表用缩进（2 空格或 4 空格）。

## 链接与图片

```markdown
[链接文本](URL)
![图片描述](图片路径)
[参考链接][ref]

[ref]: URL "可选标题"
```

图片支持 Base64 内嵌：

```markdown
![图片](data:image/png;base64,iVBORw0KGg...)
```

## 代码

```markdown
`行内代码`

```python
# 代码块，支持语法高亮
def hello():
    print("你好")
```

支持的语言标识：python / javascript / bash / json / yaml / sql / java / go / rust 等 100+。

## 表格

```markdown
| 左对齐 | 居中 | 右对齐 |
|:-------|:----:|------:|
| A      | B    | C     |
| D      | E    | F     |
```

对齐方式：`:---` 左对齐（默认）、`:---:` 居中、`---:` 右对齐。

## 数学公式

行内公式：

```markdown
质能方程：$E = mc^2$
```

块级公式：

```markdown
$$
\sum_{i=1}^{n} x_i = \frac{n(n+1)}{2}
$$
```

## Mermaid 图表

```mermaid
graph LR
A[开始] --> B{条件判断}
B -- 是 --> C[执行操作]
B -- 否 --> D[跳过]
C --> E[结束]
D --> E
```

支持的图类型：graph / flowchart / sequenceDiagram / classDiagram / stateDiagram / gantt / pie 等。

## 折叠区块

```markdown
<details>
<summary>点击展开标题</summary>

隐藏内容

</details>
```

## 引用与分隔线

```markdown
> 引用文本
> 第二行

---

另一段内容
```

## 徽章

```markdown
[![版本](https://img.shields.io/badge/version-1.0.0-blue)]()
[![构建状态](https://img.shields.io/badge/build-passing-brightgreen)]()
```

## 任务列表

```markdown
- [x] 已完成项
- [ ] 未完成项
- [ ] 待办项
```

GitHub 渲染为可勾选复选框。

## 兼容性矩阵

| 功能 | GitHub | GitLab | VS Code |
|------|--------|--------|---------|
| 标题 | ✅ | ✅ | ✅ |
| 表格 | ✅ | ✅ | ✅ |
| 代码块 | ✅ | ✅ | ✅ |
| Mermaid | ✅ | ✅ | ✅ |
| LaTeX 公式 | ✅ | ✅ | ✅ |
| 任务列表 | ✅ | ✅ | ✅ |
| 折叠区块 | ✅ | ✅ | ✅ |
| Base64 图片 | ✅ | ✅ | ✅ |

> AI生成
