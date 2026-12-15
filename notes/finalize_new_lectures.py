"""Record actual completed checks; this script never modifies raw or lessons."""
from pathlib import Path
import json,re,hashlib
from urllib.parse import urlsplit,unquote
ROOT=Path(__file__).resolve().parents[1]
checks=json.loads((ROOT/'notes/new-lectures-checks.json').read_text(encoding='utf-8'))
build=json.loads((ROOT/'notes/new-lectures-build-review.json').read_text(encoding='utf-8'))
assert build['repeat_build_identical']
assert checks['new_raw_and_rendered_images_sha256_pass']==172
details={
4:'Đối chiếu Toolformer loss filter, phép nhân, pass@k/pass^k; làm rõ AST là phép chấm, REST có thể có OpenAPI, MCP vẫn có schema, inbound auth chưa thay authorization. Citation-table attribution và ToolLLM API count mismatch ghi riêng trong research.',
6:'Phân biệt workflow/agent theo control flow; STORM loop chỉ tương tự evaluator–optimizer; ReWOO planner khác executor; masking evidence thu hẹp theo SE benchmark; ghi sai link CRITIC trong slide và version-limit của Pi.',
7:'Phân biệt working memory với MemGPT working context, AWM text learning với RL weights, Mem0 base/graph và Zep; temporal validity/supersedes. A-Mem nói ngắn và LongMemEval-V2 lướt qua được ghi đúng. Không quy failure MemoryArena hoàn toàn cho memory.',
8:'Phân biệt orchestration/communication/coordination, parallel tool calls với multiple control loops; handoff context là thiết kế implementation; branch không thay workspace isolation, local tests không thay integration tests. C compiler case chỉ có trong slide/đọc thêm; behavioral figures và nguồn thời sự ghi mức đối chiếu thực tế.'}
for n in (4,6,7,8):
    key=f'lecture-{n:02}'
    folder=ROOT/'notes'/key
    stats=json.loads((folder/'authoring-stats.json').read_text(encoding='utf-8'))
    review=(folder/'review.md').read_text(encoding='utf-8')
    replacement=f'''- Builder đã sinh 7 lessons, 3 knowledge pages và index; **11 HTML pages đạt** tags, IDs, local links, anchors và assets. Build và `--check` vẫn exit 1 ở integrity cũ của `docs/lecture-03/lecture03.pdf`, không che hoặc reset baseline.
- Build lặp: SHA-256 cả 11 HTML không đổi. Kết quả toàn repo: `notes/new-lectures-build-review.json`.
- Riêng bài này đã tải đủ và mở/đóng **{stats['figures']} hình** trên Edge headless qua `file://`: ảnh viewer khớp ảnh gốc, Escape/nút đóng, Enter và trả focus. Có caption/alt/credit và link PDF page.
- Đã thử đáp án bằng bàn phím; đáp án vẫn mở được với JavaScript tắt. Thử mục lục mobile tới anchor thật. Không có link mở transcript trên trang học.
- Không tràn ngang tại 360/390/768/1440px. Đã xem screenshots đại diện mobile/desktop; screenshots riêng không thay cho các tương tác đã thử. Các bảng dài có vùng cuộn riêng.
- Print: thử computed styles và beforeprint/afterprint, đáp án mở khi in, nút ảnh ẩn; chưa rà từng trang của PDF in.
- Không có pageerror JavaScript trong lượt kiểm. Trang chủ có đúng 7 link bài đã biên soạn, gồm đủ 4 bài mới.
- SHA-256 **8 raw và 164 ảnh mới** đều khớp; raw của bài này khớp inventory chụp trước xử lý. Audit toàn bộ 282 entries đạt 281, chỉ PDF Lecture 3 sai khác từ trước. Kết quả: `notes/integrity-review-2026-12-15.json`.
- Parser coverage: không mất dòng timestamp có lời; chỉ bỏ markers cuối rỗng/UI. Đã kiểm phép nhân và ví dụ tổ hợp minh họa bằng số nguyên.
- Bằng chứng từng bài: `browser-review.json`; tổng hợp `notes/new-lectures-checks.json`. Không tuyên bố kiểm screen reader, mọi trình duyệt hoặc live external tools.

## Rà nội dung trọng tâm

{details[n]}'''
    review=review.replace('Đang chạy build, integrity, kiểm tĩnh và trình duyệt; kết quả cụ thể sẽ cập nhật sau khi thực hiện. Không coi contact sheet là kiểm tương tác.',replacement)
    (folder/'review.md').write_text(review,encoding='utf-8')

# Check Markdown local paths as well as the builder's HTML references.
files=[ROOT/'README.md']
files+=list((ROOT/'knowledge').glob('*.md'))
for n in (4,6,7,8):
    files+=[ROOT/'content'/f'lecture-{n:02}.md']
    files += [p for p in (ROOT/'notes'/f'lecture-{n:02}').glob('*.md')
              if p.name not in ('slides-extracted.md','transcript-clean.md')]
broken=[];count=0
for path in files:
    text=path.read_text(encoding='utf-8')
    text=re.sub(r'```.*?```','',text,flags=re.S)
    for link in re.findall(r'\[[^\]\n]+\]\(([^)]+)\)',text):
        url=urlsplit(link.strip('<>'))
        if url.scheme or url.netloc or not url.path:continue
        count+=1
        target=(path.parent/unquote(url.path)).resolve()
        if not target.exists():broken.append({'source':path.relative_to(ROOT).as_posix(),'link':link})
    assert '{{slide|' not in text,path
result={'date':'2026-12-15','markdown_files':len(files),'local_markdown_paths_checked':count,'broken_paths':broken}
(ROOT/'notes/new-lectures-markdown-review.json').write_text(json.dumps(result,ensure_ascii=False,indent=2),encoding='utf-8')
assert not broken,broken
print('Final reviews saved;',count,'Markdown local paths PASS')
