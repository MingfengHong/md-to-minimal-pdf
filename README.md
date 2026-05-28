# md-to-minimal-pdf

将 Markdown 技术教程转换为排版精美的 PDF 文档。基于 HTML + CSS + Paged.js 工作流，提供瑞士极简风格的封面、目录页、章节分页、三线表、代码块跨页、页眉页脚等完整排版系统。

![预览](assets/preview.png)

## 快速开始

```bash
# 安装依赖
pip install markdown
npm install -g playwright
npx playwright install chromium

# 转换
python md-to-minimal-pdf/scripts/md_to_pdf.py input.md output.pdf "作者" "2026年5月"
```

## Markdown 格式要求

```markdown
# 文档标题（显示在封面）

> 简短描述（封面副标题）

---

## 1. 第一章标题

正文内容...

### 1.1 小节

## 2. 第二章标题

## 参考资料
```

- 一级标题 `#` 仅用于文档主标题
- 二级标题 `##` 以 `数字.` 开头用于章节编号
- 代码块使用围栏式（```），表格使用标准 Markdown 语法
- 最后一个 `## 参考资料` 会自动应用参考文献样式

## 自定义排版

修改 `md-to-minimal-pdf/assets/template.html` 中的 CSS 参数，详细参考 `md-to-minimal-pdf/references/style-reference.md`。

## 依赖

- Python 3 + `markdown`
- Node.js + Playwright + Chromium
- pdf skill（`scripts/pdf.sh` 或 `scripts/html_to_pdf.js`）

设置 `PDF_SKILL_PATH` 环境变量指向 pdf skill 目录，或将其放在本 skill 同级目录下。

## 协议

本作品采用 [CC0 1.0 通用](LICENSE) 协议，放弃所有著作权和相关权利。
