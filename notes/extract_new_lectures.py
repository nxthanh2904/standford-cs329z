"""Preserve raw; extract searchable pages and timestamped ASR with line provenance."""
from pathlib import Path
import re, json, hashlib
import pymupdf

ROOT = Path(__file__).resolve().parents[1]
for n in (4, 6, 7, 8):
    key = f'lecture-{n:02}'
    folder = ROOT / 'notes' / key
    folder.mkdir(exist_ok=True)
    pdf = next((ROOT / 'docs' / key).glob('*.pdf'))
    doc = pymupdf.open(pdf)
    pages = ['# Text trích xuất PDF — ' + key + '\n\nThứ tự trang PDF từ 1; extraction không thay thế xem hình.\n']
    for i, page in enumerate(doc, 1):
        pages.append(f'\n## Trang PDF {i}\n\n' + page.get_text())
    (folder / 'slides-extracted.md').write_text('\n'.join(pages), encoding='utf-8')
    raw = ROOT / 'docs' / key / 'transcript.txt'
    segments, chapters = [], []
    for line_num, line in enumerate(raw.read_text(encoding='utf-8-sig').splitlines(), 1):
        if line.startswith('Phân cảnh'):
            chapters.append({'raw_line': line_num, 'title': line})
        # YouTube copy repeats the timestamp in localized accessibility text.
        match = re.match(r'^(\d+:\d{2}(?::\d{2})?)\d+ (?:tiếng(?:, \d+ phút)?(?:, \d+ giây)?|phút(?:, \d+ giây)?|giây)(.*)$', line)
        if match and match[2].strip():
            ts = ':'.join(part.zfill(2) for part in match[1].split(':'))
            segments.append({'timestamp': ts, 'raw_line': line_num, 'text': match[2].strip()})
    (folder / 'transcript-segments.json').write_text(json.dumps(segments, ensure_ascii=False, indent=2), encoding='utf-8')
    clean = '# Transcript tách định dạng — ' + key + '\n\nGiữ nguyên lời ASR, chưa nghe/hiệu đính audio; không sửa tên riêng bằng suy đoán. Dòng là số dòng raw từ 1. Chỉ bỏ nhãn thời gian lặp và tiêu đề giao diện.\n\n'
    clean += '\n\n'.join(f"**{s['timestamp']} · dòng {s['raw_line']}** {s['text']}" for s in segments)
    (folder / 'transcript-clean.md').write_text(clean + '\n', encoding='utf-8')
    inventory = {'pdf': str(pdf.relative_to(ROOT)).replace('\\','/'), 'pages': len(doc), 'segments': len(segments), 'first': segments[0]['timestamp'], 'last': segments[-1]['timestamp'], 'chapters': chapters, 'files': [{'path': str(p.relative_to(ROOT)).replace('\\','/'), 'bytes':p.stat().st_size, 'sha256':hashlib.sha256(p.read_bytes()).hexdigest()} for p in (pdf,raw)]}
    (folder / 'inventory.json').write_text(json.dumps(inventory, ensure_ascii=False, indent=2), encoding='utf-8')
    print(key, len(doc), 'pages;', len(segments), 'segments;', inventory['last'])
