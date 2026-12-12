"""Reproduce Lecture 2 extraction. Authoring only: requires PyMuPDF; raw is read-only."""
from pathlib import Path
import hashlib
import json
import re
import pymupdf

ROOT = Path(__file__).resolve().parents[2]
OUT = ROOT / 'notes/lecture-02'
raw = ROOT / 'docs/lecture-02'
doc = pymupdf.open(raw / 'slides.pdf')
OUT.joinpath('slides-extracted.md').write_text(
    '# Slide text — Lecture 2\n\nTrích bằng PyMuPDF; thứ tự trang PDF từ 1. '
    'Text không thay thế việc xem hình; một số ký hiệu không trích được. '
    'Đã bỏ khoảng trắng cuối dòng của bản trích.\n\n' +
    '\n\n'.join(f'## Trang {i+1}\n\n' + '\n'.join(
        line.rstrip() for line in p.get_text().splitlines()).rstrip()
        for i, p in enumerate(doc)) + '\n', encoding='utf-8')

rows = []
for line_no, line in enumerate((raw / 'transcript.txt').read_text(encoding='utf-8-sig').splitlines(), 1):
    # Restrict to the actual transcript, excluding chapters/metadata and recommendations.
    if not 308 <= line_no <= 1050:
        continue
    match = re.match(r'^(\d+:\d{2}(?::\d{2})?)(?:\d+ tiếng(?:, \d+ phút)?(?:, \d+ giây)?|\d+ phút(?:, \d+ giây)?|\d+ giây)(.*)$', line)
    if match:
        timestamp, speech = match.groups()
        fields = timestamp.split(':')
        timestamp = ':'.join([fields[0].zfill(2), *fields[1:]])
        if speech.strip():
            rows.append({'timestamp': timestamp, 'raw_line': line_no, 'text': speech.strip()})
OUT.joinpath('transcript-segments.json').write_text(json.dumps(rows, ensure_ascii=False, indent=2) + '\n', encoding='utf-8')
OUT.joinpath('transcript-clean.md').write_text(
    '# Transcript tách sạch — Lecture 2\n\n'
    'Chỉ tách giao diện YouTube, chapter và thời gian tiếng Việt bị lặp. '
    'Không hiệu đính ASR, không dịch và chưa nghe đối chiếu audio. '
    '`[INAUDIBLE]` giữ nguyên: [chưa rõ]. Dòng nguồn tính từ 1 trong raw. '
    'Các sửa nghĩa dựa trên slide được ghi riêng tại source-map.md.\n\n' +
    '\n\n'.join(f"### {r['timestamp']} · raw L{r['raw_line']}\n\n{r['text']}" for r in rows) + '\n', encoding='utf-8')

pages = [2, 8, 18, 20, 30, 37, 40, 48, 54, 60, 61, 70, 78, 84, 88, 99, 103, 109, 114, 116, 117, 122, 123, 133, 135, 136, 140, 147, 153, 155, 157, 161, 163, 164, 169, 171, 172]
assets = ROOT / 'site/assets/images/lecture-02'
assets.mkdir(parents=True, exist_ok=True)
crops = []
for number in pages:
    page = doc[number-1]
    target = assets / f'slide-{number:03}.png'
    pix = page.get_pixmap(matrix=pymupdf.Matrix(0.8, 0.8))
    pix.save(target)
    crops.append({'page': number, 'crop_points': list(page.rect),
                  'path': target.relative_to(ROOT).as_posix(), 'width': pix.width,
                  'height': pix.height, 'bytes': target.stat().st_size,
                  'sha256': hashlib.sha256(target.read_bytes()).hexdigest()})
OUT.joinpath('slide-crops.json').write_text(json.dumps({
    'source': 'docs/lecture-02/slides.pdf', 'format': 'PNG; full pages, no crop',
    'scale': 0.8, 'crops': crops}, ensure_ascii=False, indent=2) + '\n', encoding='utf-8')
print(f'{len(doc)} pages; {len(rows)} speech segments ({rows[0]["timestamp"]}–{rows[-1]["timestamp"]}); {len(crops)} figures')
