"""Authoring only: PyMuPDF + Pillow. Read raw; extract text and render full slides."""
from pathlib import Path
import hashlib
import json
import re
import tempfile
import pymupdf
from PIL import Image, ImageDraw

ROOT = Path(__file__).resolve().parents[2]
OUT = ROOT / 'notes/lecture-03'
PDF = ROOT / 'docs/lecture-03/lecture03.pdf'
RAW = ROOT / 'docs/lecture-03/transcript.txt'
doc = pymupdf.open(PDF)
OUT.joinpath('slides-extracted.md').write_text(
    '# Slide text — Lecture 3\n\nTrích bằng PyMuPDF; trang PDF tính từ 1. '
    'Text không thay thế việc xem hình; ký hiệu có thể trích sai.\n\n' +
    '\n\n'.join(f'## Trang {i+1}\n\n' + '\n'.join(s.rstrip() for s in p.get_text().splitlines()).rstrip()
                  for i, p in enumerate(doc)) + '\n', encoding='utf-8')
rows = []
empty = []
for number, line in enumerate(RAW.read_text(encoding='utf-8-sig').splitlines(), 1):
    match = re.match(r'^(\d+:\d{2}(?::\d{2})?)(?:\d+ tiếng(?:, \d+ phút)?(?:, \d+ giây)?|\d+ phút(?:, \d+ giây)?|\d+ giây)(.*)$', line)
    if match:
        timestamp, speech = match.groups()
        parts = timestamp.split(':')
        timestamp = ':'.join([parts[0].zfill(2), *parts[1:]])
        if speech.strip():
            rows.append({'timestamp': timestamp, 'raw_line': number, 'text': speech.strip()})
        else:
            empty.append({'timestamp': timestamp, 'raw_line': number})
OUT.joinpath('transcript-segments.json').write_text(json.dumps(rows, ensure_ascii=False, indent=2)+'\n', encoding='utf-8')
OUT.joinpath('transcript-clean.md').write_text(
    '# Transcript tách nhiễu — Lecture 3\n\nGiữ nguyên lời ASR, không hiệu đính audio. '
    'Bỏ nhãn phân cảnh, chuỗi thời gian giao diện tiếng Việt và metadata cuối file; '
    'không tự sửa BERT/BART, trunk/chunk, cobalt/ColBERT hay [INAUDIBLE]. '
    'Dòng raw đếm từ 1. Mốc cuối 01:16:26 không có lời; lời cuối ở 01:16:19.\n\n' +
    '\n\n'.join(f"- **{r['timestamp']}** (raw L{r['raw_line']}): {r['text']}" for r in rows)+'\n', encoding='utf-8')
files = [{'path': p.relative_to(ROOT).as_posix(), 'bytes': p.stat().st_size,
          'sha256': hashlib.sha256(p.read_bytes()).hexdigest()} for p in (PDF, RAW)]
OUT.joinpath('source-inventory.json').write_text(json.dumps({'pages': len(doc), 'segments': len(rows), 'empty_timestamps': empty, 'files': files}, ensure_ascii=False, indent=2)+'\n', encoding='utf-8')

pages = [10, 13, 14, 16, 20, 21, 23, 25, 26, 27, 29, 30, 31, 32, 33, 34, 35, 36, 37, 38, 41, 42, 43, 44, 45, 46, 47, 48, 49, 50, 51, 52, 53, 54, 56, 57, 58, 59, 60, 61, 63]
assets = ROOT / 'site/assets/images/lecture-03'
assets.mkdir(parents=True, exist_ok=True)
crops = []
for n in pages:
    page = doc[n-1]
    pix = page.get_pixmap(matrix=pymupdf.Matrix(1.5, 1.5), alpha=False)
    dest = assets / f'slide-{n:03}.png'
    pix.save(dest)
    crops.append({'page': n, 'crop_points': list(page.rect), 'path': dest.relative_to(ROOT).as_posix(), 'width': pix.width, 'height': pix.height, 'bytes': dest.stat().st_size, 'sha256': hashlib.sha256(dest.read_bytes()).hexdigest()})
OUT.joinpath('slide-crops.json').write_text(json.dumps({'source': PDF.relative_to(ROOT).as_posix(), 'format': 'PNG; full pages, no crop', 'scale': 1.5, 'crops': crops}, indent=2)+'\n', encoding='utf-8')
preview = Path(tempfile.gettempdir()) / 'cs329z-lecture03'
preview.mkdir(exist_ok=True)
for offset in range(0, len(pages), 8):
    sheet = Image.new('RGB', (1600, 4*475), 'white')
    draw = ImageDraw.Draw(sheet)
    for pos, n in enumerate(pages[offset:offset+8]):
        img = Image.open(assets / f'slide-{n:03}.png')
        img.thumbnail((790, 440))
        x, y = (pos % 2)*800, (pos//2)*475
        sheet.paste(img, (x, y+25))
        draw.text((x+8,y+4), f'PDF {n}', fill='black')
    sheet.save(preview / f'contact-{offset//8}.png')
print(f'{len(doc)} pages; {len(rows)} speech segments; {len(pages)} figures; previews: {preview}')
