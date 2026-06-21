#!/usr/bin/env python3
"""Convert BM Pilates launch plan markdown to properly formatted docx."""

import re
import json
from docx import Document
from docx.shared import Inches, Pt, Cm, RGBColor
from docx.enum.text import WD_ALIGN_PARAGRAPH
from docx.enum.table import WD_TABLE_ALIGNMENT
from docx.oxml.ns import qn, nsdecls
from docx.oxml import parse_xml
import os

INPUT_PATH = os.path.join(os.path.dirname(os.path.dirname(__file__)), 
                           "docs", "网站上线全景规划-老板版.md")
OUTPUT_PATH = os.path.join(os.path.dirname(os.path.dirname(__file__)),
                           "archive", "网站上线全景规划-老板版.docx")

def read_markdown(path):
    with open(path, 'r', encoding='utf-8') as f:
        return f.read()

def set_cell_shading(cell, color):
    """Set cell background color."""
    shading_elm = parse_xml(f'<w:shd {nsdecls("w")} w:fill="{color}"/>')
    cell._tc.get_or_add_tcPr().append(shading_elm)

def add_styled_paragraph(doc, text, style=None, bold=False, font_size=None, 
                         alignment=None, space_after=None, space_before=None,
                         color=None, font_name=None):
    """Add a paragraph with specified styling."""
    p = doc.add_paragraph(style=style) if style else doc.add_paragraph()
    
    # Clear default run and add new one
    if p.runs:
        run = p.runs[0]
        run.text = text
    else:
        run = p.add_run(text)
    
    if bold:
        run.bold = True
    if font_size:
        run.font.size = Pt(font_size)
    if color:
        run.font.color.rgb = RGBColor(*color)
    if font_name:
        run.font.name = font_name
        run._element.rPr.rFonts.set(qn('w:eastAsia'), font_name)
    
    if alignment is not None:
        p.alignment = alignment
    if space_after is not None:
        p.paragraph_format.space_after = Pt(space_after)
    if space_before is not None:
        p.paragraph_format.space_before = Pt(space_before)
    
    return p

def add_table_from_markdown(doc, lines, has_header=True):
    """Parse markdown table lines and create a formatted Word table."""
    # Parse rows
    rows = []
    separator_idx = None
    
    for i, line in enumerate(lines):
        if '|' not in line:
            continue
        cells = [c.strip() for c in line.split('|')]
        # Remove first and last empty elements from split
        if cells and cells[0] == '':
            cells = cells[1:]
        if cells and cells[-1] == '':
            cells = cells[:-1]
        
        # Check if this is a separator row (|---|---|)
        if all(re.match(r'^:?-{3,}:?$', c.strip()) for c in cells if c.strip()):
            separator_idx = i
            continue
        
        if cells:
            rows.append(cells)
    
    if not rows:
        return
    
    # Remove separator row from data if found
    data_rows = [r for i, r in enumerate(rows) if separator_idx is None or i != separator_idx]
    
    ncols = max(len(r) for r in data_rows)
    nrows = len(data_rows)
    
    table = doc.add_table(rows=nrows, cols=ncols)
    table.style = 'Table Grid'
    table.alignment = WD_TABLE_ALIGNMENT.CENTER
    
    # Set column widths
    for row in table.rows:
        for cell in row.cells:
            for paragraph in cell.paragraphs:
                paragraph.paragraph_format.space_before = Pt(2)
                paragraph.paragraph_format.space_after = Pt(2)
    
    # Fill data
    for i, row_data in enumerate(data_rows):
        for j, cell_text in enumerate(row_data):
            if j < ncols:
                cell = table.cell(i, j)
                cell.text = ''
                p = cell.paragraphs[0]
                
                # Clean markdown bold markers
                clean_text = re.sub(r'\*\*(.+?)\*\*', r'\1', cell_text)
                has_bold = bool(re.search(r'\*\*(.+?)\*\*', cell_text))
                
                run = p.add_run(clean_text)
                run.font.size = Pt(10)
                run.font.name = '微软雅黑'
                run._element.rPr.rFonts.set(qn('w:eastAsia'), '微软雅黑')
                
                if has_bold:
                    run.bold = True
                
                # Header row styling
                if has_header and i == 0:
                    run.bold = True
                    run.font.size = Pt(10)
                    set_cell_shading(cell, "1B3A28")
                    run.font.color.rgb = RGBColor(255, 255, 255)
                    p.alignment = WD_ALIGN_PARAGRAPH.CENTER
                else:
                    # Center alignment for certain columns
                    if j > 0:
                        set_cell_shading(cell, "F5F3EE")
    
    doc.add_paragraph()  # Space after table
    return table

def clean_markdown_for_paragraph(text):
    """Remove markdown formatting for plain paragraph text."""
    # Bold
    text = re.sub(r'\*\*(.+?)\*\*', r'\1', text)
    # Inline code
    text = re.sub(r'`([^`]+)`', r'\1', text)
    # Links
    text = re.sub(r'\[([^\]]+)\]\([^\)]+\)', r'\1', text)
    return text

def build_docx(md_content):
    doc = Document()
    
    # Set default font
    style = doc.styles['Normal']
    font = style.font
    font.name = '微软雅黑'
    font.size = Pt(11)
    style.element.rPr.rFonts.set(qn('w:eastAsia'), '微软雅黑')
    
    # Set narrow margins
    for section in doc.sections:
        section.top_margin = Cm(2)
        section.bottom_margin = Cm(2)
        section.left_margin = Cm(2.5)
        section.right_margin = Cm(2.5)
    
    lines = md_content.split('\n')
    i = 0
    in_table = False
    table_lines = []
    in_code_block = False
    
    while i < len(lines):
        line = lines[i]
        stripped = line.strip()
        
        # Skip empty lines
        if not stripped:
            i += 1
            continue
        
        # Horizontal rule
        if stripped == '---':
            p = doc.add_paragraph()
            p.paragraph_format.space_before = Pt(6)
            p.paragraph_format.space_after = Pt(6)
            # Add bottom border as horizontal rule
            pPr = p._p.get_or_add_pPr()
            pBdr = parse_xml(
                f'<w:pBdr {nsdecls("w")}>'
                f'<w:bottom w:val="single" w:sz="6" w:space="1" w:color="1B3A28"/>'
                f'</w:pBdr>'
            )
            pPr.append(pBdr)
            i += 1
            continue
        
        # Code block start/end
        if stripped.startswith('```'):
            in_code_block = not in_code_block
            i += 1
            continue
        
        # Skip content inside code blocks (ASCII diagrams)
        if in_code_block:
            i += 1
            continue
        
        # H1
        if stripped.startswith('# ') and not stripped.startswith('## '):
            text = stripped[2:].strip()
            text = re.sub(r'\*\*(.+?)\*\*', r'\1', text)
            text = re.sub(r'[✅🏗️💻🚀]', '', text).strip()
            add_styled_paragraph(doc, text, bold=True, font_size=20,
                               space_after=8, space_before=16,
                               color=(0x1B, 0x3A, 0x28))
            i += 1
            continue
        
        # H2
        if stripped.startswith('## '):
            text = stripped[3:].strip()
            text = re.sub(r'\*\*(.+?)\*\*', r'\1', text)
            add_styled_paragraph(doc, text, bold=True, font_size=15,
                               space_after=6, space_before=12,
                               color=(0x1B, 0x3A, 0x28))
            i += 1
            continue
        
        # H3
        if stripped.startswith('### '):
            text = stripped[4:].strip()
            text = re.sub(r'\*\*(.+?)\*\*', r'\1', text)
            # Remove emoji from heading
            text = re.sub(r'[🧑‍💼👨‍💻👩‍🏫]', '', text).strip()
            add_styled_paragraph(doc, text, bold=True, font_size=12,
                               space_after=4, space_before=10,
                               color=(0x2D, 0x5E, 0x3A))
            i += 1
            continue
        
        # Block quote
        if stripped.startswith('> '):
            text = stripped[2:].strip()
            text = re.sub(r'\*\*(.+?)\*\*', r'\1', text)
            p = add_styled_paragraph(doc, text, font_size=10,
                                   space_after=4, space_before=2,
                                   color=(0x66, 0x66, 0x66))
            p.paragraph_format.left_indent = Cm(1)
            # Add left border
            pPr = p._p.get_or_add_pPr()
            pBdr = parse_xml(
                f'<w:pBdr {nsdecls("w")}>'
                f'<w:left w:val="single" w:sz="12" w:space="8" w:color="9BCE76"/>'
                f'</w:pBdr>'
            )
            pPr.append(pBdr)
            i += 1
            continue
        
        # Bullet list
        if stripped.startswith('- ') or stripped.startswith('* '):
            text = stripped[2:].strip()
            text = clean_markdown_for_paragraph(text)
            p = doc.add_paragraph(text, style='List Bullet')
            # Style the bullet paragraph
            for run in p.runs:
                run.font.size = Pt(10)
                run.font.name = '微软雅黑'
            i += 1
            continue
        
        # Numbered list
        if re.match(r'^\d+\.\s', stripped):
            text = re.sub(r'^\d+\.\s', '', stripped)
            text = clean_markdown_for_paragraph(text)
            p = doc.add_paragraph(text, style='List Number')
            for run in p.runs:
                run.font.size = Pt(10)
                run.font.name = '微软雅黑'
            i += 1
            continue
        
        # Markdown table
        if '|' in stripped and (i + 1 < len(lines) and '|---' in lines[i + 1]):
            table_lines = []
            while i < len(lines) and '|' in lines[i]:
                table_lines.append(lines[i])
                i += 1
            # Skip trailing separator
            add_table_from_markdown(doc, table_lines)
            continue
        
        # Checkbox items (□)
        if stripped.startswith('□ '):
            text = stripped[2:].strip()
            text = clean_markdown_for_paragraph(text)
            p = doc.add_paragraph()
            run = p.add_run('☐ ' + text)
            run.font.size = Pt(10)
            run.font.name = '微软雅黑'
            run._element.rPr.rFonts.set(qn('w:eastAsia'), '微软雅黑')
            p.paragraph_format.space_after = Pt(2)
            p.paragraph_format.left_indent = Cm(0.5)
            i += 1
            continue
        
        # Plain text paragraph
        if stripped:
            text = clean_markdown_for_paragraph(stripped)
            # Handle links (👉)
            text = text.replace('👉 ', '🔗 ')
            add_styled_paragraph(doc, text, font_size=10, space_after=2)
        
        i += 1
    
    return doc

def main():
    md_content = read_markdown(INPUT_PATH)
    
    # Pre-process: replace ASCII box diagram with a text summary
    md_content = re.sub(
        r'```\n┌──[\s\S]*?```',
        '> 上线需完成 4 个阶段：域名+服务器+备案（老板，1天+2-4周等待）、网站开发（开发者，2-3周）、SEO部署（开发者，1天）、上线验证（开发者，48小时）。阶段1和2可以并行——买完域名当天开始写代码，备案等待期正好开发。',
        md_content
    )
    
    # Replace code block around checklist with plain text
    md_content = re.sub(r'```markdown\n', '', md_content)
    md_content = re.sub(r'\n```\n', '\n', md_content)
    
    doc = build_docx(md_content)
    
    os.makedirs(os.path.dirname(OUTPUT_PATH), exist_ok=True)
    doc.save(OUTPUT_PATH)
    print(f"✅ Saved to {OUTPUT_PATH}")
    print(f"   File size: {os.path.getsize(OUTPUT_PATH)} bytes")

if __name__ == '__main__':
    main()
