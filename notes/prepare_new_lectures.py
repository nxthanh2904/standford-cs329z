"""One-time editorial helpers. Final content remains editable Markdown/HTML."""
from pathlib import Path
from html import escape
import re, json, hashlib

ROOT = Path(__file__).resolve().parents[1]
for n in (4,6,7,8):
    key=f'lecture-{n:02}'
    source=ROOT/'content'/f'{key}.md'
    folder=ROOT/'notes'/key
    manifest=json.loads((folder/'slide-crops.json').read_text(encoding='utf-8'))
    crops={e['page']:e for e in manifest['crops']}
    pdf=f'../docs/{key}/lecture{n:02}.pdf'
    content=source.read_text(encoding='utf-8')
    def figure(m):
        num=int(m[1]); caption=m[2]; guide=m[3]; e=crops[num]
        return f'''<figure class="slide-excerpt" id="slide-{num:03}">
<img src="../{e['path']}" width="{e['width']}" height="{e['height']}" loading="lazy" decoding="async" alt="{escape(caption,quote=True)}">
<figcaption><span class="tag">Slide gốc · trang PDF {num}</span> {escape(caption)}<span class="slide-credit">Trích CS329Z Lecture {n}; giữ credit tác giả và nguồn trên slide. <a href="{pdf}#page={num}">Mở trang PDF {num}</a>.</span></figcaption>
<button type="button" class="button js-only enlarge-slide" data-slide="slide-{num:03}" aria-label="Phóng to slide trang {num}">Phóng to hình</button>
</figure>

<p class="subtle"><span class="tag extra">Diễn giải · Đọc hình</span> {escape(guide)}</p>'''
    content=re.sub(r'\{\{slide\|(\d+)\|([^|]+)\|([^}]+)\}\}',figure,content)
    # Keep large tables scrollable inside their own region on narrow screens.
    if 'class="table-wrap"' not in content:
        content=re.sub(r'(?m)(^\|[^\n]+\n(?:^\|[^\n]+\n)+)',lambda m:'<div class="table-wrap" markdown="1" role="region" tabindex="0" aria-label="Bảng đối chiếu, có thể cuộn ngang">\n\n'+m[1]+'\n</div>\n',content)
    # Give every lecture source line a concrete PDF entry point.
    content=re.sub(r'(<p class="source-line">[^<]*?)(?:Slide )(\d+)',lambda m:m[1]+f'<a href="{pdf}#page={m[2]}">Slide {m[2]}</a>',content)
    source.write_text(content,encoding='utf-8')
    # Build a section-level map, retaining the actual timestamps rather than guessing slide timing.
    rows=[]
    for m in re.finditer(r'<section id="([^"]+)" markdown="1">(.*?)</section>',content,re.S):
        ident,body=m.groups()
        title=re.search(r'^## (.+)',body,re.M)[1]
        provenance=re.search(r'<p class="source-line">(.*?)</p>',body,re.S)
        prov=re.sub('<[^>]+>','',provenance[1]) if provenance else 'Bài tập/diễn giải/nguồn biên soạn'
        figures=re.findall(r'<figure[^>]+id="slide-(\d+)"',body)
        first_para=re.sub('<[^>]+>','',body.split('\n\n')[2] if len(body.split('\n\n'))>2 else '')
        rows.append((ident,title,prov,figures,first_para))
    intro=f'''# Source map — Lecture {n}

Biên soạn 14–15/12/2026. Trang PDF từ 1. Đã đọc text trích xuất, đọc lời ASR và xem contact sheets của các trang đã render; các số liệu nhỏ không đủ rõ không được suy từ thumbnail. Chưa nghe/hiệu đính audio. Bản sạch giữ lời ASR và số dòng raw; các đính chính chỉ nằm trong giáo trình/research.

Nguồn: `docs/{key}/lecture{n:02}.pdf` và `transcript.txt`; SHA-256 trước xử lý trong `inventory.json`. Các mốc dưới đây là khoảng chủ đề, không phải đồng bộ frame chính xác từng hình.

| Khái niệm / vị trí giáo trình | Slide / transcript thực dùng | Ý chính và vai trò hình | Ví dụ / Q&A | Điểm cần kiểm / bổ sung |
| --- | --- | --- | --- | --- |
'''
    for ident,title,prov,figures,para in rows:
        intro+=f'| [{title}](../../content/{key}.md#{ident}) | {prov} | '+ ('Hình PDF '+', '.join(str(int(x)) for x in figures)+' tại chỗ; hướng dẫn đọc dưới mỗi hình.' if figures else 'Giải thích bằng văn bản/bảng; không có hình gốc cần thêm cho phần này.')+' | Ví dụ tự biên soạn được gắn nhãn Diễn giải; Q&A được ghi mốc trong phần liên quan. | Xem research.md: phạm vi đọc và điểm chưa xác minh; không tái lập benchmark. |\n'
    used=set(int(x) for x in re.findall(r'<figure[^>]+id="slide-(\d+)"',content))
    inv=json.loads((folder/'inventory.json').read_text(encoding='utf-8'))
    intro+='\n## Kiểm kê từng trang và lý do không nhúng\n\n'
    intro+='| Trang PDF | Xử lý |\n| --- | --- |\n'
    extracted=(folder/'slides-extracted.md').read_text(encoding='utf-8')
    texts={int(m[1]):m[2] for m in re.finditer(r'## Trang PDF (\d+)\n(.*?)(?=\n## Trang PDF |\Z)',extracted,re.S)}
    for page in range(1,inv['pages']+1):
        t=texts[page]
        if page in used:
            role='Nhúng full page tại phần giải thích; đã xem contact sheet. Caption, attribution, PDF page và phóng to có trong giáo trình.'
        elif page in crops:
            role='Đã render và xem contact sheet; không nhúng vì chọn trạng thái/sơ đồ khác cùng cơ chế hoặc văn bản đã đủ. Asset giữ cho đối chiếu.'
        elif re.search(r'Announcements|See you|Lecture Overview|Learning Objective|Lecture Summary|Summary|Recap',t,re.I) or page==1:
            role='Đọc text; trang tiêu đề/logistics/overview/recap. Gộp vào định hướng, nhịp chuyển hoặc phạm vi; không lặp ảnh.'
        else:
            role='Đọc text; nội dung gộp theo chủ đề trong bảng section phía trên. Không nhúng thêm trang trung gian/lặp hoặc hình chưa đủ giá trị so với trang đã chọn; không suy số liệu từ hình chưa xem.'
        intro+=f'| {page} | {role} |\n'
    intro+='\n## Giới hạn biên tập\n\nCác ví dụ repo/calendar, phép tính budget và bài tập là tự biên soạn, không gán cho Stanford. Tên model và tin thời sự không được dùng làm tình trạng hiện hành nếu chưa có đối chiếu nguồn. Mỗi figure có lời đọc riêng; asset chưa nhúng không được tính là hình hiển thị trong giáo trình.\n'
    (folder/'source-map.md').write_text(intro,encoding='utf-8')
    stats={'sections':len(rows),'figures':len(used),'rendered_pages':len(crops),'characters':len(content),'exercises':6 if n in (4,6) else 7}
    (folder/'authoring-stats.json').write_text(json.dumps(stats,indent=2),encoding='utf-8')
    print(key,stats)

# Capture only the newly supplied files. Do not reset older entries or hide old mismatches.
raw_path=ROOT/'notes/raw-source-manifest.json'
raw=json.loads(raw_path.read_text(encoding='utf-8'))
paths={e['path'] for e in raw['files']}
for n in (4,6,7,8):
    inv=json.loads((ROOT/'notes'/f'lecture-{n:02}'/'inventory.json').read_text(encoding='utf-8'))
    for entry in inv['files']:
        if entry['path'] not in paths:
            assert hashlib.sha256((ROOT/entry['path']).read_bytes()).hexdigest()==entry['sha256']
            raw['files'].append({**entry,'captured_on':'2026-12-14','scope':'Baseline before authoring lectures 4, 6, 7, 8'})
raw_path.write_text(json.dumps(raw,ensure_ascii=False,indent=2)+'\n',encoding='utf-8')
