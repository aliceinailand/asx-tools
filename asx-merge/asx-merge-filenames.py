import csv
import io
import json
import os
from pathlib import Path
from xml.sax.saxutils import escape

from pypdf import PdfReader, PdfWriter
from reportlab.lib.styles import getSampleStyleSheet
from reportlab.pdfbase import pdfmetrics
from reportlab.pdfbase.ttfonts import TTFont
from reportlab.platypus import SimpleDocTemplate, Paragraph, Spacer


def enabled():
    return any(os.environ.get(k) == '1' for k in (
        'ASX_MERGE_FILENAME_TITLE', 'ASX_MERGE_FILENAME_TOC', 'ASX_MERGE_FILENAME_SUMMARY'))


def document(blocks):
    font = '/usr/share/fonts/truetype/dejavu/DejaVuSans.ttf'
    if Path(font).exists() and 'AsxMergeSans' not in pdfmetrics.getRegisteredFontNames():
        pdfmetrics.registerFont(TTFont('AsxMergeSans', font))
    styles = getSampleStyleSheet()
    for style in styles.byName.values():
        style.fontName = 'AsxMergeSans' if Path(font).exists() else 'Helvetica'
        style.wordWrap = 'CJK'
    stream = io.BytesIO()
    story = []
    for style, text in blocks:
        story.extend([Paragraph(escape(text), styles[style]), Spacer(1, 8)])
    SimpleDocTemplate(stream, pagesize=(612, 792), leftMargin=42,
                      rightMargin=42, topMargin=42, bottomMargin=42).build(story)
    stream.seek(0)
    return PdfReader(stream)


def decorate(pdf, spans, outdir=None):
    """Spans contain zero-based [start, end) source-page boundaries."""
    if not enabled():
        return
    pdf = Path(pdf)
    reader = PdfReader(str(pdf))
    title = os.environ.get('ASX_MERGE_FILENAME_TITLE') == '1'
    summary = os.environ.get('ASX_MERGE_FILENAME_SUMMARY') == '1'
    toc = summary or os.environ.get('ASX_MERGE_FILENAME_TOC') == '1'
    body = PdfWriter()
    entries = []
    cursor = 0
    for span in spans:
        start, end = span['start'], span['end']
        if not (cursor <= start <= end <= len(reader.pages)):
            raise ValueError('Invalid filename page map; refusing inaccurate TOC')
        for page in reader.pages[cursor:start]:
            body.add_page(page)
        cursor = end
        if start == end:
            continue
        path = Path(span['source'])
        if title:
            for page in document([('Title', path.name), ('BodyText', str(path)),
                                  ('BodyText', 'Source filename; original content follows.')]).pages:
                body.add_page(page)
        first = len(body.pages) + 1
        for page in reader.pages[start:end]:
            body.add_page(page)
        excerpt = ''
        if summary:
            for page in reader.pages[start:min(end, start + 3)]:
                excerpt = ' '.join((page.extract_text() or '').split())
                if excerpt:
                    break
            excerpt = ('Excerpt: ' + excerpt[:240] + ('…' if len(excerpt) > 240 else '')) if excerpt else 'No extractable text; image or scanned content.'
        entries.append(dict(source=str(path), filename=path.name, start=first,
                            end=len(body.pages), description=excerpt))
    for page in reader.pages[cursor:]:
        body.add_page(page)
    offset = 0
    front = None
    if toc and entries:
        for _ in range(20):
            blocks = [('Title', 'Filename table of contents'), ('BodyText',
                'Physical page numbers in this merged PDF. Text-reflow compression changes pagination; search the filename after reflow. Ranges cover retained source pages (including source packet sidecars in index mode).')]
            for entry in entries:
                blocks.append(('Heading2', f"{entry['filename']} — pages {entry['start'] + offset}–{entry['end'] + offset}"))
                blocks.append(('BodyText', entry['source']))
                if summary:
                    blocks.append(('BodyText', entry['description']))
            front = document(blocks)
            if len(front.pages) == offset:
                break
            offset = len(front.pages)
        else:
            raise RuntimeError('TOC pagination did not converge')
    result = PdfWriter()
    if front:
        for page in front.pages:
            result.add_page(page)
    for page in body.pages:
        result.add_page(page)
    for entry in entries:
        entry['start'] += offset
        entry['end'] += offset
        result.add_outline_item(entry['filename'], entry['start'] - 1)
    if reader.metadata:
        result.add_metadata({str(k): str(v) for k, v in reader.metadata.items() if v is not None})
    pending = pdf.with_name(pdf.name + '.filenames.tmp.pdf')
    with pending.open('wb') as stream:
        result.write(stream)
    if len(PdfReader(str(pending)).pages) != len(result.pages):
        raise RuntimeError('Filename PDF verification failed')
    pending.replace(pdf)
    if outdir:
        Path(outdir, 'asx-merge-filenames-toc.json').write_text(json.dumps({
            'pdf': str(pdf), 'toc_pages': offset, 'output_pages': len(result.pages),
            'page_numbers': 'physical pages before any later text reflow',
            'entries': entries}, indent=2, ensure_ascii=False) + '\n')
    print(f'FILENAME NAVIGATION: {len(entries)} sources; {offset} TOC pages; {len(result.pages)} total pages')


def after_gate(pdf, outdir):
    spans = json.loads(Path(outdir, 'asx-merge-filename-spans.json').read_text())
    with Path(outdir, 'asx-merge-duplicate-pages.tsv').open() as stream:
        removed = {int(row['source_output_page']) - 1 for row in csv.DictReader(stream, delimiter='\t')}
    original_count = max((s['end'] for s in spans), default=0)
    counts = [0]
    for page in range(original_count):
        counts.append(counts[-1] + (page not in removed))
    for span in spans:
        span['start'], span['end'] = counts[span['start']], counts[span['end']]
    if counts[-1] != len(PdfReader(pdf).pages):
        raise ValueError('Duplicate gate page map mismatch')
    decorate(pdf, spans, outdir)


if __name__ == '__main__':
    import sys
    after_gate(*sys.argv[1:])
