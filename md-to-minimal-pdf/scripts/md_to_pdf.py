#!/usr/bin/env python3
"""
技术教程 Markdown → PDF 转换脚本
用法: python md_to_pdf.py input.md output.pdf [作者] [日期]

依赖:
    pip install markdown
    npm install -g playwright
    npx playwright install chromium

需要配套文件:
    ../assets/template.html - 样式模板
"""

import markdown
import re
import sys
import subprocess
import os


def skill_dir():
    """返回 skill 根目录（scripts/ 的上级目录）"""
    return os.path.dirname(os.path.dirname(os.path.abspath(__file__)))


def read_template():
    """读取 HTML 模板文件"""
    template_path = os.path.join(skill_dir(), 'assets', 'template.html')
    if not os.path.exists(template_path):
        print(f"错误: 找不到模板文件 {template_path}", file=sys.stderr)
        sys.exit(1)
    with open(template_path, 'r', encoding='utf-8') as f:
        return f.read()


def chinese_num(n):
    """整数转中文数字，如 1→一, 10→十, 23→二十三, 上限 99"""
    digits = ['零', '一', '二', '三', '四', '五', '六', '七', '八', '九']
    if n < 0 or n > 99:
        return str(n)
    if n <= 9:
        return digits[n]
    tens = n // 10
    ones = n % 10
    if tens == 1:
        return '十' + (digits[ones] if ones > 0 else '')
    else:
        return digits[tens] + '十' + (digits[ones] if ones > 0 else '')


def md_to_html(md_text):
    """将 Markdown 转换为 HTML，并应用章节包裹和参考文献样式"""

    # 1. Markdown → HTML
    md = markdown.Markdown(extensions=['tables', 'fenced_code', 'toc'])
    body = md.convert(md_text)

    # 2. 删除第一个 h1（文档标题，已在封面上显示）
    body = re.sub(
        r'^<h1 id="[^"]*">.*?</h1>\s*<blockquote>.*?</blockquote>\s*<hr\s*/?>',
        '',
        body,
        count=1,
        flags=re.DOTALL
    )
    if '<div class="chapter-opener">' not in body:
        body = re.sub(r'^<h1 id="[^"]*">.*?</h1>', '', body, count=1, flags=re.DOTALL)

    # 3. 为编号章节的 h2 包裹 chapter-opener
    def wrap_chapter(match):
        h2_id = match.group(1)
        h2_text = match.group(2)
        m = re.match(r'^(\d+)\.\s*(.*)', h2_text)
        if m:
            n = int(m.group(1))
            rest = m.group(2)
            return (
                f'<div class="chapter-opener">'
                f'<div class="chapter-num">第{chinese_num(n)}章</div>'
                f'<h2 id="{h2_id}">{rest}</h2>'
                f'</div>'
            )
        return match.group(0)

    body = re.sub(r'<h2 id="([^"]+)">(.*?)</h2>', wrap_chapter, body)

    # 4. 包裹参考文献 section
    body = re.sub(
        r'(<h2 id="[^"]*">参考资料.*?</h2>)',
        r'<div class="references">\1',
        body
    )
    # 确保 references div 正确闭合
    refs_marker = '<div class="references">'
    if refs_marker in body:
        refs_start = body.find(refs_marker)
        # 在 references 起始后的第一个 h2 没有对应的闭合 div 时需要补上
        remaining = body[refs_start + len(refs_marker):]
        if not remaining.strip().endswith('</div>'):
            body = body.rstrip() + '\n</div>'

    return body


def build_html(md_text, title="", author="", date=""):
    """将 Markdown 内容套入完整 HTML 模板"""

    template = read_template()
    body_html = md_to_html(md_text)

    # 从 Markdown 首个 h1 提取标题
    if not title:
        m = re.search(r'^#\s+(.+)$', md_text, re.MULTILINE)
        if m:
            title = m.group(1)

    # 占位符替换
    html = template.replace('{{BODY_CONTENT}}', body_html)
    html = html.replace('{{TITLE}}', title or '')
    html = html.replace('{{AUTHOR}}', author or '')
    html = html.replace('{{DATE}}', date or '')

    return html


def find_pdf_tool():
    """查找 PDF 生成工具，返回命令行列表或 None"""
    # 环境变量优先
    env_path = os.environ.get('PDF_SKILL_PATH')
    if env_path:
        pdf_sh = os.path.join(env_path, 'scripts', 'pdf.sh')
        if os.path.isfile(pdf_sh):
            return [pdf_sh]
        js = os.path.join(env_path, 'scripts', 'html_to_pdf.js')
        if os.path.isfile(js):
            return ['node', js]

    # 搜索常见路径
    candidates = [
        os.path.join(skill_dir(), '..', 'pdf'),
        os.path.join(os.path.dirname(skill_dir()), 'pdf'),
        '/app/.agents/skills/pdf',
    ]
    for base in candidates:
        pdf_sh = os.path.join(base, 'scripts', 'pdf.sh')
        if os.path.isfile(pdf_sh):
            return [pdf_sh]
        js = os.path.join(base, 'scripts', 'html_to_pdf.js')
        if os.path.isfile(js):
            return ['node', js]

    return None


def generate_pdf(html_path, output_path):
    """调用 Paged.js / pdf.sh 将 HTML 转为 PDF"""
    tool = find_pdf_tool()
    if tool is None:
        print("错误: 找不到 PDF 生成工具 (pdf.sh 或 html_to_pdf.js)", file=sys.stderr)
        print("请设置环境变量 PDF_SKILL_PATH 指向 pdf skill 所在目录", file=sys.stderr)
        print(f"已保存 HTML 文件: {html_path}", file=sys.stderr)
        return False

    cmd = tool + [html_path, '--output', output_path]
    try:
        result = subprocess.run(cmd, capture_output=True, text=True)
        print(result.stdout)
        if result.stderr:
            print(result.stderr, file=sys.stderr)
        return result.returncode == 0
    except FileNotFoundError:
        print(f"错误: 无法执行 {tool[0]}，请确认已安装对应依赖", file=sys.stderr)
        return False


def main():
    if len(sys.argv) < 3:
        print("用法: python md_to_pdf.py input.md output.pdf [作者] [日期]")
        print("示例: python md_to_pdf.py tutorial.md tutorial.pdf \"张三\" \"2026年5月\"")
        sys.exit(1)

    md_path = sys.argv[1]
    output_path = sys.argv[2]
    author = sys.argv[3] if len(sys.argv) > 3 else ""
    date = sys.argv[4] if len(sys.argv) > 4 else ""

    if not os.path.exists(md_path):
        print(f"错误: 找不到输入文件 {md_path}", file=sys.stderr)
        sys.exit(1)

    with open(md_path, 'r', encoding='utf-8') as f:
        md_text = f.read()

    print(f"读取: {md_path} ({len(md_text)} chars)")

    html = build_html(md_text, author=author, date=date)

    html_path = output_path.replace('.pdf', '.html')
    with open(html_path, 'w', encoding='utf-8') as f:
        f.write(html)
    print(f"生成 HTML: {html_path}")

    print("生成 PDF...")
    if generate_pdf(html_path, output_path):
        print(f"完成: {output_path}")
    else:
        print("PDF 生成失败", file=sys.stderr)
        print(f"HTML 文件已保存至: {html_path}", file=sys.stderr)
        sys.exit(1)


if __name__ == '__main__':
    main()
