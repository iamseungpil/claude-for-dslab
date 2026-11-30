#!/usr/bin/env python3
"""
HWPX Visual Verification via PDF Rendering

Parses HWPX XML structure and generates an approximate PDF rendering
using reportlab, allowing visual inspection of formatting without
requiring Hancom Office. This is especially useful for:
  - Detecting page overflow (content exceeding one page)
  - Verifying table cell content placement
  - Checking text completeness after XML edits
  - Validating signature areas, dates, and form fields

Limitations (by design - this is a verification aid, not a converter):
  - Fonts are approximated (NanumGothic fallback)
  - Special characters may not render in all fonts
  - Exact cell widths are proportional, not pixel-perfect
  - Layout cache (linesegarray) is ignored since the goal is to verify content

Usage:
    python verify_hwpx.py <unpacked_dir> [output.pdf]
    python verify_hwpx.py <file.hwpx> [output.pdf]  # auto-unpacks

Example:
    python verify_hwpx.py unpacked/ verification.pdf
"""

import argparse
import os
import sys
import re
import tempfile
import zipfile
import xml.etree.ElementTree as ET
from pathlib import Path

HWPUNIT_PER_INCH = 7200.0

def hu_to_pt(hu):
    """Convert HWPX units to PDF points (1 inch = 72 points)."""
    return hu / HWPUNIT_PER_INCH * 72

def ensure_reportlab():
    try:
        import reportlab
        return True
    except ImportError:
        os.system(f"{sys.executable} -m pip install reportlab --break-system-packages -q")
        return True

def ensure_korean_font():
    """Download Korean font if not available. Returns font path."""
    font_paths = [
        '/tmp/NanumGothic.ttf',
        '/usr/share/fonts/truetype/nanum/NanumGothic.ttf',
        os.path.expanduser('~/.local/share/fonts/NanumGothic.ttf'),
    ]
    for fp in font_paths:
        if os.path.exists(fp):
            return fp
    target = '/tmp/NanumGothic.ttf'
    import urllib.request
    url = "https://github.com/google/fonts/raw/main/ofl/nanumgothic/NanumGothic-Regular.ttf"
    try:
        urllib.request.urlretrieve(url, target)
        return target
    except Exception as e:
        print(f"Warning: Could not download font: {e}", file=sys.stderr)
        return None

def unpack_hwpx_temp(hwpx_path):
    tmp_dir = tempfile.mkdtemp(prefix='hwpx_verify_')
    with zipfile.ZipFile(hwpx_path, 'r') as zf:
        zf.extractall(tmp_dir)
    return tmp_dir

def parse_section_xml(section_path):
    """Parse section XML and extract structured content."""
    ns = {
        'hp': 'http://www.hancom.co.kr/hwpml/2011/paragraph',
        'hs': 'http://www.hancom.co.kr/hwpml/2011/section',
        'hc': 'http://www.hancom.co.kr/hwpml/2011/core',
    }
    tree = ET.parse(section_path)
    root = tree.getroot()

    page_pr = root.find('.//hp:pagePr', ns)
    page = {
        'width': int(page_pr.get('width', '59528')) if page_pr is not None else 59528,
        'height': int(page_pr.get('height', '84188')) if page_pr is not None else 84188,
    }
    margin_el = page_pr.find('hp:margin', ns) if page_pr is not None else None
    margin = {
        'left': int(margin_el.get('left', '8504')) if margin_el is not None else 8504,
        'right': int(margin_el.get('right', '8504')) if margin_el is not None else 8504,
        'top': int(margin_el.get('top', '5668')) if margin_el is not None else 5668,
        'bottom': int(margin_el.get('bottom', '4252')) if margin_el is not None else 4252,
    }

    pre_table_texts = []
    for p in root.findall('hp:p', ns):
        tbl = p.find('.//hp:tbl', ns)
        if tbl is not None:
            break
        for run in p.findall('hp:run', ns):
            t = run.find('hp:t', ns)
            if t is not None and t.text and t.text.strip():
                pre_table_texts.append(t.text.strip())

    tables = []
    for tbl in root.findall('.//hp:tbl', ns):
        tbl_sz = tbl.find('hp:sz', ns)
        table_info = {
            'width': int(tbl_sz.get('width', '0')) if tbl_sz is not None else 0,
            'height': int(tbl_sz.get('height', '0')) if tbl_sz is not None else 0,
            'rows': [],
        }
        for tr in tbl.findall('hp:tr', ns):
            row_cells = []
            for tc in tr.findall('hp:tc', ns):
                cell = _parse_cell(tc, ns)
                row_cells.append(cell)
            table_info['rows'].append(row_cells)
        tables.append(table_info)

    return {
        'page': page,
        'margin': margin,
        'pre_table_texts': pre_table_texts,
        'tables': tables,
    }

def _parse_cell(tc, ns):
    addr = tc.find('hp:cellAddr', ns)
    span = tc.find('hp:cellSpan', ns)
    sz = tc.find('hp:cellSz', ns)
    sub = tc.find('hp:subList', ns)
    cell = {
        'col': int(addr.get('colAddr', '0')) if addr is not None else 0,
        'row': int(addr.get('rowAddr', '0')) if addr is not None else 0,
        'colspan': int(span.get('colSpan', '1')) if span is not None else 1,
        'rowspan': int(span.get('rowSpan', '1')) if span is not None else 1,
        'width': int(sz.get('width', '0')) if sz is not None else 0,
        'height': int(sz.get('height', '0')) if sz is not None else 0,
        'valign': sub.get('vertAlign', 'CENTER') if sub is not None else 'CENTER',
        'paragraphs': [],
    }
    if sub is not None:
        for p in sub.findall('hp:p', ns):
            cell['paragraphs'].append(_extract_paragraph_text(p, ns))
    return cell

def _extract_paragraph_text(p_elem, ns):
    parts = []
    for run in p_elem.findall('hp:run', ns):
        t = run.find('hp:t', ns)
        if t is not None:
            if t.text:
                parts.append(t.text)
            for child in t:
                tag = child.tag.split('}')[-1] if '}' in child.tag else child.tag
                if tag == 'tab':
                    parts.append('    ')
                if child.tail:
                    parts.append(child.tail)
    return ''.join(parts).strip()

def generate_verification_pdf(parsed, output_path):
    """Generate a verification PDF from parsed HWPX data."""
    ensure_reportlab()
    from reportlab.lib.units import mm
    from reportlab.platypus import SimpleDocTemplate, Table, TableStyle, Paragraph, Spacer
    from reportlab.lib.styles import ParagraphStyle
    from reportlab.lib import colors
    from reportlab.pdfbase import pdfmetrics
    from reportlab.pdfbase.ttfonts import TTFont

    font_path = ensure_korean_font()
    font_name = 'NanumGothic'
    if font_path:
        try:
            pdfmetrics.registerFont(TTFont(font_name, font_path))
        except Exception:
            font_name = 'Helvetica'
    else:
        font_name = 'Helvetica'

    page = parsed['page']
    margin = parsed['margin']

    doc = SimpleDocTemplate(
        output_path,
        pagesize=(hu_to_pt(page['width']), hu_to_pt(page['height'])),
        leftMargin=hu_to_pt(margin['left']),
        rightMargin=hu_to_pt(margin['right']),
        topMargin=hu_to_pt(margin['top']),
        bottomMargin=hu_to_pt(margin['bottom']),
    )

    styles = {
        'pre': ParagraphStyle('pre', fontName=font_name, fontSize=8, leading=10, alignment=2),
        'title': ParagraphStyle('title', fontName=font_name, fontSize=13, leading=16, alignment=1),
        'label': ParagraphStyle('label', fontName=font_name, fontSize=9, leading=11, alignment=1),
        'value': ParagraphStyle('value', fontName=font_name, fontSize=9, leading=11),
        'content': ParagraphStyle('content', fontName=font_name, fontSize=8, leading=10),
        'sig': ParagraphStyle('sig', fontName=font_name, fontSize=9, leading=12),
        'small': ParagraphStyle('small', fontName=font_name, fontSize=7, leading=9),
    }

    elements = []

    for t in parsed['pre_table_texts']:
        elements.append(Paragraph(t.replace('<', '&lt;').replace('>', '&gt;'), styles['pre']))
    if parsed['pre_table_texts']:
        elements.append(Spacer(1, 3 * mm))

    for table_info in parsed['tables']:
        for row_cells in table_info['rows']:
            if not row_cells:
                continue
            first_cell = row_cells[0]
            if first_cell['colspan'] >= 8:
                _render_full_width_row(elements, first_cell, table_info, styles)
            else:
                _render_multi_cell_row(elements, row_cells, styles)

    doc.build(elements)
    return output_path

def _render_full_width_row(elements, cell, table_info, styles):
    from reportlab.lib.units import mm
    from reportlab.platypus import Table, TableStyle, Paragraph, Spacer
    from reportlab.lib import colors

    full_width = hu_to_pt(cell['width'])
    num_rows = len(table_info['rows'])

    if cell['row'] == 0:
        cell_text = '\n'.join(cell['paragraphs'])
        data = [[Paragraph(cell_text, styles['title'])]]
    elif cell['row'] >= num_rows - 1:
        sig_paras = []
        for pt in cell['paragraphs']:
            if pt:
                sig_paras.append(Paragraph(pt.replace('<', '&lt;').replace('>', '&gt;'), styles['sig']))
            else:
                sig_paras.append(Spacer(1, 1.5 * mm))
        data = [[sig_paras]]
    else:
        content_paras = []
        for pt in cell['paragraphs']:
            if not pt:
                content_paras.append(Spacer(1, 1.5 * mm))
            elif pt.startswith('[') and ']' in pt:
                content_paras.append(Paragraph(
                    f"<b>{pt.replace('<', '&lt;').replace('>', '&gt;')}</b>",
                    styles['content']))
            else:
                content_paras.append(Paragraph(
                    pt.replace('<', '&lt;').replace('>', '&gt;'),
                    styles['content']))
        data = [[content_paras]]

    tbl = Table(data, colWidths=[full_width])
    tbl.setStyle(TableStyle([
        ('GRID', (0, 0), (-1, -1), 0.5, colors.black),
        ('VALIGN', (0, 0), (-1, -1), 'TOP' if cell['valign'] == 'TOP' else 'MIDDLE'),
        ('TOPPADDING', (0, 0), (-1, -1), 3),
        ('BOTTOMPADDING', (0, 0), (-1, -1), 3),
        ('LEFTPADDING', (0, 0), (-1, -1), 4),
        ('RIGHTPADDING', (0, 0), (-1, -1), 4),
    ]))
    elements.append(tbl)

def _render_multi_cell_row(elements, row_cells, styles):
    from reportlab.platypus import Table, TableStyle, Paragraph
    from reportlab.lib import colors

    col_widths = [hu_to_pt(c['width']) for c in row_cells]
    row_data = []
    tbl_style = [
        ('GRID', (0, 0), (-1, -1), 0.5, colors.black),
        ('VALIGN', (0, 0), (-1, -1), 'MIDDLE'),
        ('TOPPADDING', (0, 0), (-1, -1), 3),
        ('BOTTOMPADDING', (0, 0), (-1, -1), 3),
    ]
    for i, c in enumerate(row_cells):
        text = '\n'.join(c['paragraphs'])
        is_label = (c['col'] == 0) or (c['col'] in [2, 3, 4, 5, 7] and len(text) <= 6)
        style = styles['label'] if is_label else styles['value']
        row_data.append(Paragraph(text.replace('<', '&lt;').replace('>', '&gt;'), style))
        if is_label:
            tbl_style.append(('BACKGROUND', (i, 0), (i, 0), colors.Color(0.93, 0.93, 0.93)))
            tbl_style.append(('ALIGN', (i, 0), (i, 0), 'CENTER'))

    tbl = Table([row_data], colWidths=col_widths)
    tbl.setStyle(TableStyle(tbl_style))
    elements.append(tbl)

def run_critic(parsed):
    """Analyze parsed HWPX data and report potential issues."""
    issues = []
    page = parsed['page']
    margin = parsed['margin']
    usable_height = page['height'] - margin['top'] - margin['bottom']

    for table_info in parsed['tables']:
        row_heights = {}
        for row_cells in table_info['rows']:
            for c in row_cells:
                if c['row'] not in row_heights:
                    row_heights[c['row']] = c['height']
                row_heights[c['row']] = max(row_heights[c['row']], c['height'])

        total_row_height = sum(row_heights.values())

        if total_row_height > usable_height:
            issues.append({
                'severity': 'CRITICAL',
                'type': 'PAGE_OVERFLOW',
                'message': f'Table row heights sum ({total_row_height}) exceeds usable page height ({usable_height}). Content will overflow.',
                'fix': f'Reduce content cell height. Max safe total: ~{int(usable_height * 0.95)}'
            })
        elif total_row_height > usable_height * 0.95:
            issues.append({
                'severity': 'WARNING',
                'type': 'TIGHT_FIT',
                'message': f'Table uses {total_row_height/usable_height*100:.0f}% of page height.',
                'fix': 'Consider reducing content cell height for safety margin.'
            })

        for row_cells in table_info['rows']:
            for c in row_cells:
                all_empty = all(not p for p in c['paragraphs'])
                if all_empty and c['row'] not in [0]:
                    issues.append({
                        'severity': 'WARNING',
                        'type': 'EMPTY_CELL',
                        'message': f'Cell at row={c["row"]}, col={c["col"]} appears empty.',
                        'fix': 'Fill in the cell content if this is a required field.'
                    })

        declared = table_info['height']
        if declared > 0 and abs(declared - total_row_height) > 5000:
            issues.append({
                'severity': 'WARNING',
                'type': 'HEIGHT_MISMATCH',
                'message': f'Table declared height ({declared}) differs from row total ({total_row_height}).',
                'fix': f'Update <hp:sz> height to approximately {total_row_height + 3000}'
            })

    return issues

def main():
    parser = argparse.ArgumentParser(
        description='Verify HWPX formatting by generating a PDF rendering',
        formatter_class=argparse.RawDescriptionHelpFormatter,
        epilog="""
Examples:
  python verify_hwpx.py unpacked_dir/ verification.pdf
  python verify_hwpx.py document.hwpx verification.pdf
  python verify_hwpx.py unpacked_dir/ --critic
        """
    )
    parser.add_argument('input', help='Unpacked HWPX directory or .hwpx file')
    parser.add_argument('output', nargs='?', default='verification.pdf',
                        help='Output PDF path (default: verification.pdf)')
    parser.add_argument('--critic', '-c', action='store_true',
                        help='Run critic analysis and print issues')
    parser.add_argument('--section', '-s', default='section0.xml',
                        help='Section XML filename (default: section0.xml)')

    args = parser.parse_args()
    input_path = Path(args.input)
    cleanup_tmp = False

    if input_path.is_file() and input_path.suffix.lower() == '.hwpx':
        input_path = Path(unpack_hwpx_temp(str(input_path)))
        cleanup_tmp = True

    section_path = input_path / 'Contents' / args.section
    if not section_path.exists():
        print(f"Error: Section file not found: {section_path}", file=sys.stderr)
        sys.exit(1)

    parsed = parse_section_xml(str(section_path))
    issues = run_critic(parsed)

    if args.critic or issues:
        print(f"\n=== CRITIC REPORT ({len(issues)} issues) ===")
        for issue in issues:
            print(f"  [{issue['severity']}] {issue['type']}: {issue['message']}")
            print(f"    Fix: {issue['fix']}")
        if not issues:
            print("  No issues found.")

    print(f"\nGenerating verification PDF...")
    output = generate_verification_pdf(parsed, args.output)
    print(f"Created: {output}")

    if cleanup_tmp:
        import shutil
        shutil.rmtree(str(input_path), ignore_errors=True)

    return 0 if not any(i['severity'] == 'CRITICAL' for i in issues) else 1

if __name__ == '__main__':
    sys.exit(main())
