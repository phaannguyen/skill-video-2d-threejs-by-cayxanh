# Giọng kể tiếng Việt

Mở [pb-fast-story.wav](../assets/voice/pb-fast-story.wav). Mẫu dùng lời mở của video P/B với hướng đọc nhanh, liền mạch và ít nhấn. WAV dùng để nghe đối chiếu. Script gửi văn bản và chỉ dẫn giọng cho TTS.

## Hướng diễn

- Kể nhanh và đều như đang kể cho bạn nghe. Nối liền các cụm ý, vào câu kế ngay sau một nhịp lấy hơi ngắn.
- Giữ cùng độ nhấn nhẹ cho cả hook, câu hỏi, số liệu và phần kết. Phát âm rõ khi gặp từ khó, số thập phân hoặc chữ viết tắt.
- Giữ thanh điệu tiếng Việt. Hạn chế đổi cao độ để diễn cảm, kéo dài chữ cuối câu và dừng giữa một cụm ý. Nghe thử ở tốc độ 1×.

Để trống `style` trong `script.json` để script tự dùng nhịp kể này cho toàn bài. Khi cần sửa phát âm hoặc nhịp của một đoạn, giữ hướng đọc chung trong trường `style` rồi thêm một chỉ dẫn cụ thể. Trường `text` dành cho lời đọc.

## Kiểm tra bản thử trước khi chạy cả bài

1. Dùng script kèm skill tạo một đoạn thật bằng `--line <ID>`. Chọn đoạn có đủ câu hook hoặc đoạn có số liệu và một điểm đổi ý. Dùng đúng voice/model sẽ chạy toàn bài. Nếu video có hai sắc thái khác nhau rõ rệt, thử thêm đoạn thuộc sắc thái còn lại.
2. Nghe luân phiên mẫu và WAV thử. So đoạn chứa các ý tương tự. Mốc nhịp chỉ để chẩn đoán vì câu có nhiều số và chữ viết tắt cần thời gian đọc khác câu thường. Ghi cụm nào bị lê, đọc sai, ngắt sai hoặc nhấn lệch. Nếu công cụ của agent không nghe được WAV, hãy đưa cả hai file cho người dùng xác nhận khi chất giọng là yêu cầu chính.
3. Điều chỉnh lỗi cụ thể trong `style`, tạo lại riêng đoạn thử rồi nghe lại. Ví dụ “Keep the same brisk cadence through the question and both prices, with short breaths at sentence boundaries.” Nếu thử lại vẫn lệch rõ, gửi người dùng nghe đoạn thử.
4. Khi bản thử đạt, giữ đúng voice, model và style đã thử, tạo các đoạn còn lại. Nghe kiểm tra vài điểm nối, đoạn giữa và câu cuối trước khi render. Nếu thay WAV, tạo lại timeline, caption và cue.

Voice riêng cần quyền từ API key. Nếu nhận lỗi quyền truy cập, báo mã lỗi. Cùng voice ID trên model khác vẫn có thể đổi tốc độ và cách nhấn. Nghe lại bản thử trước khi tiếp tục.
