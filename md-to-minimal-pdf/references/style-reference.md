# 样式参数参考手册

本文件详细说明 `template.html` 中的 CSS 样式参数，供自定义排版时查阅。

## 目录

- [页面基础](#页面基础)
- [封面](#封面)
- [目录](#目录)
- [正文排版](#正文排版)
- [代码块](#代码块)
- [三线表](#三线表)
- [参考文献](#参考文献)
- [常见问题](#常见问题)

---

## 页面基础

### @page 边距

```css
@page {
    margin: 2.0cm 1.8cm 2.5cm 1.8cm;  /* 上 右 下 左 */
}
```

| 参数 | 值 | 说明 |
|------|-----|------|
| 上边距 | 2.0cm | 页眉线与内容距离 = 上边距 - 页眉 padding-bottom |
| 右边距 | 1.8cm | 控制右侧可用宽度 |
| 下边距 | 2.5cm | 页脚线与内容距离 |
| 左边距 | 1.8cm | 控制左侧可用宽度 |

**调整建议**：
- 内容过多需要压缩 → 减小为 `1.8cm 1.5cm 2.2cm 1.5cm`
- 需要更宽松的排版 → 增大为 `2.5cm 2.2cm 3.0cm 2.2cm`

### 页眉

```css
@top-left {
    content: string(doctitle);    /* 自动显示当前 h2 章节标题 */
    font-size: 8pt;
    color: #666;
    letter-spacing: 0.08em;
    border-bottom: 0.5pt solid #bbb;  /* 页眉底线 */
    padding-bottom: 2mm;
    margin-bottom: 4mm;
}
```

| 参数 | 默认值 | 调整效果 |
|------|--------|----------|
| font-size | 8pt | 增大使页眉更显眼，减小更低调 |
| color | #666 | 改为 #999 更淡，#333 更深 |
| border-bottom | 0.5pt solid #bbb | 线粗细和颜色 |
| padding-bottom | 2mm | 文字与线的间距 |

### 页脚

```css
@bottom-center {
    content: counter(page);       /* 页码 */
    font-size: 9pt;
    border-top: 0.3pt solid #ccc; /* 页脚顶线 */
    padding-top: 2mm;
    margin-top: 8mm;
}
@bottom-left, @bottom-right {
    border-top: 0.3pt solid #ccc; /* 左右装饰线 */
    width: 32%;                    /* 线长度 */
}
```

### 页眉/页脚隐藏规则

| 页面类型 | CSS 规则 | 说明 |
|----------|----------|------|
| 封面 | `@page cover { ... }` | 全隐藏 |
| 目录 | `@page toc { ... }` | 全隐藏 |
| 正文 | 默认 `@page` | 显示页眉+页脚 |

---

## 封面

### 整体尺寸

```css
.cover {
    width: 210mm;           /* A4 宽度，不要改 */
    height: 297mm;          /* A4 高度，不要改 */
    background: #fafafa;    /* 背景色 */
}
```

### 关键参数

| 元素 | 选择器 | 参数 | 默认值 | 说明 |
|------|--------|------|--------|------|
| 顶部黑条 | `.cover::before` | height | 6mm | 封面顶部装饰条厚度 |
| 副标题线 | `.cover::after` | top | 52mm | 水平线距顶部距离 |
| 右侧竖条 | `.cover-bar` | width | 8mm | 竖条宽度 |
| 右侧竖条 | `.cover-bar` | height | 120mm | 竖条长度 |
| 右侧竖条 | `.cover-bar` | top | 80mm | 竖条距顶部距离 |
| 主标题 | `.cover-title` | font-size | 32pt | 主标题字号 |
| 副标题 | `.cover-subtitle` | font-size | 13pt | 副标题字号 |
| 标签 | `.cover-label` | letter-spacing | 0.3em | 标签字间距 |

### 修改封面颜色主题

默认黑灰配色，修改为其他主色调的步骤：

1. 修改所有 `#1a1a1a` → 目标色（如 `#1e3a5f` 藏青）
2. 修改 `#444`、`#666` → 对应浅色调
3. 背景 `#fafafa` 可保持或微调

### 删除右侧竖条装饰

```css
/* 方法一：删除 HTML 中的 <div class="cover-bar"></div> */
/* 方法二：CSS 隐藏 */
.cover-bar { display: none; }
```

---

## 目录

### 参数

| 元素 | 参数 | 默认值 | 说明 |
|------|------|--------|------|
| 标题 | font-size | 22pt | "目 录" 大字 |
| 副标题 | letter-spacing | 0.1em | "Contents" 字间距 |
| 分隔线 | height | 0.5pt | 标题下方横线粗细 |
| Part 标签 | letter-spacing | 0.2em | 如 "Part I" 字间距 |
| 条目 | padding | 2.5mm 0 | 条目上下间距 |
| 条目边框 | border-bottom | 0.3pt dotted #ddd | 条目间虚线 |
| 章节号 | font-size | 11pt | 如 "第一章" |
| 英文标题 | font-size | 8pt | 英文副标题字号 |

---

## 正文排版

### 基础参数

```css
.content {
    font-family: "Noto Serif SC", "Songti SC", serif;  /* 正文字体 */
    font-size: 10pt;        /* 正文字号 */
    line-height: 1.7;       /* 行高 */
    color: #333;            /* 正文颜色 */
    text-align: justify;    /* 两端对齐 */
    text-align-last: left;  /* 末行左对齐 */
}
```

### 标题层级

| 层级 | 选择器 | font-size | font-weight | 说明 |
|------|--------|-----------|-------------|------|
| h1 | `h1` | 22pt | 700 | 文档标题，自动分页 |
| h2 | `h2` | 15pt | 700 | 章节标题，带页眉更新 |
| h3 | `h3` | 12pt | 600 | 小节标题 |
| h4 | `h4` | 10.5pt | 600 | 子小节 |

**标题颜色统一为 `#1a1a1a`（h1/h2）或 `#222`/`#333`（h3/h4）**

### 段落

```css
p {
    margin-bottom: 1mm;     /* 段间距 */
    text-indent: 2em;       /* 首行缩进两字符 */
}
```

**取消首行缩进**（用于标题下方、列表项内）：
```css
p.no-indent { text-indent: 0; }
```

### 引用块

```css
blockquote {
    margin: 1.5mm 0 1.5mm 4mm;    /* 左侧缩进 4mm */
    padding: 1mm 0 1mm 2.5mm;      /* 内边距 */
    border-left: 1.5pt solid #1a1a1a;  /* 左边框 */
    font-size: 9pt;                /* 比正文小一号 */
}
```

---

## 代码块

```css
pre {
    background: #f5f5f5;          /* 背景色 */
    border: 0.5pt solid #e0e0e0;  /* 边框 */
    border-left: 1.5pt solid #555; /* 左侧粗线 */
    padding: 1mm 2mm;              /* 内边距 */
    font-size: 7.5pt;              /* 代码字号 */
    line-height: 1.2;              /* 代码行高 */
    page-break-inside: auto;       /* 允许跨页 */
    max-width: 100%;               /* 防溢出 */
}
```

| 参数 | 默认值 | 调整建议 |
|------|--------|----------|
| font-size | 7.5pt | 代码过多可减至 7pt，需要可读性增至 8pt |
| line-height | 1.2 | 代码密集保持 1.2，需要宽松改为 1.35 |
| padding | 1mm 2mm | 可压缩至 0.8mm 1.5mm 节省空间 |
| page-break-inside | auto | **必须 auto**，avoid 会导致大量空白页 |

---

## 三线表

```css
table {
    width: 100%;
    border-collapse: collapse;
    margin: 2mm 0;
    font-size: 9pt;
    line-height: 1.35;
    page-break-inside: avoid;   /* 表格不跨页 */
}
```

| 参数 | 默认值 | 说明 |
|------|--------|------|
| font-size | 9pt | 表格字号，可略小于正文 |
| line-height | 1.35 | 行高，确保多行单元格可读 |
| page-break-inside | avoid | **必须 avoid**，保持表格完整 |

### 线型规则

| 位置 | 粗细 | 颜色 | CSS |
|------|------|------|-----|
| 表头顶线 | 1.5pt | #333 | `thead tr { border-top }` |
| 表头底线 | 0.8pt | #333 | `thead tr { border-bottom }` |
| 行分隔线 | 0.3pt | #ddd | `td { border-bottom }` |
| 表格底线 | 1.5pt | #333 | `tbody tr:last-child { border-bottom }` |

---

## 参考文献

```css
.references {
    page-break-before: always;     /* 新开一页 */
    font-size: 9pt;                 /* 比正文小一号 */
    line-height: 1.7;
    padding-top: 15mm;              /* 顶部留白 */
}
.references p {
    text-indent: 0;                 /* 不缩进 */
    padding-left: 2em;              /* 悬挂缩进 */
    text-indent: -2em;              /* 反向缩进实现悬挂效果 */
}
```

---

## 常见问题

### 出现空白页

**原因**：`page-break-inside: avoid` 用于大容器，或连续的 `page-break-before: always`。

**解决**：
1. 检查 `.chapter-opener` 前的元素是否也有分页属性
2. 确保 `pre { page-break-inside: auto; }`
3. 确保大容器没有 `page-break-inside: avoid`

### 页眉显示 "undefined"

**原因**：Paged.js 在第一个 h2 出现前页眉内容未定义。

**解决**：确认 CSS 中有：
```css
body { string-set: doctitle ""; }
h2 { string-set: doctitle content(); }
```

### 代码块溢出页面

**解决**：
```css
pre {
    max-width: 100%;
    white-space: pre-wrap;      /* 自动换行 */
    word-wrap: break-word;      /* 长单词断开 */
    overflow-x: hidden;         /* 隐藏横向溢出 */
}
```

### 封面有白边

**检查清单**：
1. `body { margin: 0; padding: 0; }` 已设置
2. `@page cover { margin: 0; }` 已设置
3. `.cover { margin: 0; }` 已设置

### 字体不显示

模板使用 Google Fonts（Noto Serif SC / Noto Sans SC）。如果生成环境无网络：
1. 下载字体文件放入 assets/
2. 改用 `@font-face` 引入本地字体
3. 或改为系统字体：`"SimSun", "STSong", serif`
