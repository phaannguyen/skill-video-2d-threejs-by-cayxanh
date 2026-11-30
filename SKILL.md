---
name: toon-shorts-studio
description: Tạo video short hoạt hình dọc từ kịch bản tiếng Việt, nhiều chủ đề; nhân vật 2D dạng giấy trong bối cảnh 3D toon, hoạt cảnh đổi theo lời kể, giọng TTS và phụ đề từng chữ.
---

# Toon Shorts Studio

Đọc [README.md](README.md) để chạy quy trình, [approved-look.md](references/approved-look.md) để giữ phong cách hình và [production-review.md](references/production-review.md) để duyệt cảnh. Với project mới, chạy `python scripts/studio.py init <project>` để lấy starter Three.js/Remotion đã có nhân vật, camera, cue, caption và ví dụ hoạt cảnh. Với project đang dựng, dùng các thành phần tương ứng của project đó.

Khi cần nâng chất lượng hình và chuyển động, đọc [kỹ thuật 2D trong cảnh 3D](references/threejs-look-and-motion.md). Tài liệu này chắt lọc các kỹ thuật có thể tái dùng từ một dự án Three.js/Remotion khác; palette, nhân vật, nội dung và các con số của video mẫu không phải khuôn bắt buộc. Giữ look đã duyệt và yêu cầu riêng của video hiện tại.

## Quy tắc cố định

- **Lời kể:** Giữ nguyên từng câu, số liệu và thứ tự khi người dùng đã chốt. Chỉ biên tập nếu được yêu cầu. Lưu bản gốc và đối chiếu phép nối các đoạn TTS với bản gốc.
- **Hình:** Nhân vật 2D viền mực đậm, nền 3D toon pastel nhiều lớp, camera lướt nhẹ. Mỗi thay đổi địa điểm, thời gian, lựa chọn hoặc phép ẩn dụ cần bối cảnh và đạo cụ phù hợp với *kịch bản hiện tại*. Không sao chép nội dung, vật thể, số liệu hoặc bối cảnh của video mẫu.
- **Hành động:** Lập cue từ cụm thoại thật. Mỗi ý có một hành động nhìn ra được qua nhân vật, đồ vật, camera hoặc bối cảnh. Dùng hình diễn giải lời kể, ví dụ mở cửa để lộ ruột quán, bật hàng máy hoặc kéo đồ hỏng ra kiểm kê.
- **Đoạn giải thích:** Dàn một chuỗi hành động có nguyên nhân và kết quả. Cho đạo cụ từ câu chuyện thực hiện phép so sánh, thử nghiệm hoặc giao dịch. Để người xem thấy kết quả rồi mới hiện con số tại cue tương ứng. Khi ý kéo dài, đổi trạng thái vật hoặc điểm nhìn ở cụm thoại kế tiếp. Duyệt cả đoạn ở tốc độ thường theo [hướng dẫn dựng nhịp](references/production-review.md#dựng-nhịp-cho-đoạn-giải-thích).
- **Chữ trên cảnh:** Mặc định chỉ có phụ đề. Khi thực sự cần tên, giá hoặc kết quả, dùng một nhãn ngắn tại vùng trống hoặc gắn vào vật, hiện đúng cue rồi thu lại. Giữ mặt tiền, đạo cụ và lối di chuyển nhìn rõ. Với phép so sánh, ưu tiên lần lượt cho mỗi bên đủ chỗ diễn và chỉ giữ các số cần đặt cạnh nhau ở khoảnh khắc đối chiếu. Bố cục cần qua phép thử tắt chữ trong [tiêu chí duyệt](references/production-review.md).
- **Phụ đề:** Mặc định một token mỗi lần, chữ trắng đậm viền đen, không hộp nền, font đủ dấu tiếng Việt. Căn theo audio thật; mốc chia đều chỉ là ước lượng. Cho phép người dùng đổi kiểu hoặc tắt.
- **Giọng TTS:** Dùng quy trình Gemini TTS hiện có trong [voice-audio](skills/voice-audio/SKILL.md), không thay bằng giọng từ video mẫu hay giọng hệ thống. Đọc [hướng dẫn giọng](references/voice-direction.md) và nghe [mẫu kể nhanh](assets/voice/pb-fast-story.wav). Giữ nhịp nhanh, liền mạch, độ nhấn nhẹ và đều qua cả câu hỏi lẫn số liệu. Để trống `style` để dùng mặc định đó. Kiểm tra đoạn thử trước khi tạo cả bài. Dùng `GEMINI_API_KEY` từ môi trường. Nếu voice riêng không khả dụng, báo đúng lỗi và xin lựa chọn giọng. Khi được phép đổi model, thử cùng voice trước.

## Quy trình bắt buộc

1. Lưu `script.txt`, `script.json` và `STATE.md`. Lập beat theo lời thoại. Mỗi beat ghi cụm từ, không gian, hành động nhìn thấy, đạo cụ, camera và chi tiết nền có chuyển động. Chọn một điểm nhìn chính. Viết `cue-plan.json` rồi dùng cue thật để nối đổi cảnh và hành động trong code.
2. Tạo WAV thử rồi WAV từng đoạn. Giữ hash text và metadata model/voice. Khi API lỗi, giữ các WAV đúng đã tạo và hoàn thành phần hình độc lập; không gọi preview câm là video hoàn chỉnh.
3. Chạy script timeline/cue trong README. Đo thời lượng câu từ WAV, chỉnh mốc từ/cue bằng nghe hoặc aligner khi cần. Sau đổi thoại/audio, tạo lại timing, caption và cue.
4. Thay nội dung mẫu trong `src/story.jsx` bằng cảnh riêng cho kịch bản. Dùng lại rig, caption, camera và công cụ render. Render still cho **từng loại bối cảnh** và khung cuối. Xem đoạn preview có hành động và chuyển cảnh, rồi sửa lỗi theo [mẫu khung và tiêu chí duyệt](references/production-review.md). Với tác vụ chỉ làm storyboard hoặc preview, dừng ở đầu ra người dùng yêu cầu.
5. Ghép tiếng, xem và nghe đầu/giữa/cuối cùng các điểm đổi cảnh; kiểm tra MP4 bằng ffprobe. Giao `final.mp4`, `voice.wav`, source và `STATE.md`/`QC.md` với trạng thái mốc từ còn ước lượng.

Ưu tiên yêu cầu cụ thể của người dùng cho từng video hơn các mặc định trên. Xem [README.md](README.md) để biết lệnh thực thi, ví dụ project và prompt giao việc cho agent khác.
