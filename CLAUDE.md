# Hướng dẫn biên soạn CS329Z

Áp dụng cho toàn repo cùng với [AGENTS.md](AGENTS.md). Đọc [README.md](README.md) để biết trạng thái thực tế và các hướng dẫn trong `guidelines/` theo công việc. Sửa giáo trình ở `content/lecture-NN.md`, rồi build; không sửa trực tiếp HTML sinh ra và không sửa bytes của raw trong `docs/`.

## Rà ngôn từ và xử lý review

- Rà ngôn từ từ phần mở đầu đến đáp án, kể cả chú thích hình và câu hỏi. Giữ thuật ngữ chuyên ngành bằng tiếng Anh, giải nghĩa bằng tiếng Việt ở lần xuất hiện đầu tiên và dùng nhất quán trong bài.
- Khi nhận review, đối chiếu từng yêu cầu với nội dung hiện tại và các đoạn liên quan trong slide, transcript hoặc nguồn nghiên cứu gốc. Ghi điểm đã xử lý, bằng chứng kiểm tra và phần còn mở vào `notes/lecture-NN/review.md`.

## Tối ưu sử dụng slide để người học dễ hiểu

- Khi viết hoặc review một bài, đọc cả slide và transcript. Xem trực tiếp các hình, bảng, biểu đồ và công thức quan trọng; text extraction chỉ hỗ trợ tìm kiếm. Lập bảng đối chiếu khái niệm → trang PDF → vị trí trong bài → vai trò của hình hoặc lý do không nhúng.
- Ưu tiên nhúng slide gốc tại chỗ cho mỗi cơ chế, kiến trúc, quy trình, so sánh hoặc failure mode quan trọng có minh họa phù hợp trong nguồn. Người đọc cần theo dõi được luận điểm chính ngay trong bài, không phải mở PDF hoặc video mới hiểu.
- Chọn theo giá trị giải thích, không theo quota hoặc tỷ lệ trang. Với một chuỗi animation, chọn các trạng thái đủ thấy đầu vào, bước biến đổi và kết quả. Khi cần so sánh, đặt các hình theo thứ tự và nói rõ điểm thay đổi. Không chép mọi trang lặp, slide chuyển phần hoặc logistics chỉ để tăng số ảnh.
- Đặt hình ngay sau đoạn giới thiệu khái niệm hoặc bước đang giải thích. Không gom các hình quan trọng xuống cuối bài, chỉ để link, hoặc giấu chúng mặc định trong `details`. Giữ phần giải thích bằng tiếng Việt, ví dụ và giới hạn; hình không thay thế giáo trình.
- Mỗi hình phải có: số trang PDF tính từ 1, caption nói rõ hình minh họa điều gì, alt text có nghĩa, nguồn/attribution, liên kết tới đúng trang PDF và nút phóng to hoạt động bằng bàn phím. Gần hình cần hướng dẫn đọc: bắt đầu ở đâu, theo mũi tên/trục nào, điều gì cần nhận ra; thêm câu hỏi tự kiểm tra nếu hữu ích. Hướng dẫn và câu hỏi mới phải được ghi là **Diễn giải** hoặc **Bài tập tự học**.
- Giữ nguyên chữ và ý nghĩa của slide. Khi crop, không cắt nhãn trục, legend, điều kiện, bước liên quan hoặc attribution cần để hiểu hình. Nếu nguồn có lỗi, giữ hình và đặt đính chính ngay cạnh; không âm thầm sửa số liệu trong ảnh. Biểu đồ cần giải thích trục, metric, phạm vi thiết lập; không coi benchmark trên slide là kết quả hiện hành. Giai thoại vẫn phải được ghi là chưa xác minh nếu chưa có bằng chứng độc lập.
- Render từ PDF gốc sang assets cục bộ, đủ rõ khi phóng to; ưu tiên PNG cho sơ đồ/chữ. Giữ các assets cũ, không nén lại ảnh đã có. Lưu trang, vùng crop, kích thước, scale và SHA-256 trong `notes/lecture-NN/slide-crops.json`. Không thêm dependency cho người đọc, API trả phí hoặc dịch vụ ảnh bên ngoài.
- Khi review, kiểm tra các phần kỹ thuật còn dài mà thiếu hình, các hình không được giải thích, hình lặp không thêm thông tin và hình đặt xa luận điểm. Ghi rõ những phần vẫn dùng văn bản và lý do: nguồn không có hình phù hợp, phần diễn giải mới, bài tập hoặc trang trùng.

## Kiểm tra và bàn giao

- Chạy `python scripts/build_site.py` và `python scripts/build_site.py --check`; kiểm tra build lặp không đổi và integrity của raw/ảnh.
- Kiểm tra ảnh tải đủ, caption/alt và liên kết đúng trang, không tràn trên desktop/mobile; thử phóng to, đóng bằng nút và Escape, thao tác bàn phím, nội dung khi tắt JavaScript và bố cục in khi có môi trường trình duyệt. Phân biệt kiểm tra tĩnh, xem screenshot và tương tác thực tế.
- Cập nhật source map, review từng bài và số hình/trạng thái thực tế trong README. Nêu rõ phạm vi review và phần chưa xác minh; không báo đã đọc hết PDF, nghe video hoặc tái lập benchmark nếu chưa làm.
- Giữ yêu cầu hiện tại của người dùng: không thêm lại đường dẫn mở transcript trong các trang học; giữ file transcript để đối chiếu nội bộ. Giữ liên kết YouTube gốc đã cung cấp cho bài 1 và bài 2.
