# Review — Lecture 18 · Coding & Software Agents

Ngày 17/12/2026. [Giáo trình](../../content/lecture-18.md) sinh thành [trang bài](../../site/lectures/lecture-18.html) và đã có liên kết trong [mục lục](../../site/index.html).

## Phạm vi biên soạn

- Trích text đủ 84 trang PDF theo thứ tự và xem bản thu nhỏ toàn bộ trang. Render 27 trang gốc ở chiều rộng 1.600 px, xem riêng những hình/bảng cần đọc chi tiết. Các hình đặt cạnh phần giải thích, có caption, số trang, credit, alt text, link PDF và nút phóng to. Vùng ảnh và SHA-256 lưu trong [manifest hình](slide-crops.json).
- Đọc và tách 691 đoạn có lời từ 00:00:00 đến 01:22:17. Đối chiếu mọi nhãn thời gian tiếng Việt với timestamp và giữ số dòng raw. Dòng 705 (01:22:26) không có lời. [Kiểm kê](inventory.json) · [Bản tách định dạng](transcript-clean.md) · [Text của PDF](slides-extracted.md).
- Tổ chức thành 10 phần, từ ReAct trên terminal đến program synthesis, HumanEval, InterCode, SWE-bench, SWE-agent, các thiết kế tiếp nối và eval mở rộng. Dùng lỗi CSV làm ví dụ tự biên soạn, có phép tính pass@k, Q&A về reward và ablation cùng sáu bài tập có đáp án.
- Lược hình tiêu đề, quảng cáo và các hình lặp. Các trang 9–11 minh họa trace ProgramBench được nối bằng trace CSV tự biên soạn và sơ đồ ProgramBench ở trang 80. Bài giải thích mini-SWE-agent bằng lời và README, vì trang 70 chủ yếu chụp README. Các ảnh leaderboard/model card (64, 72, 76) dùng để định hướng khi đọc nguồn. Phần security được tóm lược ở mức mục tiêu đánh giá và ví dụ review phòng thủ. Xem ánh xạ đầy đủ và các đính chính trong [source map](source-map.md) và [research](research.md).

## Kiểm tra

- Chạy builder, `--check` và build lặp bằng môi trường Python biên soạn sẵn trên máy. Cả ba lượt vượt kiểm cấu trúc, ID, link nội bộ, anchor và asset của 12 trang HTML. Bản build lần hai giống từng byte. Hai lệnh trả exit code 1 tại bước SHA-256 do khác biệt đã có ở `docs/lecture-03/lecture03.pdf`. Kiểm độc lập đạt 310/311 mục manifest, gồm đủ hai file raw và 27 ảnh của bài 18. Hai raw giữ nguyên so với SHA-256 lúc kiểm kê. [Kết quả build](build-review.json).
- Mở trực tiếp HTML bằng Edge headless, không qua server. Đã tải và phóng to tất cả 27 hình bằng Enter, đóng luân phiên bằng Escape/nút đóng và kiểm trả focus. Đã mở/đóng sáu đáp án bằng bàn phím, thử mục lục mobile và bộ lọc “Đã biên soạn” có tám bài, rồi đi từ mục lục đến Lecture 18. [Kết quả trình duyệt](browser-review.json).
- Kiểm tra không tràn ngang ở 360, 390, 768 và 1440 px. Quan sát phần đầu bài trên desktop và bảng kết quả SWE-agent trên mobile. Đã mở đáp án khi tắt JavaScript. Kiểm sự kiện in, đáp án tự mở và nút hình được ẩn trong CSS print.
- Tính lại hai ví dụ pass@k và hiệu 11,16 điểm phần trăm của bảng SWE-agent. Chưa hiệu đính audio, chạy benchmark/model, thử screen reader hoặc soát từng trang PDF in.

## Rà ngôn ngữ cho dev chưa học AI chuyên sâu

- Rà cả 10 phần, chú thích hình và sáu bài tập. Giải thích LM, context, ReAct, harness, rollout và trace ngay ở đầu bài bằng vòng sửa lỗi CSV và log của job CI. Dùng bản ghi action/observation để liên hệ giữa kết quả lệnh và trạng thái thực của repo.
- Đặt nghĩa của benchmark, baseline, pass@k, reward, RAG, ACI, ablation và các giai đoạn huấn luyện cạnh phần sử dụng. Mở rộng phép tính pass@k bằng năm lời giải cụ thể. Giải nghĩa bảng FAIL_TO_PASS và PASS_TO_PASS bằng test lỗi và test hồi quy. Chỉnh câu hỏi và đáp án để người đọc áp dụng các thuật ngữ trên cùng tình huống.
- Mở rộng [glossary bài 18](../../site/knowledge/glossary.html#coding-agents-bai-18) và dùng link vào đúng mục từ cuối giáo trình. Giữ dẫn trang và timestamp để tra lại nguồn. Lượt này rà cách diễn đạt, chưa thử đọc hiểu với người học.
- Chạy lại build, `--check` và build lặp. Cấu trúc, liên kết và anchor của 12 trang đều đạt. Bước SHA-256 vẫn chỉ sai khác PDF bài 3. Đã kiểm lại 27 hình, sáu đáp án, mục lục, thao tác bàn phím, tắt JavaScript, sự kiện in và bốn độ rộng trên Edge. [Build](build-review.json) · [Edge](browser-review.json).

## Hình và animation cho tình huống CSV

- Thêm ba minh họa ngay cạnh nội dung liên quan. Sơ đồ Model → Harness → Terminal dùng hướng mũi tên để phân biệt action với observation và hiển thị dòng CSV trước/sau khi sửa. Hình pass@k liệt kê các nhóm có lời giải đạt và nhóm toàn lỗi khi lấy một, hai hoặc ba mẫu. Bảng chấm patch so test CSV với test hồi quy JSON.
- Các hình là ví dụ tự biên soạn từ tình huống CSV của giáo trình. Giá trị 40%, 70% và 90% đến từ việc đếm nhóm trong năm mẫu giả lập có đúng hai mẫu đạt. Các bước và màu trạng thái của bảng patch minh họa cách chấm, không chạy benchmark, model hoặc mã do Agent sinh. [Đối chiếu slide](source-map.md).
- Kiểm trên Edge khi mở HTML trực tiếp từ đĩa. Đã thử bước trước/tiếp, phát, tạm dừng và phát lại, kiểm hướng chuyển động và trạng thái CSV, dùng bàn phím đổi cả ba giá trị `k` và cả ba bản chạy. Kiểm số nhóm, từng tập hợp, hai kết luận patch, bốn độ rộng 360–1440 px, chế độ giảm chuyển động và bản tĩnh khi tắt JavaScript hoặc giả lập CSS in. Quan sát ảnh chụp sơ đồ trên desktop và hai bảng trên mobile. Không thấy lỗi JavaScript hoặc request ra mạng trong lượt thử. [Kết quả kiểm hình](visual-review.json).
- Build lặp cho cùng kết quả. Kiểm lại 27 hình slide và sáu đáp án sau khi thêm minh họa. Kiểm cấu trúc và liên kết đạt. SHA-256 đạt cả 29 raw/ảnh của Lecture 18 và vẫn lệch ở PDF Lecture 3. [Build](build-review.json) · [Edge](browser-review.json).

## Cập nhật theo `lecture-18-review.html` và `lecture-18-supplements.html`

Ngày 17/12/2026, đối chiếu hai file trong Downloads với nguồn Markdown, HTML sinh ra, CSS/JS và các đoạn liên quan trong slide, transcript và paper. File review thực tế có tên `lecture-18-review.html`. Nhận định 8,4/10 là đánh giá định tính trong file góp ý. Nội dung đã có được cập nhật tại vị trí cũ.

| Mục review | Đối chiếu và thay đổi |
| --- | --- |
| CSV round-trip | Bản trước mô tả phép kiểm và có câu hỏi tự học, còn thiếu mã thực thi. Thêm writer và reader với dữ liệu chuỗi, `newline=""` và ba ca dấu phẩy, ngoặc kép đầu trường và xuống dòng. Kiểm riêng quy ước chuyển kiểu theo schema. |
| Kiến trúc và lịch sử | Bản trước có slide 7 và bảng bốn thành phần. Sơ đồ mới đặt ACI trong harness và cho thấy đường giao patch tới evaluator, xuất hiện trước ReAct. Bổ sung cách đọc phạm vi từ completion đến công việc cấp repo, cùng mạch synthesis, neural code, LLM và tương tác. |
| Agent loop | Sáu bước cũ thiên về lời mô tả. Terminal mô phỏng hiển thị lệnh, trạng thái và log. Hai kịch bản có chung timeout đầu tiên rồi thử lại, cho phép theo dõi nhánh nộp patch và nhánh hết ngân sách. |
| SWE-bench | Bảng so repo gốc và hai patch đã có. Thêm cây repo, nhóm test theo tên chuẩn, lý do patch B làm JSON đỏ và cách dùng snapshot sạch. |
| Sandbox và lab | Bản trước nói về phép đo phòng thủ và nhắc worktree khi chia nhánh. Thêm ranh giới quyền của môi trường, dữ liệu đầu vào, secrets, mạng và phê duyệt. Thêm quy trình từ issue đến CI và người duyệt trong bài lab CSV số 7. |
| Cách điều phối | Bản trước mô tả từng hệ thống cạnh hình. Thêm bảng workflow, loop và search. Mô tả OpenHands là nền tảng chạy Agent, theo phần agent abstraction, event stream và runtime của paper. |
| Lỗi và chi phí | Bản trước dẫn Figures 7–8 và hỏi đáp về chi phí. Thêm bảng chẩn đoán từ trace. Công thức chi phí được tính trên mọi lần chạy, có mẫu số 0 và ví dụ A/B. Phân biệt với `$ Avg. Cost` của Table 1, vốn lấy trung bình suy luận API trên ca giải được. |
| pass@k | Bản trước đổi `k` ở ba mốc với `n = 5`, `c = 2`. Giữ phép đếm ở ví dụ mặc định, cho đổi ba tham số và vẽ đường theo `k`. Liệt kê nhóm cụ thể đến `n = 6` để có thể đếm tay. Giới hạn slider `n` ở 30 cho hình minh họa. |
| Ablation | Slide 62 và Table 3 khớp ba số liệu file viewer. Vẽ lại riêng nhóm này, ghi phiên bản model, split và điểm mốc. Ba nhóm còn lại đọc từ bảng slide gốc. |
| Ngôn từ và benchmark | Giải nghĩa ReAct, trajectory, verifier, evaluator, context compression và self-improvement. Rút bớt nhãn lặp ở hướng dẫn đọc hình. Thêm bảng chọn benchmark theo nhiệm vụ, giữ nguồn và các mốc lời giảng. |
| UI | Dùng CSS/JS cục bộ chỉ tải ở bài 18. Điều khiển bằng radio, slider và nút HTML. Có dark mode theo hệ thống và trình bày tĩnh cho hai kịch bản khi tắt JavaScript hoặc in. |

### Kết quả kiểm tra bản cập nhật

- Chạy nguyên đoạn Python trong bài. `csv.writer` qua đủ ba ca và bản ghép chuỗi làm cả ba ca lỗi. Chọn ca có ngoặc kép ngay đầu trường để reader mặc định diễn giải dấu nháy như cú pháp CSV.
- So hàm JavaScript với `1 − C(n−c,k)/C(n,k)` trên đủ 9.920 bộ tham số được slider hỗ trợ. Kiểm bàn phím và cận `c = 0`, `c = n`, `k = n` với `c > 0`, cùng việc kẹp `c` và `k` khi giảm `n`.
- Trên Edge, thử hai kịch bản terminal, chuyển bước, về đầu, phát và tạm dừng. Thử ba trạng thái bộ chấm và xác nhận patch gây hồi quy bị đánh trượt. Mở đủ 27 hình và bảy đáp án bằng bàn phím. Kiểm mục lục mobile, hai theme tại 360/390/768/1440 px, giảm chuyển động, tắt JavaScript và CSS/sự kiện in. Quan sát ảnh terminal, slider và biểu đồ ở 390 px. Phiên mở file trực tiếp không ghi lỗi console hoặc request mạng. Kiểm thêm đường dẫn mục lục, JS/CSS và PDF qua HTTP cục bộ có tiền tố dự án như khi host trên GitHub Pages.
- Chạy `node --check`, `git diff --check`, build, `--check` và build lặp. Mười hai HTML qua kiểm tra cấu trúc, ID, anchor, link và asset. Build lặp giống từng byte. Ba lệnh builder trả mã 1 tại bước SHA-256 vì sai khác PDF Lecture 3 đã có từ trước. Kiểm độc lập khớp 310/311 mục, gồm hai file raw và 27 ảnh của bài 18. Đối chiếu với Git xác nhận đủ 27 hình, các ID mục và mốc nguồn gốc.
- Chưa chạy model hoặc tái lập benchmark. Kết quả terminal, patch và ví dụ chi phí là dữ liệu minh họa. Kiểm tra in giới hạn ở CSS và sự kiện của trình duyệt. Kiểm đường dẫn giới hạn ở mô phỏng tiền tố cục bộ, cùng với kiểm offline. Phạm vi lượt này giữ nguyên việc chưa hiệu đính audio và chưa thử với screen reader.
