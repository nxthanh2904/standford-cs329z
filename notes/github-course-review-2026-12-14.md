# Đối chiếu GitHub CS329Z với Lecture 1–3

Ngày đọc: 14/12/2026. Mục tiêu: tìm phần có ích cho ba lecture hiện có. Chưa tích hợp vào giáo trình hoặc chạy assignment.

**Cập nhật sau khi người dùng giao triển khai:** đã thêm cả ba lab vào website; kết quả ở [review thực hành](practice-labs-review-2026-12-14.md). Phần dưới giữ kết luận và phạm vi của lượt khảo sát ban đầu, trước khi tích hợp. Vẫn chưa chạy assignment chính thức.

## Kết luận và mức ưu tiên

Các chủ đề trong lịch Lecture 1–3 nhìn chung đã có trong giáo trình. Giá trị bổ sung lớn nhất là **bài tập và tiêu chí kiểm chứng** từ Assignment 1. Đây là starter: adapters chứa stub, package Agent chưa có lời giải; không phải implementation hoàn chỉnh để sao chép.

| Bài | Đã có | Bổ sung đáng làm | Ưu tiên |
| --- | --- | --- | --- |
| Lecture 1 | Harness, điều kiện dừng, trace, quyền, rubric, lab giả lập | Bài đọc test bằng ScriptedLM, quan sát messages gửi model, tools thực sự chạy và transcript | Cao |
| Lecture 2 | Context lifecycle, compaction, giữ ràng buộc, bài tập A–E | Checklist kiểm từng model call và trường hợp một tool output lớn hơn cả context budget | Cao |
| Lecture 3 | BM25, inverted index, retrieval metrics, nguồn sai kỳ, Agentic RAG | So biến thể IDF; lab search snippet → read window; câu hỏi về nguồn đã bị thay thế | Cao |

Các lab trong bảng là đề xuất biên soạn, chưa triển khai. Nên bổ sung cạnh phần đang có thay vì viết lại lý thuyết trùng lặp.

## Lecture 1: kiểm chứng Harness và mở rộng đường đọc

[README Assignment 1](https://github.com/cs329z/assignment1-harness/blob/95f4cb7bfe28a27a7cf5bcb1eccb1aaaf1385eb3/README.md) tách deterministic tests dùng ScriptedLM với live tests gọi model thật. [Agent loop tests](https://github.com/cs329z/assignment1-harness/blob/95f4cb7bfe28a27a7cf5bcb1eccb1aaaf1385eb3/tests/test_agent_loop.py) quan sát input gửi model, tool được thực thi và transcript. Có thể kiểm cơ chế vòng lặp mà chưa cần model thật; việc qua test này chưa chứng minh chất lượng quyết định của model.

Đề xuất sau lab Harness: cho sẵn chuỗi quyết định, yêu cầu người học chỉ ra tool nào chạy, observation nào quay lại model và lý do dừng. Chọn các nhánh tool thành công, tool lỗi rồi tiếp tục, và vòng lặp tới giới hạn lượt. Tên trạng thái ở lab local và assignment có thể khác; cần ánh xạ theo nghĩa.

Ba readings chính thức chưa đăng ký trong research bài 1:

- Zaharia và cộng sự, [The Shift from Models to Compound AI Systems](https://bair.berkeley.edu/blog/2024/02/18/compound-ai-systems/), 18/02/2024: đọc định nghĩa và phần Why Use Compound AI Systems. Hỗ trợ giải thích dữ liệu thay đổi, quyền truy cập và đánh đổi chất lượng/chi phí. Không dùng tỷ lệ ứng dụng hay benchmark năm 2024 làm thông tin hiện hành.
- Lilian Weng, [LLM Powered Autonomous Agents](https://lilianweng.github.io/posts/2023-06-23-agent/), 23/06/2023: đọc overview và đầu Planning/Self-Reflection. Phần lớn trùng cơ chế đã có; thích hợp làm đường đọc mở rộng. Chưa rà phần Memory/Tool Use và toàn bộ case studies.
- Kapoor và cộng sự, [AI Agents That Matter](https://arxiv.org/abs/2407.01502v1), arXiv v1, 01/07/2024: chỉ đọc abstract/metadata. Hỗ trợ đánh giá accuracy cùng cost, giữ holdout và khả năng tái lập. Rubric local đã có cost per success; điểm đáng thêm là tránh tối ưu quá mức trên cùng bộ câu hỏi. Lịch ghi TMLR 2025; chưa kiểm chứng riêng bản tạp chí và không đồng nhất năm đó với ngày arXiv v1.

## Lecture 2: Compaction có điều kiện kiểm tra cụ thể

[Compaction tests](https://github.com/cs329z/assignment1-harness/blob/95f4cb7bfe28a27a7cf5bcb1eccb1aaaf1385eb3/tests/test_compaction.py) kiểm:

1. Mỗi input gửi model nằm trong `context_budget` theo hàm đếm của assignment.
2. Yêu cầu người dùng đang xử lý vẫn xuất hiện trong từng model call liên quan.
3. Transcript giữ nguyên mọi sự kiện cũ; compaction thay phần gửi model.
4. Một tool result lớn hơn cả budget vẫn phải được xử lý trước lần gọi tiếp theo.
5. Khi hội thoại còn ngắn, không bỏ observation không cần thiết.

Một test live hỏi lại hai ràng buộc đầu hội thoại sau nhiều lần compaction. Đây là kiểm tra giữ nghĩa, khác với đếm token/so log. Qua deterministic tests chưa chứng minh tóm tắt giữ đủ mọi dữ kiện.

Đề xuất mở rộng bài A–E: yêu cầu trình bày riêng transcript đầy đủ và context gửi model qua ba thời điểm, rồi cho một output quá lớn. Giới hạn 4.000 token trong test là cấu hình bài tập, không phải chuẩn thiết kế cho mọi Agent. Chưa kiểm tra tokenizer này tương ứng ra sao với nhà cung cấp model.

## Lecture 3: ba bổ sung từ code và dữ liệu

**Biến thể BM25.** [BM25 tests](https://github.com/cs329z/assignment1-harness/blob/95f4cb7bfe28a27a7cf5bcb1eccb1aaaf1385eb3/tests/test_bm25.py) dùng `ln(1 + (N−df+0.5)/(df+0.5))`, với `k1=1.5`, `b=0.75` trong corpus nhỏ. Slide 41 và giáo trình dùng `ln((N−df+0.5)/(df+0.5))` và đã lưu ý có biến thể. Nên thêm assignment làm ví dụ cụ thể: muốn tái lập điểm phải đồng nhất IDF, tokenizer, tham số, query lặp và tie-break. Không thay công thức slide bằng công thức assignment.

**Search rồi đọc có giới hạn.** [Search/read tests](https://github.com/cs329z/assignment1-harness/blob/95f4cb7bfe28a27a7cf5bcb1eccb1aaaf1385eb3/tests/test_search_docs.py) yêu cầu kết quả có `doc_id`, `title`, `snippet`; snippet tối đa 150 token. `read_doc` trả cửa sổ tối đa 1.500 token, có dòng bắt đầu/kết thúc và tổng số dòng; đọc từ `end_line + 1` phải tiếp nối đúng. Đây là ví dụ thiết kế tool output để kiểm context và đối chiếu nguồn. Các giới hạn là quy ước assignment; test snippet chia sẻ vài từ với nguồn chưa chứng minh toàn bộ snippet được hỗ trợ.

**Nguồn cũ vẫn khớp từ khóa.** [Doc questions](https://github.com/cs329z/assignment1-harness/blob/95f4cb7bfe28a27a7cf5bcb1eccb1aaaf1385eb3/tests/fixtures/doc_questions.json) chia `direct`, `deep`, `superseded`, `lexical`. Nhóm superseded lưu đáp án và giá trị cũ (`stale`), phù hợp mở rộng A–E thành bộ đánh giá có cấu trúc. Đề xuất chấm riêng tìm đúng tài liệu, chọn đúng phiên bản và trả lời đủ các vế. Fixture kiểm từ/cụm từ chưa phải bộ chấm groundedness đầy đủ.

## Phạm vi nguồn và giới hạn

| Repo / commit đã xác nhận qua GitHub API | Phạm vi đọc |
| --- | --- |
| [Website · 66530ab](https://github.com/cs329z/cs329z.github.io/blob/66530abdde1b2ebf6b8214c3d5f959d2f7395e13/data/schedule.json) | Entries Lecture 1–3 và vị trí code Lecture 5; readings bài 2–3 phần lớn đã có trong research local |
| [Assignment 1 · 95f4cb7](https://github.com/cs329z/assignment1-harness/tree/95f4cb7bfe28a27a7cf5bcb1eccb1aaaf1385eb3) | Toàn README, compaction/search tests và doc questions; BM25 đọc công thức/corpus nhỏ và test chính; adapters, memory, Agent loop, protocol/guardrail chỉ đọc đoạn, docstring hoặc tên test liên quan |
| [Assignment 2 · 3a649d8](https://github.com/cs329z/assignment2-evals/tree/3a649d8da0dc6cb0422e6ce7ce7068c3b98be1db) | README, HumanEval-0 task.toml và test_outputs.py. Có thể dùng để minh họa tách cấu hình task/môi trường, thời hạn Agent/verifier và checker trên trạng thái kết quả. Chưa đọc handout PDF, Dockerfile hoặc script verifier |
| [Lecture 5 · 4e41828](https://github.com/cs329z/lecture5-frameworks/tree/4e418289b3032cb960984250395525eb91ae25c2) | Phần đầu README đến mô tả dữ liệu: DSPy, LangGraph, Temporal, tinycal. Nên để dành bài framework; chưa đọc notebook hoặc xác nhận kết quả demo |
| [HW2 submissions · 888b929](https://github.com/cs329z/hw2-submissions/tree/888b9290ea9a360fd03f954a45fa2f0e3d491159) | README và kiểm kê cây file; chưa đọc task/report/artifacts cụ thể. Là bài nộp để peer review, không xem là đáp án chuẩn |

Đối chiếu local tập trung các mục liên quan trong ba file content, lab Lecture 1 và research từng bài; không rà lại toàn bộ giáo trình. Không chạy code tải về, gọi API model, cài dependency, đọc lại PDF/audio hoặc so bytes slide trực tuyến với raw local. Không xác nhận benchmark từ ngưỡng test.

Lượt này chỉ cập nhật notes và trạng thái README; chưa sửa content, knowledge, site nên không build hoặc kiểm giao diện. Các nguồn trên là ứng viên bổ sung; đăng ký knowledge khi thực sự tích hợp vào giáo trình.
