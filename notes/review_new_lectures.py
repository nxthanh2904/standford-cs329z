"""Refresh editorial traceability and draft review metadata, no raw changes."""
from pathlib import Path
import re,json,html
ROOT=Path(__file__).resolve().parents[1]
def snippet(value,limit):
    value=re.sub(r'\[([^\]]+)\]\([^)]*\)',r'\1',value)
    value=value.replace('|','/').replace('\n',' ')
    if len(value)>limit:
        value=value[:limit].rsplit(' ',1)[0]+'…'
    return value
for n in (4,6,7,8):
    key=f'lecture-{n:02}'
    folder=ROOT/'notes'/key
    content=(ROOT/'content'/f'{key}.md').read_text(encoding='utf-8')
    inv=json.loads((folder/'inventory.json').read_text(encoding='utf-8'))
    stats=json.loads((folder/'authoring-stats.json').read_text(encoding='utf-8'))
    # Add actual section summaries and Q&A/caveats, not just a list of figures.
    mapping=(folder/'source-map.md').read_text(encoding='utf-8')
    for m in re.finditer(r'<section id="([^"]+)" markdown="1">(.*?)</section>',content,re.S):
        ident,body=m.groups()
        title=re.search(r'^## (.+)',body,re.M)[1]
        plain=html.unescape(re.sub('<[^>]+>','',body))
        paras=[p.strip() for p in plain.split('\n\n') if p.strip() and not p.strip().startswith(('##','Nội dung bài giảng','Nội dung theo','Diễn giải ·','Nguồn chính','<','|'))]
        summary=snippet(paras[0] if paras else title,230)
        qa=[snippet(p,200) for p in paras if 'Q&A' in p]
        caveats=[snippet(p,200) for p in paras if any(x in p for x in ('đính chính','làm rõ','chưa đọc','không bảo đảm','không chứng minh','Giới hạn'))]
        figures=[str(int(x)) for x in re.findall(r'<figure[^>]+id="slide-(\d+)"',body)]
        # Find map row by stable section link, preserve its true source ranges.
        lines=mapping.splitlines()
        for i,line in enumerate(lines):
            if f'.md#{ident})' in line:
                cells=line.split('|')
                cells[3]=' '+summary+(' Hình PDF: '+', '.join(figures)+'.' if figures else ' Dùng văn bản/bảng cho ví dụ và định hướng.')+' '
                cells[4]=' '+(qa[0] if qa else 'Ví dụ/bài tập do giáo trình biên soạn; nhãn Diễn giải phân biệt với nội dung gốc.')+' '
                cells[5]=' '+(caveats[0] if caveats else 'Không tái lập benchmark. Phạm vi đối chiếu nguồn ngoài và mismatch: research.md.')+' '
                lines[i]='|'.join(cells)
                break
        mapping='\n'.join(lines)+'\n'
    (folder/'source-map.md').write_text(mapping,encoding='utf-8')
    review=f'''# Review — Lecture {n}

Biên soạn và rà ngày 14–15/12/2026. Giáo trình: `content/{key}.md`; HTML sinh bằng builder tại `site/lectures/{key}.html`.

## Phạm vi đã làm

- Kiểm kê PDF {inv['pages']} trang và transcript {len(json.loads((folder/'transcript-segments.json').read_text(encoding='utf-8')))} đoạn có lời, từ {inv['first']} đến {inv['last']}. Tách nhãn thời gian lặp, giữ lời ASR và số dòng raw; không tự sửa đoạn không rõ.
- Đọc text PDF/transcript; xem contact sheets {stats['rendered_pages']} trang đã render. Không khẳng định đã xem mọi chi tiết nhỏ của tất cả {inv['pages']} trang hình PDF. Không suy benchmark numbers từ text thiếu hình.
- Viết {stats['sections']} sections, {stats['figures']} hình slide toàn trang có caption/alt/credit/page link và hướng dẫn đọc. Giữ các hình gần luận điểm; hình trùng/trang chuyển phần/logistics không nhúng lại. Chi tiết từng trang trong source-map.
- Có mục tiêu học, nền tảng thuật ngữ cho dev, cơ chế, ví dụ xuyên suốt tự biên soạn, giới hạn/ngộ nhận, Q&A và {stats['exercises']} exercises có đáp án tách trong details.
- Đối chiếu nguồn ngoài ở phạm vi research.md ghi, ghi rõ mismatch và slide-only material; không gán ví dụ mới cho giảng viên.
- Raw không sửa, không đổi tên hoặc di chuyển. SHA-256 trước xử lý ở inventory; baseline mới được thêm vào manifest mà không reset entry cũ.

## Kiểm tra website

Đang chạy build, integrity, kiểm tĩnh và trình duyệt; kết quả cụ thể sẽ cập nhật sau khi thực hiện. Không coi contact sheet là kiểm tương tác.

## Giới hạn

Chưa nghe audio/video, hiệu đính toàn bộ ASR, đọc full text mọi paper, chạy frameworks/API/model, tái lập benchmarks hoặc thử với người học thực tế. Các số tính tay/ví dụ không phải kết quả model. Không audit bảo mật các sản phẩm được nói tới. Không công khai, push Git hoặc thay đổi tài liệu raw.
'''
    (folder/'review.md').write_text(review,encoding='utf-8')
    print(key,'review and section map refreshed')
