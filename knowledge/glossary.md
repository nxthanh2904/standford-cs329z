# Glossary toàn khóa

Các mục hiện có từ [Lecture 1](../content/lecture-01.md) và [Lecture 2](../content/lecture-02.md). Định nghĩa dùng chung; phạm vi nguồn từng bài ghi trong source map.

| Thuật ngữ | Giải thích |
| --- | --- |
| Agent Loop | Chu trình nhận thông tin, chọn hành động, thực thi và cập nhật từ kết quả. |
| Observation | Thông tin nhận từ môi trường, như nội dung file, kết quả API hoặc lỗi. |
| Action | Một bước hệ thống thực hiện, như gọi tool, hỏi người dùng hoặc kết thúc bằng câu trả lời. |
| Trajectory / Trace | Bản ghi các bước trong một lần thực hiện nhiệm vụ. |
| Harness / Scaffold | Phần tổ chức context, tools, vòng lặp và thực thi quanh mô hình. |
| Authorization | Kiểm tra một chủ thể có được thực hiện thao tác cụ thể trên dữ liệu/tài nguyên trong phạm vi đã cấp hay không; khác kiểm tra schema. |
| Idempotency | Tính chất giúp thực hiện lại cùng thao tác không tạo thêm tác dụng phụ ngoài kết quả của một lần; cần hợp đồng và cơ chế ở lớp thực thi phù hợp. |
| Budget | Giới hạn tài nguyên như số lượt, thời gian hoặc chi phí; hết budget không đồng nghĩa nhiệm vụ thành công. |
| Memory lifecycle | Các quyết định chọn, lưu, truy xuất, dùng, cập nhật và loại bỏ thông tin; checklist thực hành ở Lecture 1 là diễn giải của repo. |
| In-context Learning | Định hướng cách làm bằng mô tả hoặc ví dụ trong context mà không cập nhật weights ở lần dùng đó. |
| Hallucination | Nội dung được tạo ra nhưng không có căn cứ phù hợp; không đồng nghĩa mọi loại Reasoning Error. |
| Retrieval | Tìm và lấy thông tin liên quan từ một kho dữ liệu. |
| Grounding | Gắn nhận định với bằng chứng hoặc trạng thái thực tế có thể kiểm tra. |
| Rollout | Một quá trình cho hệ thống thực hiện chuỗi bước trong môi trường. |
| Sparse Reward | Tín hiệu reward ít xuất hiện, chẳng hạn chỉ có ở cuối nhiệm vụ dài. |
| Context Drift | Thông tin hoặc hướng xử lý dần lệch khỏi mục tiêu và ràng buộc cần giữ. |
| Benchmark / Evals | Bộ nhiệm vụ và quá trình đo những khả năng, hành vi hoặc kết quả được định nghĩa. |

## LLM Core và Context Engineering — Lecture 2

Nguồn đối chiếu: [source map](../notes/lecture-02/source-map.md), [research](../notes/lecture-02/research.md).

| Thuật ngữ | Giải thích |
| --- | --- |
| Autoregressive LM | Mô hình phân rã xác suất chuỗi thành tích xác suất mỗi token theo prefix trước đó. |
| Token / Vocabulary | Đơn vị tokenizer dùng để biểu diễn văn bản / tập token có thể dự đoán; token không nhất thiết là từ. |
| Logits | Scores trước softmax trên các lựa chọn token. |
| Temperature | Hệ số T>0 chia logits trước softmax; tác động độ nhọn của phân phối, không bảo đảm correctness. |
| Top-p / Nucleus | Sample trong tập token nhỏ nhất có tổng probability mass đạt ngưỡng p sau khi sắp giảm dần. |
| Top-k | Sample trong k token có score/xác suất cao nhất, sau chuẩn hóa. |
| Q / K / V | Query, Key, Value activations từ projections học được; khác weights của các projections. |
| Causal Mask | Chặn Attention truy cập token tương lai khi dự đoán autoregressive. |
| RoPE | Rotary Position Embedding: phép quay Q/K theo vị trí để dot product mang thông tin vị trí tương đối; khác cộng positional embedding ở input. |
| Linear Attention | Họ thiết kế có chi phí tuyến tính theo chiều dài chuỗi trong điều kiện xác định, thường dùng state recurrent; không đồng nhất mọi variant với bỏ softmax. |
| Hybrid Attention | Phối hợp các kiểu Attention/state layers; còn global layers có thể còn thành phần chi phí bậc hai. |
| Cross-Entropy Loss | Negative log probability của nhãn/token đúng, tổng hoặc trung bình theo các vị trí được tính; phải rõ cơ số và cách mask. |
| Midtraining | Tên gọi giai đoạn tiếp tục training với distribution/domain đích hơn; ranh giới khác nhau theo pipeline. |
| SFT | Supervised Fine-Tuning: học từ demonstrations của hành vi mong muốn. |
| RLHF | Reinforcement Learning from Human Feedback; ví dụ dùng preference rankings để học Reward Model rồi tối ưu policy. |
| RLVR | Reinforcement Learning with Verifiable Rewards: dùng reward tính bởi checker; độ đúng phụ thuộc thiết kế verifier. |
| Prefill / Decode | Xử lý input đã biết / sinh các token tiếp theo trong inference autoregressive. |
| KV Cache | K/V activations của prefix theo lớp được giữ để tránh tính lại; không phải semantic memory hay weights. |
| TTFT / TPOT | Time To First Token / Time Per Output Token; đo phần chờ bắt đầu và nhịp sinh output. |
| Speculative Decoding | Draft đề xuất nhiều token, target kiểm tra song song; sampling exact cần acceptance/correction thích hợp. |
| Test-time Scaling | Phân bổ thêm inference compute, như reasoning dài hoặc nhiều samples với cơ chế chọn; không tự cập nhật weights. |
| Repeated Sampling / Best-of-N | Sinh nhiều ứng viên / chọn ứng viên có điểm tốt nhất theo hàm chấm điểm; bước sinh chưa quy định bước chọn. |
| Pass@k | Metric khả năng có ít nhất một lời giải vượt tiêu chí kiểm tra trong k ứng viên, tổng hợp trên tập task; không phải cơ chế chọn output. |
| Constrained Decoding | Hạn chế token tiếp theo để đầu ra thuộc grammar/schema; không bảo đảm đúng nghĩa hay authorization. |
| Context Engineering | Chọn, tổ chức và duy trì thông tin đi vào mỗi lần inference trong vòng đời Agent. |
| Context Rot | Cách gọi hiện tượng chất lượng dùng thông tin có thể giảm khi context dài/nhiễu; cần đo theo task. |
| Compaction | Rút gọn context để tiếp tục làm việc; cần giữ mục tiêu, ràng buộc, tiến độ, evidence pointers và các điểm chưa giải quyết. |
| Recursive Language Models (RLMs) | Xử lý prompt/tài liệu dài trong external environment; inspect, chia nhỏ và gọi LM đệ quy trên snippets. |
| Long context / Long horizon | Lượng thông tin trong context / chiều dài chuỗi quyết định và tương tác; hai chiều khác nhau. |
