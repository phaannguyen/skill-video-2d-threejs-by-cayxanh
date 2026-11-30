# Phong cách video đã duyệt

Xem [khung hình từ starter hiện tại](production-review.md#ví-dụ-ưu-tiên-hoạt-họa) để tham chiếu bố cục và cách kể bằng chuyển động. Mỗi kịch bản dùng bối cảnh, nhân vật và đạo cụ phù hợp với nội dung.

## Khung hình và thiết kế

- 1080 × 1920, 30 fps, bố cục dọc. Bối cảnh low-poly 3D, camera orthographic lướt chậm tạo parallax. Chọn không gian theo câu chuyện mới; giữ độ thoáng, màu pastel và chiều sâu 3 lớp.
- Nhân vật SVG/Canvas2D dạng thẻ giấy: đầu tròn lớn sát thân chữ nhật bo góc, tay chân que, mặt tối giản, tóc nâu. Tách biểu cảm, tay, chân, thân và bóng tiếp xúc để pose rõ. Mảng áo san hô `#E85D5D` và xanh ngọc `#2AA79B` là hai màu phân biệt nhân vật mẫu; dùng vai trò màu tương tự cho cast mới.
- Viền mực tím đậm `#241726`, nền kem `#fff0d9`/`#f2e2ba`, vàng ấm `#F5A623`. Phần giải thích có thể chuyển sang sắc xanh lạnh nhẹ để người xem nhận ra đổi nhịp.
- Sân khấu hành động là điểm nhìn chính. Chừa vùng thấp cho phụ đề và UI của nền tảng. Khi cần thêm một con số hoặc tên, đặt nhãn ngắn ở khoảng trống gần đồ vật, để mặt tiền, nhân vật và phần nền đặc trưng hiện rõ.

## Chuyển động bám thoại

Lập kế hoạch background cùng shot: mỗi lần lời kể đổi địa điểm, thời gian hoặc trạng thái cần một dấu hiệu không gian nhìn ra được. Ví dụ chuyện bán hàng có shop ban ngày, kho đêm, studio thiết kế; đoạn so sánh dùng nền chia đôi, phép ẩn dụ mỏ vàng dùng địa hình đá và vàng. Đây là ví dụ về cách quyết định cảnh, không phải bộ nền cố định. Có thể đổi nền trong một câu khi cue dẫn sang địa điểm mới. Giữ hệ màu và viền nhất quán, nhưng thay kiến trúc, ánh sáng, đạo cụ nền và chất liệu sàn. Render ít nhất một still cho mỗi loại bối cảnh và kiểm tra nó không che nhân vật, thông tin hoặc phụ đề.

Lập bảng `cue = {line_id, phrase, frame, visual_action}` cho từng ý cần thấy. Mốc lấy từ audio thật; chỉ dùng tỷ lệ số từ để làm preview và ghi `estimated: true`. Kiểm tra phrase xuất hiện đúng trong lời thoại. Dùng `from <= frame < to`; chuyển động phải tính hoàn toàn từ frame để Remotion seek ổn định.

Ưu tiên biến động từ trong lời kể thành hành động dễ đọc. Khi “mua”, cho vật đi vào và tiền đi ra. Khi “một năm sau”, cho lịch lật và đổi ánh sáng hoặc tình trạng đồ vật. Với ba câu hỏi, lần lượt cho thấy ba tình huống tương ứng. Mỗi chủ đề cần đạo cụ và hành động phù hợp với lời kể.

- Một ý nói có một hành động chính. Chuẩn bị → hành động → điểm nhấn → settle. Đạo cụ có thể trượt vào theo thứ tự, tiền bay có hướng, số thay đổi theo frame, nhân vật đổi pose hoặc nét mặt.
- Camera lướt nhỏ để giữ chiều sâu. Cho vật thứ hai xuất hiện chậm hơn vật thứ nhất để tạo nhịp. Khi cần số liệu, hiển thị gọn và trong thời gian đủ đọc.
- Đối chiếu hai lựa chọn bằng hai vùng hình hoặc luân phiên; duy trì quy ước màu xuyên video. Mốc nhấn hình có thể sớm hơn chữ nhấn 0–3 frame nếu nhìn tự nhiên.
- Lập still tại các mốc cue đầu, giữa, cuối và khi lớp hình chồng nhau. Sửa các va chạm giữa lịch, bảng tiền, nhân vật, xe và caption trước khi render full.

## Phụ đề đã duyệt

Mặc định một token tách theo khoảng trắng mỗi lần, giữ nguyên dấu câu và tiếng Việt của lời kể. Dùng font có glyph tiếng Việt như Segoe UI. Tại 1080 × 1920: font khoảng 84 px, weight 900, màu `#FFFFFF`, viền ngoài `5px #000000` (ví dụ `WebkitTextStroke` và `paintOrder: 'stroke fill'`), bóng đen nhẹ, căn giữa, đáy khoảng 210 px. Không hộp nền. Có thể pop nhỏ trong 0,25 giây đầu. Điều chỉnh cỡ cho chữ dài và kiểm tra chữ không bị cắt. Người dùng có thể chọn kiểu phụ đề khác.

Mốc phụ đề phải phủ hết lời có tiếng, không trùng hoặc mất token. Dùng mốc từ đã align nếu có. Mốc chia đều trong từng WAV chỉ là bản gần đúng; nghe đoạn nhanh, số nhiều âm tiết và khoảng nghỉ để chỉnh cục bộ trước khi coi là khớp từng chữ.

## Giọng và kiểm tra

Giữ lời kể gốc trong `script.txt`; WAV mỗi đoạn có hash nội dung. Dùng model và voice được chọn cho project, kiểm tra bằng một câu vì voice riêng của video mẫu có thể không khả dụng với key khác. Nếu model báo 429, lưu các đoạn xong và nêu thời gian thử lại. Khi người dùng cho phép model khác, thử cùng voice ID; một model có thể có quota riêng hoặc không hỗ trợ custom voice. Đổi model có thể đổi sắc giọng dù cùng voice ID, nên nghe điểm nối đoạn.

Mix nhạc đủ thấp dưới giọng; tham khảo mức cuối khoảng −14 LUFS, true peak không quá −1,5 dBTP. Kiểm tra bằng tai đầu, giữa, cuối và điểm đổi model. Quét MP4 xem có track audio, đoạn câm ngoài chủ ý, khung đen, đứng hình, font lỗi và thông tin bị chồng. Ghi kết quả và giới hạn thực tế trong `QC.md`.
