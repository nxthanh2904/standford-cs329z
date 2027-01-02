# Lecture 1 — Review sau quy hoạch

## Bản tự học dành cho người mới · 02/01/2027

- Đối chiếu slide và transcript bài 1, gồm ví dụ Apple Remote ở trang 35–36, phần mô hình rút kinh nghiệm và giới hạn khi tóm tắt.
- Mở đầu bằng định nghĩa và tóm tắt lý thuyết. Đưa ví dụ hai ghi chú A, B vào phần vòng lặp và dùng lại khi giải thích công cụ, bộ nhớ, quy trình, kiểm chứng và bài tập. Mô phỏng dùng một ghi chú tổng hợp. Chuyển lịch sử sang phần đọc thêm, gom mốc đối chiếu video và PDF ở cuối bài.
- Đã dựng HTML và chạy kiểm tra lại bằng --check. Cả hai lượt kiểm tra cấu trúc, liên kết và tài nguyên đều đạt trên 15 trang. Kiểm tra toàn vẹn vẫn báo lệch mã băm PDF bài 3. Giữ nguyên dữ liệu gốc.
- Đã thử trên Edge ở chiều rộng 390 và 1366 px. Khi mở phần đọc thêm, chiều rộng trang bằng chiều rộng cửa sổ. Đã thử bốn kịch bản mô phỏng, kiểm tra dự đoán và đặt lại, chạy từng bước và đặt lại vòng lặp, thay đổi số bước tính độ tin cậy, mở và đóng hình bằng bàn phím. Chưa thử với người mới học thực tế.

## Viết lại bài 1 theo hướng đọc độc lập — 31/12/2026

- Phạm vi lượt này chỉ là [bài 1](../../content/lecture-01.md); không sửa nội dung các bài khác. Mục tiêu là viết lại thử nghiệm thành bài học tự đứng được, dựa trên slide và transcript nhưng không kể lại buổi giảng.
- Mở bài bằng tình huống trợ lý AI trả lời tự tin kèm một trang có thể không hề nói điều đó. Thêm ba câu hỏi dẫn dắt (ai chọn bước tiếp theo, bằng chứng đọc nằm ở đâu, hoàn thành có an toàn không) và một lộ trình đọc ngắn. Bỏ ngôn ngữ “giảng viên nói/giảng viên giải thích”, “slide hỏi”, “trong phần hỏi đáp”, “giảng viên lưu ý” khỏi mạch kể.
- Làm rõ chuỗi CoT → ReAct: cả hai câu trả lời trên slide 35 đều sai vì cùng dựa vào tiền đề Apple TV, còn chương trình gốc là Front Row; ReAct sửa truy vấn thành “Front Row (software)” nhờ kết quả tra cứu mới. Bổ sung đoạn phân biệt hallucination với reasoning error và nhấn mạnh CoT một lượt khác ReAct vòng lặp.
- Rà lại các chỗ dễ gây hiểu nhầm: Reflexion không cập nhật weights; memory phân biệt ba loại theo nội dung; tool call đúng schema vẫn cần kiểm tra ý nghĩa và quyền; MCP chuẩn hóa kết nối chứ không tự bảo đảm an toàn; nêu rõ giới hạn của phép tính Reliability. Giữ nguyên cảnh báo 87% trên hình và 86% trong abstract, tỷ lệ hoàn thành giảm 47%, cùng ghi chú phạm vi điều tra METR.
- Giữ 26 hình, toàn bộ ID section/hình, các control của lab trace (`data-practice="trace"`, `#trace-list`, `#reliability-steps`, `#reliability-rate`, `#reliability-result`) và liên kết nguồn. Cập nhật chân bài với ngày rà soát 31/12/2026.
- Kiểm tra tự động: `python scripts/build_site.py` dựng 11 bài, 3 trang knowledge và trang khóa học; lệnh kiểm tra báo `PASS: 15 HTML pages; tags, IDs, local links, anchors and assets`. Cả hai lệnh vẫn dừng ở lỗi toàn vẹn đã biết của `docs/lecture-03/lecture03.pdf` (không liên quan và không chỉnh sửa). Kiểm tra mã nguồn bài 1: 0 lần xuất hiện “giảng viên”; vẫn đủ 15 section ID, 26 hình và các ID tương tác.
- Chưa chạy lại kiểm tra tương tác trong trình duyệt ở lượt này; thay đổi tập trung ở văn bản, còn mã JavaScript và cấu trúc điều khiển của lab được giữ nguyên. Chưa đánh giá độ dễ đọc với người học mới.

## Tóm tắt lý thuyết đầu bài 1

- Thay ba câu hỏi và tình huống tra bài giảng trong phần mở đầu bằng định nghĩa AI Agent, cách chọn bước tiếp theo và vai trò của mô hình ngôn ngữ, bộ nhớ, công cụ. Phần tổng quan nêu mục tiêu phân biệt quy trình định sẵn và đánh giá kết quả. Ví dụ bắt đầu ở phần giải thích cơ chế. Đã gộp câu hỏi trùng về slide 35 trong đoạn so sánh CoT và ReAct.
- Ba liên kết đọc nhanh đến vòng lặp, kiến trúc và lập luận đã được lược khỏi phần mở đầu. Người đọc vẫn tới các phần này qua mục lục. Giữ các mã định danh, đường dẫn nguồn và hình.
- Đã dựng lại trang. 15 trang qua kiểm tra HTML và liên kết. Kiểm tra toàn vẹn PDF bài 3 tiếp tục báo khác mã băm. Kiểm tra tự động trên Edge ở chiều rộng 390 và 1366 px xác nhận phần tóm tắt hiển thị, trang không tràn ngang, nút bắt đầu và liên kết đến nguồn dùng được bằng bàn phím. Kiểm tra hiển thị đoạn dẫn và đề mục trên chế độ in. Chưa khảo sát khả năng đọc hiểu với người học.

## Đặt ý chính lên đầu bài 1 — 30/12/2026

- [Bản đọc thử](../../site/lectures/lecture-01.html#dinh-huong) mở bằng cách Agent chọn bước tiếp theo qua ví dụ tra bài giảng. Ba câu hỏi giúp người học nhận ra ai quyết định, bằng chứng nằm ở đâu và hành động nào cần xin phép. Ví dụ tự biên soạn có nhãn Diễn giải.
- Chuyển phần tự kiểm tra xuống gần cuối phần bài tập, giải thích LLM và Tool trong phần vòng lặp. Gộp hai đoạn trùng ý về số trang và nội dung đã đọc. Đối chiếu với các mục kiến trúc, quy trình và an toàn trong bài. Lượt này chỉ biên tập bài 1 để người dùng xem trước.
- Đã dựng trang và chạy kiểm tra lại. Cả hai lần qua phần HTML trên 15 trang. Kiểm tra toàn kho vẫn báo PDF gốc bài 3 lệch mã băm đã lưu. Đã thử bằng bàn phím trên Edge tự động ở chiều rộng 390 và 1366 px với nút bắt đầu và các liên kết nội trang ở phần định hướng. Đoạn dẫn và ba ý chính hiển thị trong chế độ in. Chưa thử đọc hiểu với người học mới.

## Biên tập cho người mới học AI — 30/12/2026

- Đã sửa [bài 1](../../content/lecture-01.md) theo tình huống tìm đoạn giảng viên so sánh ReAct và CoT. Người học có thể đi theo các liên kết đầu bài để xem vòng lặp, kiến trúc, ví dụ tra cứu và mô phỏng ba lượt. Việc đọc và chạy mô phỏng ngay trên trang chỉ cần trình duyệt.
- Rút ngắn lời giải thích và chú thích hình. Giữ tên phương pháp tiếng Anh kèm cách hiểu qua ví dụ. Chuyển lịch sử chi tiết, ví dụ lập trình, bảng chấm và hướng dẫn Python vào các mục mở theo nhu cầu. Giữ 26 hình, nguồn dẫn và các mốc neo đã có.
- Đã sửa dòng Memory để theo đúng câu hỏi ReAct và CoT. Bài tập 2 có sáu bước mẫu. Đoạn hỏi đáp 37:37 nói về lỗi, đoạn 38:26–39:18 giải thích sự khác nhau giữa hai phương pháp. Phần thực hành phân biệt mã ghi chú với nội dung đã đọc, lý do dừng với bằng chứng. Các nút, phản hồi dự đoán và đáp án trên giấy dùng cùng cách gọi.
- Đối chiếu có chọn lọc lời giảng và nội dung trích từ slide, gồm trang 30, 35–36, 55–56, 62 và 67. Đọc lại kịch bản tương tác và mã bài thực hành. Ở trạng thái mặc định, số từ tách theo khoảng trắng trong phần văn bản hiển thị của main giảm từ khoảng 11.500 xuống khoảng 5.800. Số này tính cả tiêu đề và chú thích, bỏ qua phần đang thu gọn. Đây là phép đo độ dài, chưa có thử nghiệm đọc hiểu với người mới học.
- Lệnh dựng trang và kiểm tra HTML đều qua phần thẻ, ID, liên kết nội bộ, điểm neo và tài nguyên trên 15 trang. Cả hai dừng ở bước kiểm tra toàn vẹn do PDF bài 3 khác mã băm trong danh mục. Kiểm tra riêng SHA-256 của hai tệp gốc và 26 hình bài 1 đều khớp danh mục. Tài liệu gốc và danh mục đối chiếu được giữ nguyên.
- Đã thử trên Edge chạy tự động qua tệp cục bộ ở chiều rộng 390 và 1366 px. Đã kiểm tra bốn kịch bản, dự đoán, đặt lại, vòng lặp, thanh chỉnh số bước, mở mục đọc thêm và phóng to hình bằng bàn phím. Không thấy tràn ngang toàn trang khi mở các mục hoặc lỗi JavaScript. Đã thử phóng to cả 26 hình và đóng bằng Escape ở màn hình lớn. Chưa nghe lại âm thanh, kiểm tra trình đọc màn hình hoặc bản in trong lượt này.

## Rà soát ngôn ngữ và trọng tâm bài 1 — 29/12/2026

> Ghi chú bên dưới phản ánh bản trước khi sửa. Xem kết quả biên tập ở đầu tệp.

**Nhận xét chung.** Người biết lập trình nhưng mới học AI có thể theo được vòng lặp khi nhìn thấy kết quả của từng thao tác. Đoạn đổi truy vấn từ “Front Row” sang “Front Row (software)” cho thấy chính xác thông tin nào khiến mô hình đổi hướng. Đoạn về báo cáo tuần cũng giúp người đọc tự phân biệt quyền đọc lịch với quyền chia sẻ thông tin. Nên giữ cả hai ví dụ. Mạch bài khó theo hơn khi nhiệm vụ đổi giữa chừng, khi nhiều thuật ngữ xuất hiện trước ví dụ và khi hướng dẫn thực hành dùng một từ cho hai đối tượng khác nhau.

### Ưu tiên sửa trước khi người học tự làm bài

1. **Giữ một câu hỏi xuyên suốt.** [Đề bài](../../content/lecture-01.md#agent-la-gi) và [mô phỏng](../../content/lecture-01.md#reasoning) yêu cầu so sánh ReAct với CoT. Trong [bảng kiến trúc](../../content/lecture-01.md#kien-truc), dòng Memory lại ghi “còn thiếu phần giải thích Reflexion” (dòng 153). Người đọc có thể hiểu rằng cần học thêm phương pháp thứ ba mới trả lời được. Đề xuất “Đã đọc slide 35–37. Cần tìm đoạn giảng viên giải thích vì sao ReAct có thể đổi bước sau khi nhận kết quả tìm kiếm.” Câu này giải thích luôn vì sao bước sau là mở transcript ở 38:26–39:18.
2. **Phân biệt mã định danh với nội dung tài liệu.** [Lab tương tác](../../content/lecture-01.md#lab-agent-trace) dùng “mã nguồn” ở đề và đáp án (dòng 704, 728), cả thông báo lỗi trong [kịch bản](../../site/assets/js/practice-labs.js#L21) cũng dùng từ này. Người lập trình dễ nghĩ mình sắp đọc source code. Đề xuất “Ở lượt đầu, `search()` trả về mã định danh của ghi chú, chẳng hạn `fixture:comparison`. Ở lượt sau, `read()` mới trả về nội dung ghi chú.” Sửa thông báo thành “Chưa có mã định danh của ghi chú. Hãy gọi search trước.” Đáp án cho tình huống lặp có thể viết “Cả ba lượt đều trả về cùng một mã. Mô hình đã dùng hết lượt mà chưa đọc ghi chú.”
3. **Cho người học một mẫu đúng quy cách.** [Bài tập 2](../../content/lecture-01.md#thuc-hanh) yêu cầu 6–8 bước nhưng gợi ý nối chín cụm bằng mũi tên, xen lẫn hành động, kết quả và quyết định (dòng 663–665). Người học khó biết cách đếm. Mốc 37:37 mở câu hỏi về hallucination và lỗi suy luận. Đoạn so sánh trực tiếp bắt đầu ở 38:26. Đề xuất quy ước mỗi bước là một hàng gồm Action, Observation và quyết định tiếp theo. Có thể dùng sáu hàng dưới đây cho phần đáp án. Đây là ví dụ tự soạn, kết quả tìm kiếm được giả định.

| Action | Observation | Quyết định tiếp theo |
| --- | --- | --- |
| Tìm “ReAct” trong slide | Có ví dụ ở trang 35–36 | Đọc lời giải CoT trước |
| Đọc trang 35 | Lời giải giả định chương trình là Apple TV | Xem ReAct kiểm tra giả định đó thế nào |
| Đọc trang 36 | Kết quả đầu cho biết tên Front Row, lần tra tiếp trả về nhiều tên gần giống | Xem truy vấn đã được sửa ra sao |
| Đọc kết quả của truy vấn “Front Row (software)” | Tìm thấy thông tin về các phím chức năng | Tìm lời giải thích của giảng viên về vòng lặp |
| Mở transcript ở 37:37 | Câu hỏi đang bàn về cách phân loại lỗi | Đọc tiếp đến câu hỏi so sánh hai phương pháp |
| Đọc 38:26–39:18 | Trong ví dụ, CoT trả lời trong một lượt, ReAct có thể dùng kết quả mới để đổi hành động | Viết so sánh, dẫn slide 35–36 và đoạn hỏi đáp vừa đọc |

### Đưa ý chính lên trước

- **Mở bài** (dòng 20, 34, 44, 76, 80, 452). Câu hỏi “ai chọn bước tiếp theo?” đáng giữ. Hai hướng dẫn đọc đang gợi ý vừa bỏ qua lịch sử vừa đi tuần tự. Gộp thành một chỉ dẫn ngay sau câu hỏi. Đề xuất “Lần đầu, hãy theo dõi Agent đọc tài liệu. Nếu tìm lần đầu chưa thấy kết quả, ai chọn cách tìm tiếp? Đọc phần khái niệm, kiến trúc và ví dụ ReAct, rồi thử dự đoán một lượt trong lab. Bạn có thể quay lại phần lịch sử sau.” Đưa ví dụ mười tool và hai tool đến gần câu hỏi. Giữ bảng Workflow và Agent để tra cứu sau.
- **Thuật ngữ** (dòng 76, 118, 162, 199, 209, 229). Người đọc gặp CoT và ReAct khi nhận nhiệm vụ, rồi gặp Harness trong phần lịch sử trước khi biết vai trò của nó. Có thể mở bằng “Hãy so sánh hai cách trả lời. Với Chain-of-Thought (CoT) trong ví dụ này, mô hình lập luận dựa trên thông tin đã có. Với ReAct, mô hình có thể tra cứu, xem kết quả rồi quyết định có cần tìm tiếp hay không.” Khi nhắc Harness lần đầu, thêm “phần mềm điều phối vòng lặp và thực thi công cụ”. Giữ phạm vi “trong ví dụ này” khi nói về số lượt.
- **Thực thi và đánh giá** (dòng 416–435, 565–579, 631). Sau ví dụ đường dẫn đúng kiểu nhưng vượt quyền, bài chuyển nhanh qua timeout, budget, trace, idempotency và retry. Giữa giải thích độ tin cậy và ví dụ an toàn lại có bảng bảy chỉ số. Nên giữ câu hỏi “được phép đọc file này không?” ngay bên ví dụ, nối phần Reliability với báo cáo tuần, rồi đưa chi tiết thử lại và bảng chỉ số vào mục đọc sâu cạnh bài tập tương ứng. Dùng ba câu hỏi ngắn để kết đoạn “Đã đọc đúng tài liệu chưa? Chạy lại có ổn định không? Có chia sẻ thông tin vượt quyền không?”

### Chỉnh câu, chú thích và đáp án

| Vị trí trong bản đã đọc | Điểm vướng | Cách viết đề xuất |
| --- | --- | --- |
| Dòng 40, “vẽ lại cơ chế bằng lời” | Hai yêu cầu trộn trong một động từ | “Đóng tài liệu, vẽ lại vòng lặp rồi giải thích từng bước bằng lời của bạn.” |
| Dòng 173, ba nhãn kết quả | Người học dễ tưởng Harness trả cả ba trạng thái | “Đọc lý do dừng trước. Mô hình đã trả lời (`model_finished`) hay đã hết lượt (`budget_exhausted`)? Sau đó, dùng tiêu chí của bài tập để chấm xem câu trả lời có đạt yêu cầu (`task_success`) hay không.” |
| Dòng 288 và 296, hướng dẫn đọc hình | Phải vừa dịch tên đá vừa kiểm tra phép tính | “Có 175 viên kim cương. Số hồng ngọc ít hơn số kim cương 35 viên. Số ngọc lục bảo gấp đôi số hồng ngọc. Hãy tính tổng rồi đối chiếu với từng Agent.” Để phép cộng kiểm tra ở hình sau. |
| Dòng 433, “chưa chứng minh một thao tác ghi chưa xảy ra” | Hai lần phủ định che mất tình huống thực tế | “Khi hết thời gian chờ, ứng dụng vẫn chưa biết dịch vụ đã lưu bài hay chưa. Hãy kiểm tra trạng thái trước khi gửi lại.” |
| Dòng 565, “rubric do repo đề xuất”, “khả năng báo bất định” | Từ ngữ hướng về người biên soạn, khó hình dung hành vi cần chấm | “Dùng bảng tiêu chí (rubric) sau để chấm câu trả lời. Khi slide và transcript mâu thuẫn, Agent có chỉ ra hai chỗ khác nhau và nói rõ điều gì còn chưa chắc chắn không?” |
| Dòng 593, “đọc cùng đối chiếu metric ngay dưới” | Chú thích khiến người đọc phải tự đoán đại lượng đang đo | “Con số 87% trên slide nói về tỷ lệ tấn công thành công. Xem phần đối chiếu bên dưới để phân biệt việc nhấp vào cửa sổ bật lên với việc làm hỏng nhiệm vụ.” |
| Dòng 684–690, hướng dẫn lab Python | Nhiều tên trường và chi tiết triển khai xuất hiện trước thao tác đầu tiên | Đặt câu “Nếu chỉ có hai lượt, mô hình đã đọc được ghi chú chưa? Còn lượt nào để trả lời?” ngay trước khi chạy. Đưa phần adapter và cách lưu trace vào gợi ý. |

### Phạm vi đối chiếu

Đã đọc toàn bộ [nguồn bài 1](../../content/lecture-01.md), gồm chú thích, câu hỏi, đáp án, lab và thuật ngữ. Đối chiếu có chọn lọc [slide trích xuất](slides-extracted.md) trang 30, 35–36, 56, [transcript sạch](transcript-clean.md) 37:37–39:18 và 56:30–56:58, [kịch bản tương tác](../../site/assets/js/practice-labs.js#L16) và [lab Python](../../labs/lecture-01/mini_agent.py#L14). Số dòng theo bản được rà soát. Các đề xuất đang chờ biên tập. Đây là đánh giá qua văn bản, chưa đo mức hiểu với người học thực tế, chưa nghe lại audio hoặc chạy thử giao diện trong lượt này.

## Tích hợp Engineering Extension — 11/12/2026

- Đã đọc và đối chiếu cả bốn file contribution do người dùng cung cấp với giáo trình hiện tại. Tích hợp có chọn lọc vào `content/lecture-01.md`: Harness và trạng thái dừng, memory lifecycle, authorization/timeout/retry/idempotency, Hybrid, rubric Evals, calculator p^n và Bài tập 4. Không thêm trang HTML độc lập hoặc lặp lại phần Reasoning đã có.
- Các mục mới dùng nhãn Diễn giải, Nghiên cứu bổ sung hoặc Bài tập tự học. Giữ ví dụ xuyên suốt Agent học tài liệu; fixture lab là diễn giải giả lập, không gán cho Stanford. Nguồn bổ sung và phạm vi đọc ghi trong research; không đọc lại toàn bộ raw hoặc nghe lại video ở lượt này.
- Tạo `labs/lecture-01/mini_agent.py` và README: giữ ghi nhận gói contribution, đổi tình huống PostgreSQL sang search/read ghi chú. Sửa shallow copy bằng deepcopy; chặn decision chứa cả tool/final; xử lý lỗi model, giữ trace yêu cầu bị từ chối và tool lỗi; kiểm tra budget và ghi rõ budget đếm lượt model, gồm final.
- Đã chạy luồng mặc định: hai tool calls search/read, ba model calls, trạng thái model_finished. Chạy 10 unittest đều qua, gồm không thực thi tool bị từ chối, arguments không hợp lệ, budget, decision sai dạng, lỗi model/tool, adapter sửa nested history và final không có bằng chứng. Không coi test này là đo chất lượng LLM hay chống prompt injection.
- Build và `--check` qua: 2 HTML, cấu trúc, IDs, local links/anchors/assets và SHA-256 của 20 raw/ảnh. Build lặp lại cho cùng bytes toàn bộ site. Dùng Python 3.12 tạm và Markdown đã có ngoài repo (run_build.py nạp packages); lệnh Python trực tiếp ban đầu chưa tìm thấy Markdown trong môi trường portable, không phải lỗi nội dung build.
- Kiểm tra Edge headless/CDP mở file trực tiếp: giữ 14 section và 16 figure slide; không tràn ngang ở 1440/390/320px. Calculator mặc định 35.85%, đổi bằng ArrowRight, cập nhật output; kiểm tra 0%, 100% và xác suất nhỏ hiển thị `< 0.01%`. Đã đổi cả hai tham số, kích hoạt cập nhật qua input event của xác suất và kiểm tra lại demo ReAct next/reset cùng dialog phóng to hình.
- Đã xem screenshot calculator/Evals desktop và mobile; sửa CSS kế thừa `.js-only` khiến controls ban đầu xếp ngang, kiểm tra lại sau sửa. Kiểm tra no-JS: ẩn sliders, giữ kết quả mặc định, noscript và nội dung lab. Print media ẩn controls, giữ kết quả. Đường dẫn tải lab được kiểm tra trong DOM; file đích được builder xác nhận tồn tại, chưa thử luồng tải file qua browser.
- Giới hạn: chưa kiểm tra browser khác, screen reader hay PDF in thực tế. Lab chỉ có allowlist cho tool không arguments; chưa có timeout, retry, memory qua phiên, authorization theo danh tính hoặc evaluator độc lập. Không gọi API, không đo benchmark/cost/latency thực tế. Screenshot và script browser lưu tạm ngoài repo.

## Cập nhật giao diện trang chủ — 11/12/2026

Bổ sung sau phản hồi điều hướng: template bài học có nút “Về mục lục khóa học” ngay trên tiêu đề, hiện ở cả desktop/mobile và dẫn tới `../index.html`. Nút là liên kết HTML dùng được khi tắt JavaScript, ẩn khi in. Đã build và kiểm tra liên kết bằng builder; chưa kiểm tra riêng thay đổi nhỏ này bằng trình duyệt.

- Áp dụng skill `frontend-design`: giao diện xanh cobalt/trắng, sơ đồ Agent loop làm điểm nhấn, danh mục dạng hàng và phần hướng dẫn tự học. Chỉ trang chủ dùng `home.css` và `home.js`; nội dung và giao diện trang bài 1 giữ nguyên.
- Tách nguồn trang chủ thành `scripts/templates/index.html`; builder sinh danh mục từ giáo trình và thư mục raw, không tạo trang học cho bài chưa biên soạn. Chỉ hiện link raw khi file tồn tại.
- Chuyển động dùng CSS và Web Animations API có sẵn, không phụ thuộc CDN. Hiệu ứng mở trang/vòng tín hiệu hữu hạn; đổi bước phát animation ngắn, hủy animation trước khi đổi bước tiếp và khi giảm chuyển động. Không lưu dữ liệu trình duyệt.
- Build và `--check` qua: 2 HTML, cấu trúc, IDs, liên kết/anchors/assets và SHA-256 của 20 raw/ảnh. Build lặp lại cho cùng bytes toàn bộ site; JS qua `node --check`; `git diff --check` không có lỗi khoảng trắng.
- Kiểm tra Edge headless bằng CDP khi mở file trực tiếp: chiều rộng 1440, 820, 540, 390 và 320px đều không tràn ngang. Đã xem screenshot toàn trang desktop 1440px và mobile 390px; sửa khoảng cách bộ đếm bài trên mobile sau khi xem.
- Tương tác thực qua trình duyệt: chọn trực tiếp ba bước, nút bước tiếp và quay vòng; Tab tới nút kế và Enter kích hoạt; chỉ một nút có `aria-pressed=true`. Với `prefers-reduced-motion`, tín hiệu bị ẩn và animation core dừng. Khi tắt JavaScript, nội dung chính và giải thích dự phòng vẫn hiện. Kiểm tra CSS print được áp dụng và ẩn nút hành động.
- Giới hạn: chưa kiểm tra các browser khác, screen reader hoặc bản PDF in thực tế. Screenshot lưu tạm ngoài repo, không phải tài liệu nguồn. Các kiểm tra lần này không phải rà soát lại nội dung bài giảng.

## Phạm vi

Đã chuyển dự án từ một HTML lớn ở root sang nguồn giáo trình Markdown và site tĩnh. Nội dung tiếng Việt, thuật ngữ English, 14 phần, Q&A, bài tập, 16 hình slide và khả năng đọc offline được giữ. Bài 2 chỉ chuyển raw; chưa được đọc/bóc tách để biên soạn.

## Chứng cứ và kiểm tra

- Bốn file raw của bài 1 và 2 được so SHA-256 trước/sau chuyển vị trí, bytes không đổi. Ánh xạ trong [raw-source-manifest.json](../raw-source-manifest.json).
- 16 JPEG được giải mã trực tiếp từ Base64 cũ thành assets, không render/nén lại. Mỗi ảnh có SHA-256 và tọa độ cắt trong [slide-crops.json](slide-crops.json).
- [transcript-clean.md](transcript-clean.md): 587 đoạn có lời và timestamp, giữ các chương; loại nội dung trang YouTube ngoài bài giảng và tiền tố hiển thị thời gian tiếng Việt. Chưa sửa hết lỗi ASR; cần dùng source map khi biên soạn lại.
- [slides-extracted.md](slides-extracted.md): văn bản 71 trang. Hình slide không thể thay thế bằng text extraction; các phần hình quan trọng đã được xem trong bước biên soạn trước.
- Build Markdown sinh lại trang bài học và mục lục. Kiểm tra cấu trúc HTML, IDs, local links, anchors, CSS/JS/images và SHA-256 bằng `scripts/build_site.py --check`.
- Build lần hai trên cùng đầu vào cho cùng bytes của toàn bộ file trong site.
- Đã kiểm tra 31 liên kết Markdown nội bộ, 14 section bài học và đủ 16 figure slide sau khi chuyển.
- Đã chạy chế độ `--check` riêng sau build: hai trang HTML và SHA-256 của 20 file raw/ảnh đều qua.
- Đã xem screenshot trang mục lục và trang bài học trên Edge. Với viewport desktop 1440px có đủ 14 section và 16 hình; với mobile emulation 390px, document không tràn ngang và mục lục ban đầu thu gọn. Code dài cuộn trong vùng riêng.
- Đã kiểm tra tương tác trên Edge: mở/đóng dialog ảnh; demo ReAct chuyển bước và reset đúng trạng thái. Không coi những kiểm tra này là bảo đảm trên mọi browser.
- Môi trường hiện tại không có Python hoạt động trên PATH; dùng Python 3.12 tạm thời ngoài repo với Markdown 3.11.4 để chạy đúng script build/kiểm tra đã lưu. Người biên soạn trên máy khác dùng hướng dẫn cài trong README.

## Quyết định nội dung giữ nguyên

- Không trình bày những con số từ chart như leaderboard hiện hành.
- Giữ chú thích phân biệt Attack Success và Task Success ở ví dụ pop-up.
- Giữ phân biệt Reflexion với cập nhật weights và Knowledge Distillation.
- Nguồn nghiên cứu vẫn giữ phạm vi đọc đã ghi trước đó: paper ở mức abstract/metadata; không phát sinh xác minh sâu hơn chỉ do chuyển thư mục.

## Giới hạn

- Kiểm tra tĩnh không chứng minh mọi tương tác đúng trong mọi browser. Screenshot desktop/mobile chỉ cho phép đánh giá phần hiển thị được chụp.
- Không thực hiện thí nghiệm benchmark, gọi API hoặc huấn luyện mô hình.
- Raw đã chuẩn hóa đường dẫn theo yêu cầu; không nên đổi tên thêm trong các bước biên soạn thông thường.
- Hai thư mục raw cũ đã được gỡ sau khi xác minh chúng rỗng; thao tác không đệ quy và giới hạn trong workspace. Thư mục `docs/lec2/` rỗng sẵn có được giữ lại, không thuộc nguồn đã chuyển.


## Cập nhật liên kết — 12/12/2026

- Bỏ liên kết transcript khỏi bài học và template/builder, giữ nguyên file nguồn. README bỏ liên kết transcript trong bảng bài học.
- Thêm video YouTube do người dùng cung cấp vào nhóm nút đầu bài và phần nguồn. URL giữ nguyên video ID, bỏ tham số feature.
- Build và --check PASS: 3 trang HTML, local links/anchors/assets hợp lệ, SHA-256 của 40 file raw/ảnh đúng. Build lặp ở lượt bỏ transcript cho kết quả giống hệt.
- HTMLParser xác nhận hai liên kết video đúng ID ở mỗi bài và không còn liên kết transcript.
- Chưa phát video hoặc kiểm tra giao diện bằng trình duyệt trong các lượt chỉnh liên kết này.


## Review nội dung và tăng sử dụng slide — 12/12/2026

- Rà mạch cơ chế, ví dụ, sự phân biệt nội dung nguồn/diễn giải và giới hạn; chi tiết lựa chọn hình và các điểm kỹ thuật cần giữ đúng ở [slide-usage-review.md](slide-usage-review.md). Đây là review theo học liệu trong repo, không xác minh lại toàn bộ nghiên cứu ngoài hoặc audio.
- Bài hiện có 26 hình. Hình mới có hướng dẫn đọc và câu hỏi; mọi hình, cả cũ lẫn mới, có kích thước, alt, nút phóng to và link tới đúng trang PDF. Giữ bytes ảnh cũ và raw.
- Build/--check PASS: 3 HTML, local links/anchors/assets, SHA-256 của 67 raw/ảnh. Kiểm tra metadata của từng figure, không còn transcript href; render/build lặp không đổi. Script render và script chuẩn bị nguồn parse được.
- Edge headless: tải/giải mã và mở/đóng đủ 26 ảnh; đóng bằng nút hoặc Escape; Enter mở ảnh mới và focus quay về nút sau đóng. Không có JS page error. Không tràn ngang ở 360/390/768/1440px; đã xem screenshot mẫu desktop 1440px và mobile 390px (bài 1: Semantic Memory; bài 2: Attention).
- Tắt JavaScript: hình mới và hướng dẫn vẫn hiển thị. CSS print: hình còn hiển thị, nút phóng to ẩn. Chưa xuất/rà từng trang PDF in; chưa thử screen reader hoặc trình duyệt khác Edge. Kết quả có cấu trúc ở [slide-browser-review.json](slide-browser-review.json).
- Thêm quy tắc lựa chọn, vị trí, cách giải thích và kiểm tra slide trong CLAUDE.md; authoring.md dẫn tới quy tắc này.

## Review ngôn ngữ cho dev chưa chuyên AI — 13/12/2026

- Đọc phần thuyết minh, bảng, chú thích hình, câu hỏi và đáp án trong cả 14 phần, theo đối tượng dev biết API/file/tests nhưng chưa học AI chuyên sâu. Bản cũ nhìn chung có mạch ví dụ rõ, nhưng dùng Modeling, Observation, Reward, Harness và nhiều từ khác trước khi giải thích.
- Thêm điểm bắt đầu cho người mới: LLM, Prompt, Context, Tool và phân biệt mô hình đề xuất với code thực thi. Hướng dẫn theo ví dụ Agent học tài liệu; phần lịch sử và nghiên cứu có thể đọc lại sau.
- Viết lại các đoạn về Memory lifecycle, Self-consistency, Reflexion, Tool Call, rubric Evals và lab bằng thao tác cụ thể. Giải thích các từ như heuristic, allowlist, timeout, budget, trace, fixture; thêm nghĩa tiếng Việt cho các tiêu đề rủi ro.
- Ví dụ trước/sau: “linguistic feedback và memory … RL cập nhật weights” → phản hồi bằng ngôn ngữ và thông tin lưu lại, phân biệt thay context với cập nhật tham số. “Claim có nguồn thực sự hỗ trợ / tổng claim…” → số nhận định được nguồn hỗ trợ / tổng nhận định cần bằng chứng.
- Giữ rõ: Workflow/Agent khác quyền quyết định luồng; yêu cầu gọi tool chưa phải thao tác thành công; model kết thúc khác nhiệm vụ đạt rubric; phản hồi của Reflexion không mặc nhiên là huấn luyện weights.

### Kiểm tra sau biên tập

- Build sinh 7 HTML và bước kiểm tags/IDs/local links/anchors/assets đạt. Cả build và `--check` vẫn thoát lỗi ở SHA-256 của `docs/lecture-03/lecture03.pdf` so với manifest đã có; không cập nhật hash để bỏ qua sai khác.
- Đối chiếu với bản chụp nguồn trước lượt này: IDs, đường dẫn/kích thước ảnh, toàn bộ code fences, khối pre/công thức và nội dung code inline cũ được giữ; một số alt/caption được sửa ngôn ngữ. Tất cả liên kết nguồn HTML cũ vẫn còn. Cả 6 raw giữ nguyên bytes; kiểm độc lập 110 mục trong manifest có 109 khớp, chỉ PDF nêu trên sai khác.
- Edge headless qua `file://`: đủ sections/hình (bài 1: 14/26, bài 2: 15/37, bài 3: 18/41); không tràn ngang toàn trang ở 360/390/768/1440px. Enter trên mọi link mục lục tới đúng ID. Mỗi bài thử một viewer bằng Enter/Escape và kiểm focus quay về nút; thử mở/đóng một khối đáp án bằng bàn phím. Lượt này không thử lại toàn bộ 104 viewer.
- Kiểm demo vòng lặp bài 1 (bước tiếp/reset), bài 2 (Top-k, Top-p, lấy mẫu/reset; KV mặc định 4 GiB, gấp đôi N ra 8 GiB rồi reset). Không có JS page error.
- Tắt JavaScript: nội dung các phần còn và không tràn ở 390px; nút viewer ẩn. CSS print ẩn sidebar và giữ article. Build lặp giữ nguyên toàn bộ HTML; `git diff --check` không có lỗi whitespace.
- Đã xem screenshot hướng dẫn đọc trên mobile của cả ba bài, lưu tạm trong `%TEMP%/cs329z-language-review/`. Kết quả máy đọc được ở [language-review-2026-12-13.json](../language-review-2026-12-13.json).

### Phạm vi và giới hạn

Đây là lượt biên tập ngôn ngữ toàn bài, không phải đọc lại toàn bộ PDF/audio hoặc kiểm chứng lại mọi nguồn ngoài. Các giải thích thêm được gắn nhãn Diễn giải; không bổ sung benchmark hoặc coi ví dụ là kết quả chạy model thật. Chưa thử nghiệm đọc hiểu với dev thực tế, chưa kiểm screen reader/trình duyệt khác Edge hay rà từng trang PDF in.


## Lab tương tác offline — 14/12/2026

Theo dấu model input, tool calls và transcript với bốn script cố định; budget 3 đếm cả final. Kiểm dự đoán và reset. Đã sinh HTML và thử tương tác trên Edge qua file://, reset/bàn phím, 360/390/768/1440px, phần đọc khi tắt JavaScript và controls ẩn ở print media. Mỗi bài thử lại một viewer bằng Enter/Escape; không rà toàn bộ hình/demo cũ. Chi tiết ở [review ba lab](../practice-labs-review-2026-12-14.md) và [JSON kiểm trình duyệt](../practice-labs-review-2026-12-14.json). Kiểm tags/IDs/liên kết/assets đạt; integrity vẫn báo PDF Lecture 3 lệch manifest như đã ghi trước, raw/manifest giữ nguyên. Chưa thử screen reader, model thật, người học thực tế hoặc rà từng trang PDF in.
