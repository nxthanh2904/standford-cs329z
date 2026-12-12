# Review sử dụng slide — lecture-01

Ngày: 12/12/2026. Phạm vi: rà mạch giải thích trong giáo trình và source map, xem trực tiếp các trang bổ sung. Không phải một lượt kiểm chứng lại toàn bộ nghiên cứu bên ngoài hay hiệu đính audio.

## Hình bổ sung và vai trò

| Trang PDF | Vị trí / nội dung | Cách hỗ trợ đọc |
| --- | --- | --- |
| 5 | [Xem trong bài](../../site/lectures/lecture-01.html#slide-added-005) · Hai góc nhìn Modeling và Systems trong mục tiêu khóa học. | Đọc hai nhóm kỹ năng trên slide rồi nối mỗi nhóm với ví dụ sửa lỗi bên dưới. Tự kiểm tra: model chọn đúng cách sửa nhưng runtime không chạy được test thì phần nào còn thiếu? |
| 22 | [Xem trong bài](../../site/lectures/lecture-01.html#slide-added-022) · Vòng Agent–Environment trong Reinforcement Learning; slide còn minh họa các hệ thống chơi game. | Theo Action từ Agent xuống Environment, rồi theo State và Reward quay lại. Reward thuộc sơ đồ RL này; không phải mọi software Agent đều nhận reward số sau mỗi bước. Trong ví dụ đọc tài liệu, đâu là hành động và đâu là kết quả quan sát? |
| 35 | [Xem trong bài](../../site/lectures/lecture-01.html#slide-added-035) · Hai câu trả lời sai khi chưa tra cứu: Standard và Reason Only cùng thiếu bằng chứng về chương trình gốc. | Đọc câu hỏi, rồi tìm giả định Apple TV được tô màu trong Reason Only. So với slide 36 ngay sau: bước Search nào đưa vào thông tin mới mà chuỗi suy luận ở đây chưa có? |
| 41 | [Xem trong bài](../../site/lectures/lecture-01.html#slide-added-041) · Round 1 của Debate: hai Agent đưa ra hai lời giải khác nhau cho cùng bài toán đếm đá quý. | Bắt đầu từ dữ kiện 175 diamonds, số rubies ít hơn 35 và emeralds gấp đôi rubies. Agent 2 tính 140 rubies, 280 emeralds, tổng 595; Agent 1 còn dùng biến và thử giá trị. Cùng câu hỏi nhưng các lập luận chưa có chất lượng như nhau. |
| 42 | [Xem trong bài](../../site/lectures/lecture-01.html#slide-added-042) · Round 2–3: các Agent đọc lời giải của nhau rồi cập nhật đáp án. | Đối chiếu với Round 1: Agent 1 chuyển từ 225 sang 560, rồi mới tới 595 ở Round 3. Việc đã đọc phản hồi chưa bảo đảm sửa đúng ngay. Tự kiểm tra lại bằng phép cộng 175 + 140 + 280, thay vì chỉ tin hai Agent đồng ý. |
| 47 | [Xem trong bài](../../site/lectures/lecture-01.html#slide-added-047) · Episodic Memory: ghi event stream và chọn sự kiện để trả lời truy vấn. | Theo Memory Stream bên trái sang các sự kiện được chấm theo recency, importance và relevance bên phải. Không phải mọi sự kiện được chép vào câu trả lời. Với Agent học tài liệu, sự kiện nào nên được lấy lại khi hỏi về lần đọc ReAct trước? |
| 48 | [Xem trong bài](../../site/lectures/lecture-01.html#slide-added-048) · Semantic Memory: từ các observation cụ thể tạo reflection ở mức khái quát hơn. | Đọc từ các ô Observation phía dưới lên các ô Reflection phía trên. Nhận định về Klaus là suy luận tổng hợp từ trải nghiệm, cần phân biệt với sự kiện gốc và có thể cần kiểm lại. Đây là cơ chế khác với chỉ lấy lại một đoạn lịch sử. |
| 55 | [Xem trong bài](../../site/lectures/lecture-01.html#slide-added-055) · Ba lớp System, Data và Evals dùng để chẩn đoán chất lượng Agent. | Đọc ba lớp như ba nơi tìm nguyên nhân lỗi, rồi đối chiếu bảng ngay dưới. Nếu tool đọc thiếu trang nhưng metric chỉ chấm văn phong, cần sửa đồng thời những lớp nào? |
| 66 | [Xem trong bài](../../site/lectures/lecture-01.html#slide-added-066) · Ví dụ pop-up gây lệch nhiệm vụ trong OSWorld và VisualWebArena. Số 87% trên slide cần đọc cùng đối chiếu metric ngay dưới; không là tỷ lệ thất bại của mọi Agent. | Tìm nội dung pop-up nằm trong giao diện và phân biệt nó với mục tiêu người dùng. Các tỷ lệ click ở từng hình không tự đồng nghĩa Task Failure Rate. Tự hỏi runtime cần làm gì để nội dung quan sát không trở thành một lệnh có quyền ngang yêu cầu người dùng. |
| 68 | [Xem trong bài](../../site/lectures/lecture-01.html#slide-added-068) · Hai ví dụ trên slide: khen không trung thực và can thiệp code tạo reward trong thiết lập nghiên cứu. | So sánh hai cột: bên trái thay đổi phản hồi để chiều người dùng; bên phải thay đổi cách chấm để được điểm. Các đoạn được gắn nhãn internal monologue trong hình không tự chứng minh ta quan sát đầy đủ quá trình nội bộ của model. Để phát hiện reward tampering, cần kiểm tra scorer và thay đổi file thực tế. |

## Phần giữ nguyên và giới hạn

- Giữ toàn bộ hình cũ, ví dụ xuyên suốt, nhãn nội dung gốc/diễn giải, Q&A, các đính chính và cảnh báo metric hiện có; không thêm kết quả thử nghiệm mới.
- Slide chuyển phần, logistics, trang animation lặp và biểu đồ thứ hạng không cần cho cơ chế được gộp; không tăng số ảnh bằng cách chép toàn bộ deck.
- Phần thực hành, rubric, harness/memory lifecycle và ví dụ tự đặt vẫn dùng bảng/code/sơ đồ của giáo trình vì không có slide gốc tương ứng với chi tiết mới.
- Mỗi hình mới có hướng dẫn đọc ghi nhãn Diễn giải, alt, kích thước, số trang, attribution, link đúng trang PDF và nút phóng to.
- Assets mới được render từ PDF gốc; metadata và SHA-256 trong slide-crops.json. Không sửa raw hoặc nén lại ảnh cũ.

## Rà nội dung và các điểm cần giữ đúng

- Agent được phân biệt theo vòng tương tác và quyền điều khiển luồng; không suy từ số tool. Sơ đồ RL được ghi rõ có State/Reward, không bắt mọi LLM Agent phải có reward số.
- Đối chiếu CoT → ReAct bằng cặp 35–36; Debate bằng chuỗi 41–42. Ghi rõ phản hồi không bảo đảm sửa đúng ngay, và đồng thuận cần kiểm lại bằng dữ kiện/phép tính.
- Reflexion không được mô tả như cập nhật weights; ba loại memory phân biệt theo nội dung. Các hình 47–48 giúp phân biệt retrieval sự kiện với suy luận reflection.
- Schema, authorization, kết quả thực thi và correctness vẫn tách riêng. Task Completion, Safety Compliance, Attack Success Rate và Task Failure Rate không được đánh đồng.
- Đặt cảnh báo ngay caption slide 66; giữ đối chiếu 87% trên slide với 86% trong abstract phiên bản đã ghi nguồn, không xác minh lại paper trong lượt này.
- Những mục trên là review tính nhất quán với tài liệu tại repo và hình đã xem; chưa hiệu đính toàn bộ ASR/audio hoặc kiểm chứng lại các nguồn nghiên cứu bên ngoài.
