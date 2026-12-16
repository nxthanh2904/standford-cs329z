# Source map — Lecture 8

Biên soạn 14–15/12/2026. Trang PDF từ 1. Đã đọc text trích xuất, đọc lời ASR và xem contact sheets của các trang đã render; các số liệu nhỏ không đủ rõ không được suy từ thumbnail. Chưa nghe/hiệu đính audio. Bản sạch giữ lời ASR và số dòng raw; các đính chính chỉ nằm trong giáo trình/research.

Nguồn: `docs/lecture-08/lecture08.pdf` và `transcript.txt`; SHA-256 trước xử lý trong `inventory.json`. Các mốc dưới đây là khoảng chủ đề, không phải đồng bộ frame chính xác từng hình.

Đối chiếu ngày 16/12/2026 sau khi gom nội dung thành sáu chương. Các liên kết tiểu mục cũ vẫn trỏ đến phần tương ứng.

| Vị trí trong giáo trình | Slide và lời giảng | Phạm vi sử dụng |
| --- | --- | --- |
| [Khi nào cần nhiều Agent?](../../content/lecture-08.md#dinh-huong) | PDF 4–12, 02:44–10:34 | Định nghĩa trong bài giảng và ba quyết định thiết kế. Định nghĩa rộng hơn và ví dụ CSV/JSON là diễn giải. Bối cảnh Navier–Stokes ở phần mở đầu gộp vào research vì không cần cho mạch cơ chế. |
| [Khi nào giữ một Agent?](../../content/lecture-08.md#when) | PDF 11–15, 05:39–16:43 | Đánh đổi giữa làm song song và chi phí phối hợp. Q&A 14:08–14:55 về nhiều ngữ cảnh. Mô phỏng 12/8 phút tự biên soạn. |
| [Kiến trúc điều phối](../../content/lecture-08.md#orchestration) | PDF 16–24, 16:56–24:44 | Bốn cách tổ chức luồng. SVG tự biên soạn, slide 18–21 ở gần lời giải thích. So sánh kết quả slide 23–24 chuyển xuống chương đánh giá. |
| [DyLAN](../../content/lecture-08.md#dynamic) | PDF 25–29, 24:57–29:13 | Hai giai đoạn, xếp hạng khi chạy và ngưỡng dừng đối chiếu paper v2. |
| [Giao tiếp giữa các Agent](../../content/lecture-08.md#communication) | PDF 30–35, 31:06–37:08 | AutoGen và các luồng hội thoại. Message contract JSON tự biên soạn. |
| [Ai tiếp quản yêu cầu?](../../content/lecture-08.md#handoff) | PDF 36–39, 37:17–39:37 | SVG diễn giải đường trả lời người dùng của handoff và Agent-as-tool. |
| [Message board](../../content/lecture-08.md#message-board) | PDF 40–44, 39:45–52:09 | MetaGPT, bảng tin chung và đăng ký sự kiện. Sự cố Hugging Face dẫn tóm tắt điều tra METR. |
| [A2A và MCP](../../content/lecture-08.md#a2a) | PDF 45–49, 52:13–56:10 | Agent Card và Task từ bài giảng. Phản hồi Message hoặc Task đối chiếu đặc tả A2A 1.0. |
| [Phối hợp và quản lý trạng thái](../../content/lecture-08.md#ledger) | PDF 50–56, 56:14–01:00:19 | Magentic-One và Symphony theo bài giảng. Bảng năm loại trạng thái và mô phỏng lease, fencing, xác minh là diễn giải. |
| [Shared memory](../../content/lecture-08.md#shared-memory) | PDF 57–61, 01:00:24–01:04:09 | Ba lớp G-Memory và tra cứu. Hỏi đáp về ngữ cảnh ở 01:07:47–01:09:10. |
| [Tách workspace](../../content/lecture-08.md#isolation) | PDF 62–63, 01:04:14–01:05:11 | Worktree và kiểm tra sau khi ghép. Ví dụ trường id/user_id là diễn giải. |
| [Chia vai trò, tài nguyên](../../content/lecture-08.md#coordination-patterns) | PDF 64–68, 01:05:22–01:07:41 | Chia trách nhiệm, phạm vi sửa mã và thương lượng trước khi thực hiện. |
| [Kubernetes giả lập](../../content/lecture-08.md#kubernetes) | Diễn giải, theo yêu cầu review | Dữ liệu giả lập chỉ đọc về Pod, log và thay đổi cấu hình. Có thông điệp bàn giao và bước đối chiếu bằng chứng. |
| [Chẩn đoán thất bại](../../content/lecture-08.md#failures) | PDF 69–72, 01:09:24–01:11:10 | Ba nhóm MAST, 14 dạng lỗi và kích thước tập trace đối chiếu v3. Bảng dấu hiệu và cách giảm lỗi là diễn giải. |
| [CooperBench](../../content/lecture-08.md#cooperbench) | PDF 73–76, 01:11:10–01:13:53 | Solo/Coop, kiểm thử bản ghép và mẫu phân tích nguyên nhân đối chiếu v2. |
| [Conformity và mục tiêu xung đột](../../content/lecture-08.md#behavior) | PDF 77–82, 01:14:03–01:17:39 | Đọc diễn biến và kết quả cuối từ hình trong slide và phần giới thiệu báo cáo. |
| [Đánh giá hiệu quả](../../content/lecture-08.md#eval) | Diễn giải tổng hợp | Tiêu chí so baseline, nhật ký thử nghiệm và cây quyết định. |
| [Scaling Agent Systems](../../content/lecture-08.md#scaling) | PDF 23–24, trong đoạn 16:56–24:44 | Đối chiếu bài gốc v3, Hình 2 và mục 4.2, nêu tách thay đổi tương đối và điểm phần trăm. |
| [Case study C compiler](../../content/lecture-08.md#compiler) | PDF 83–89, 01:17:46–01:18:26 giới thiệu đọc thêm | Báo cáo gốc hỗ trợ cách nhận việc, GCC oracle, test, chi phí và giới hạn build. |
| [Bài tập tự học](../../content/lecture-08.md#tu-hoc) | Bài tập tự biên soạn | Mười bài có đáp án, từ chọn kiến trúc tới kiểm chứng và ablation. |
| [Nguồn và phạm vi](../../content/lecture-08.md#nguon) | Ghi chú biên soạn | Raw, research, review và glossary. |

## Kiểm kê từng trang và lý do không nhúng

| Trang PDF | Xử lý |
| --- | --- |
| 1 | Đọc text; trang tiêu đề/logistics/overview/recap. Gộp vào định hướng, nhịp chuyển hoặc phạm vi; không lặp ảnh. |
| 2 | Đọc text; trang tiêu đề/logistics/overview/recap. Gộp vào định hướng, nhịp chuyển hoặc phạm vi; không lặp ảnh. |
| 3 | Đọc text; nội dung gộp theo chủ đề trong bảng section phía trên. Không nhúng thêm trang trung gian/lặp hoặc hình chưa đủ giá trị so với trang đã chọn; không suy số liệu từ hình chưa xem. |
| 4 | Đọc text; nội dung gộp theo chủ đề trong bảng section phía trên. Không nhúng thêm trang trung gian/lặp hoặc hình chưa đủ giá trị so với trang đã chọn; không suy số liệu từ hình chưa xem. |
| 5 | Đọc text; trang tiêu đề/logistics/overview/recap. Gộp vào định hướng, nhịp chuyển hoặc phạm vi; không lặp ảnh. |
| 6 | Đọc text; trang tiêu đề/logistics/overview/recap. Gộp vào định hướng, nhịp chuyển hoặc phạm vi; không lặp ảnh. |
| 7 | Đọc text; nội dung gộp theo chủ đề trong bảng section phía trên. Không nhúng thêm trang trung gian/lặp hoặc hình chưa đủ giá trị so với trang đã chọn; không suy số liệu từ hình chưa xem. |
| 8 | Đọc text; nội dung gộp theo chủ đề trong bảng section phía trên. Không nhúng thêm trang trung gian/lặp hoặc hình chưa đủ giá trị so với trang đã chọn; không suy số liệu từ hình chưa xem. |
| 9 | Đọc text; nội dung gộp theo chủ đề trong bảng section phía trên. Không nhúng thêm trang trung gian/lặp hoặc hình chưa đủ giá trị so với trang đã chọn; không suy số liệu từ hình chưa xem. |
| 10 | Nhúng full page tại phần giải thích; đã xem contact sheet. Caption, attribution, PDF page và phóng to có trong giáo trình. |
| 11 | Đọc text; nội dung gộp theo chủ đề trong bảng section phía trên. Không nhúng thêm trang trung gian/lặp hoặc hình chưa đủ giá trị so với trang đã chọn; không suy số liệu từ hình chưa xem. |
| 12 | Đọc text; nội dung gộp theo chủ đề trong bảng section phía trên. Không nhúng thêm trang trung gian/lặp hoặc hình chưa đủ giá trị so với trang đã chọn; không suy số liệu từ hình chưa xem. |
| 13 | Đã render và xem contact sheet; không nhúng vì chọn trạng thái/sơ đồ khác cùng cơ chế hoặc văn bản đã đủ. Asset giữ cho đối chiếu. |
| 14 | Nhúng full page tại phần giải thích; đã xem contact sheet. Caption, attribution, PDF page và phóng to có trong giáo trình. |
| 15 | Đọc text; nội dung gộp theo chủ đề trong bảng section phía trên. Không nhúng thêm trang trung gian/lặp hoặc hình chưa đủ giá trị so với trang đã chọn; không suy số liệu từ hình chưa xem. |
| 16 | Đọc text; nội dung gộp theo chủ đề trong bảng section phía trên. Không nhúng thêm trang trung gian/lặp hoặc hình chưa đủ giá trị so với trang đã chọn; không suy số liệu từ hình chưa xem. |
| 17 | Đọc text; nội dung gộp theo chủ đề trong bảng section phía trên. Không nhúng thêm trang trung gian/lặp hoặc hình chưa đủ giá trị so với trang đã chọn; không suy số liệu từ hình chưa xem. |
| 18 | Nhúng full page tại phần giải thích; đã xem contact sheet. Caption, attribution, PDF page và phóng to có trong giáo trình. |
| 19 | Nhúng full page tại phần giải thích; đã xem contact sheet. Caption, attribution, PDF page và phóng to có trong giáo trình. |
| 20 | Nhúng full page tại phần giải thích; đã xem contact sheet. Caption, attribution, PDF page và phóng to có trong giáo trình. |
| 21 | Nhúng full page tại phần giải thích; đã xem contact sheet. Caption, attribution, PDF page và phóng to có trong giáo trình. |
| 22 | Đã render và xem contact sheet; không nhúng vì chọn trạng thái/sơ đồ khác cùng cơ chế hoặc văn bản đã đủ. Asset giữ cho đối chiếu. |
| 23 | Nhúng full page tại phần giải thích; đã xem contact sheet. Caption, attribution, PDF page và phóng to có trong giáo trình. |
| 24 | Nhúng full page tại phần giải thích; đã xem contact sheet. Caption, attribution, PDF page và phóng to có trong giáo trình. |
| 25 | Đã render và xem contact sheet; không nhúng vì chọn trạng thái/sơ đồ khác cùng cơ chế hoặc văn bản đã đủ. Asset giữ cho đối chiếu. |
| 26 | Nhúng full page tại phần giải thích; đã xem contact sheet. Caption, attribution, PDF page và phóng to có trong giáo trình. |
| 27 | Nhúng full page tại phần giải thích; đã xem contact sheet. Caption, attribution, PDF page và phóng to có trong giáo trình. |
| 28 | Đọc text; nội dung gộp theo chủ đề trong bảng section phía trên. Không nhúng thêm trang trung gian/lặp hoặc hình chưa đủ giá trị so với trang đã chọn; không suy số liệu từ hình chưa xem. |
| 29 | Đọc text; trang tiêu đề/logistics/overview/recap. Gộp vào định hướng, nhịp chuyển hoặc phạm vi; không lặp ảnh. |
| 30 | Đọc text; nội dung gộp theo chủ đề trong bảng section phía trên. Không nhúng thêm trang trung gian/lặp hoặc hình chưa đủ giá trị so với trang đã chọn; không suy số liệu từ hình chưa xem. |
| 31 | Đã render và xem contact sheet; không nhúng vì chọn trạng thái/sơ đồ khác cùng cơ chế hoặc văn bản đã đủ. Asset giữ cho đối chiếu. |
| 32 | Đọc text; nội dung gộp theo chủ đề trong bảng section phía trên. Không nhúng thêm trang trung gian/lặp hoặc hình chưa đủ giá trị so với trang đã chọn; không suy số liệu từ hình chưa xem. |
| 33 | Nhúng full page tại phần giải thích; đã xem contact sheet. Caption, attribution, PDF page và phóng to có trong giáo trình. |
| 34 | Đã render và xem contact sheet; không nhúng vì chọn trạng thái/sơ đồ khác cùng cơ chế hoặc văn bản đã đủ. Asset giữ cho đối chiếu. |
| 35 | Đọc text; nội dung gộp theo chủ đề trong bảng section phía trên. Không nhúng thêm trang trung gian/lặp hoặc hình chưa đủ giá trị so với trang đã chọn; không suy số liệu từ hình chưa xem. |
| 36 | Đọc text; nội dung gộp theo chủ đề trong bảng section phía trên. Không nhúng thêm trang trung gian/lặp hoặc hình chưa đủ giá trị so với trang đã chọn; không suy số liệu từ hình chưa xem. |
| 37 | Nhúng full page tại phần giải thích; đã xem contact sheet. Caption, attribution, PDF page và phóng to có trong giáo trình. |
| 38 | Nhúng full page tại phần giải thích; đã xem contact sheet. Caption, attribution, PDF page và phóng to có trong giáo trình. |
| 39 | Đọc text; nội dung gộp theo chủ đề trong bảng section phía trên. Không nhúng thêm trang trung gian/lặp hoặc hình chưa đủ giá trị so với trang đã chọn; không suy số liệu từ hình chưa xem. |
| 40 | Đọc text; nội dung gộp theo chủ đề trong bảng section phía trên. Không nhúng thêm trang trung gian/lặp hoặc hình chưa đủ giá trị so với trang đã chọn; không suy số liệu từ hình chưa xem. |
| 41 | Nhúng full page tại phần giải thích; đã xem contact sheet. Caption, attribution, PDF page và phóng to có trong giáo trình. |
| 42 | Nhúng full page tại phần giải thích; đã xem contact sheet. Caption, attribution, PDF page và phóng to có trong giáo trình. |
| 43 | Đọc text; nội dung gộp theo chủ đề trong bảng section phía trên. Không nhúng thêm trang trung gian/lặp hoặc hình chưa đủ giá trị so với trang đã chọn; không suy số liệu từ hình chưa xem. |
| 44 | Đọc text; nội dung gộp theo chủ đề trong bảng section phía trên. Không nhúng thêm trang trung gian/lặp hoặc hình chưa đủ giá trị so với trang đã chọn; không suy số liệu từ hình chưa xem. |
| 45 | Đọc text; nội dung gộp theo chủ đề trong bảng section phía trên. Không nhúng thêm trang trung gian/lặp hoặc hình chưa đủ giá trị so với trang đã chọn; không suy số liệu từ hình chưa xem. |
| 46 | Đọc text; nội dung gộp theo chủ đề trong bảng section phía trên. Không nhúng thêm trang trung gian/lặp hoặc hình chưa đủ giá trị so với trang đã chọn; không suy số liệu từ hình chưa xem. |
| 47 | Nhúng full page tại phần giải thích; đã xem contact sheet. Caption, attribution, PDF page và phóng to có trong giáo trình. |
| 48 | Nhúng full page tại phần giải thích; đã xem contact sheet. Caption, attribution, PDF page và phóng to có trong giáo trình. |
| 49 | Đọc text; trang tiêu đề/logistics/overview/recap. Gộp vào định hướng, nhịp chuyển hoặc phạm vi; không lặp ảnh. |
| 50 | Đọc text; nội dung gộp theo chủ đề trong bảng section phía trên. Không nhúng thêm trang trung gian/lặp hoặc hình chưa đủ giá trị so với trang đã chọn; không suy số liệu từ hình chưa xem. |
| 51 | Đọc text; nội dung gộp theo chủ đề trong bảng section phía trên. Không nhúng thêm trang trung gian/lặp hoặc hình chưa đủ giá trị so với trang đã chọn; không suy số liệu từ hình chưa xem. |
| 52 | Đọc text; nội dung gộp theo chủ đề trong bảng section phía trên. Không nhúng thêm trang trung gian/lặp hoặc hình chưa đủ giá trị so với trang đã chọn; không suy số liệu từ hình chưa xem. |
| 53 | Đọc text; nội dung gộp theo chủ đề trong bảng section phía trên. Không nhúng thêm trang trung gian/lặp hoặc hình chưa đủ giá trị so với trang đã chọn; không suy số liệu từ hình chưa xem. |
| 54 | Nhúng full page tại phần giải thích; đã xem contact sheet. Caption, attribution, PDF page và phóng to có trong giáo trình. |
| 55 | Nhúng full page tại phần giải thích; đã xem contact sheet. Caption, attribution, PDF page và phóng to có trong giáo trình. |
| 56 | Đã render và xem contact sheet; không nhúng vì chọn trạng thái/sơ đồ khác cùng cơ chế hoặc văn bản đã đủ. Asset giữ cho đối chiếu. |
| 57 | Đọc text; nội dung gộp theo chủ đề trong bảng section phía trên. Không nhúng thêm trang trung gian/lặp hoặc hình chưa đủ giá trị so với trang đã chọn; không suy số liệu từ hình chưa xem. |
| 58 | Nhúng full page tại phần giải thích; đã xem contact sheet. Caption, attribution, PDF page và phóng to có trong giáo trình. |
| 59 | Đã render và xem contact sheet; không nhúng vì chọn trạng thái/sơ đồ khác cùng cơ chế hoặc văn bản đã đủ. Asset giữ cho đối chiếu. |
| 60 | Nhúng full page tại phần giải thích; đã xem contact sheet. Caption, attribution, PDF page và phóng to có trong giáo trình. |
| 61 | Đọc text; nội dung gộp theo chủ đề trong bảng section phía trên. Không nhúng thêm trang trung gian/lặp hoặc hình chưa đủ giá trị so với trang đã chọn; không suy số liệu từ hình chưa xem. |
| 62 | Đọc text; nội dung gộp theo chủ đề trong bảng section phía trên. Không nhúng thêm trang trung gian/lặp hoặc hình chưa đủ giá trị so với trang đã chọn; không suy số liệu từ hình chưa xem. |
| 63 | Nhúng full page tại phần giải thích; đã xem contact sheet. Caption, attribution, PDF page và phóng to có trong giáo trình. |
| 64 | Đọc text; nội dung gộp theo chủ đề trong bảng section phía trên. Không nhúng thêm trang trung gian/lặp hoặc hình chưa đủ giá trị so với trang đã chọn; không suy số liệu từ hình chưa xem. |
| 65 | Nhúng full page tại phần giải thích; đã xem contact sheet. Caption, attribution, PDF page và phóng to có trong giáo trình. |
| 66 | Nhúng full page tại phần giải thích; đã xem contact sheet. Caption, attribution, PDF page và phóng to có trong giáo trình. |
| 67 | Nhúng full page tại phần giải thích; đã xem contact sheet. Caption, attribution, PDF page và phóng to có trong giáo trình. |
| 68 | Đọc text; trang tiêu đề/logistics/overview/recap. Gộp vào định hướng, nhịp chuyển hoặc phạm vi; không lặp ảnh. |
| 69 | Đọc text; nội dung gộp theo chủ đề trong bảng section phía trên. Không nhúng thêm trang trung gian/lặp hoặc hình chưa đủ giá trị so với trang đã chọn; không suy số liệu từ hình chưa xem. |
| 70 | Đọc text; nội dung gộp theo chủ đề trong bảng section phía trên. Không nhúng thêm trang trung gian/lặp hoặc hình chưa đủ giá trị so với trang đã chọn; không suy số liệu từ hình chưa xem. |
| 71 | Đã render và xem contact sheet; không nhúng vì chọn trạng thái/sơ đồ khác cùng cơ chế hoặc văn bản đã đủ. Asset giữ cho đối chiếu. |
| 72 | Nhúng full page tại phần giải thích; đã xem contact sheet. Caption, attribution, PDF page và phóng to có trong giáo trình. |
| 73 | Đọc text; nội dung gộp theo chủ đề trong bảng section phía trên. Không nhúng thêm trang trung gian/lặp hoặc hình chưa đủ giá trị so với trang đã chọn; không suy số liệu từ hình chưa xem. |
| 74 | Nhúng full page tại phần giải thích; đã xem contact sheet. Caption, attribution, PDF page và phóng to có trong giáo trình. |
| 75 | Nhúng full page tại phần giải thích; đã xem contact sheet. Caption, attribution, PDF page và phóng to có trong giáo trình. |
| 76 | Nhúng full page tại phần giải thích; đã xem contact sheet. Caption, attribution, PDF page và phóng to có trong giáo trình. |
| 77 | Đọc text; nội dung gộp theo chủ đề trong bảng section phía trên. Không nhúng thêm trang trung gian/lặp hoặc hình chưa đủ giá trị so với trang đã chọn; không suy số liệu từ hình chưa xem. |
| 78 | Nhúng full page tại phần giải thích; đã xem contact sheet. Caption, attribution, PDF page và phóng to có trong giáo trình. |
| 79 | Đọc text; nội dung gộp theo chủ đề trong bảng section phía trên. Không nhúng thêm trang trung gian/lặp hoặc hình chưa đủ giá trị so với trang đã chọn; không suy số liệu từ hình chưa xem. |
| 80 | Nhúng full page tại phần giải thích; đã xem contact sheet. Caption, attribution, PDF page và phóng to có trong giáo trình. |
| 81 | Nhúng full page tại phần giải thích; đã xem contact sheet. Caption, attribution, PDF page và phóng to có trong giáo trình. |
| 82 | Đọc text; trang tiêu đề/logistics/overview/recap. Gộp vào định hướng, nhịp chuyển hoặc phạm vi; không lặp ảnh. |
| 83 | Đọc text; nội dung gộp theo chủ đề trong bảng section phía trên. Không nhúng thêm trang trung gian/lặp hoặc hình chưa đủ giá trị so với trang đã chọn; không suy số liệu từ hình chưa xem. |
| 84 | Đọc text; nội dung gộp theo chủ đề trong bảng section phía trên. Không nhúng thêm trang trung gian/lặp hoặc hình chưa đủ giá trị so với trang đã chọn; không suy số liệu từ hình chưa xem. |
| 85 | Đã render và xem contact sheet; không nhúng vì chọn trạng thái/sơ đồ khác cùng cơ chế hoặc văn bản đã đủ. Asset giữ cho đối chiếu. |
| 86 | Nhúng full page tại phần giải thích; đã xem contact sheet. Caption, attribution, PDF page và phóng to có trong giáo trình. |
| 87 | Nhúng full page tại phần giải thích; đã xem contact sheet. Caption, attribution, PDF page và phóng to có trong giáo trình. |
| 88 | Nhúng full page tại phần giải thích; đã xem contact sheet. Caption, attribution, PDF page và phóng to có trong giáo trình. |
| 89 | Đã render và xem contact sheet; không nhúng vì chọn trạng thái/sơ đồ khác cùng cơ chế hoặc văn bản đã đủ. Asset giữ cho đối chiếu. |
| 90 | Đọc text; trang tiêu đề/logistics/overview/recap. Gộp vào định hướng, nhịp chuyển hoặc phạm vi; không lặp ảnh. |
| 91 | Đọc text; trang tiêu đề/logistics/overview/recap. Gộp vào định hướng, nhịp chuyển hoặc phạm vi; không lặp ảnh. |
| 92 | Đọc text; trang tiêu đề/logistics/overview/recap. Gộp vào định hướng, nhịp chuyển hoặc phạm vi; không lặp ảnh. |

## Giới hạn biên tập

Các ví dụ repo/calendar, phép tính budget và bài tập là tự biên soạn, không gán cho Stanford. Tên model và tin thời sự không được dùng làm tình trạng hiện hành nếu chưa có đối chiếu nguồn. Mỗi figure có lời đọc riêng; asset chưa nhúng không được tính là hình hiển thị trong giáo trình.
