# Kỹ thuật 2D trong cảnh 3D

Tài liệu này cô đọng các bài học có thể áp dụng từ một video Three.js/Remotion khác. Dùng khi dựng hoặc sửa **hình và chuyển động**; [approved-look.md](approved-look.md) quyết định palette, tỉ lệ khung và kiểu phụ đề của Toon Shorts Studio. Kịch bản, nhân vật, bối cảnh, số liệu và âm thanh của video tham chiếu không được tái sử dụng như nội dung mới.

## Nhân vật và cảnh

- Vẽ nhân vật trên Canvas2D/SVG theo layer đầu, thân, tay, chân và mặt; đặt thành billboard trong Three.js. Để nhân vật nhận ánh sáng của cảnh, có bóng tiếp xúc, và tách khỏi phép viền cạnh của thế giới 3D (`NOINK` hoặc cơ chế tương đương). Giữ viền nhân vật do chính hình vẽ tạo ra.
- Mỗi bước đi cần một chân trụ đứng yên tương đối với mặt đất. Dùng nhún thân và nghiêng nhẹ theo bước; chớp mắt ngắn, không lặp cử động phụ liên tục khi nhân vật đang nghe hoặc chờ. Cử chỉ chính chuẩn bị trước từ khóa rồi chạm điểm nhấn gần cue.
- Dựng tiền, trung, hậu cảnh có chất liệu và màu phân biệt. Vẽ đường nối, kẽ gạch, mép gỗ thành nét tối trong texture khi chúng là chi tiết bề mặt. Giữ sương xa cùng màu chân trời để cảnh lùi sâu mà không thành một mảng xám.
- Tránh đạo cụ cắt ngang mặt, thân hoặc đường đi của nhân vật. Xem lại vật gần camera sau mọi cú lướt; tiền cảnh bị cắt mép phải còn nhận ra được vật gì.

## Nét mực, ống kính, ánh sáng

- Với vật 3D cần viền, ưu tiên silhouette, mép chênh độ sâu và góc lồi có ý nghĩa; đừng viền mọi ranh giới sàn/tường hoặc chân trời. Độ dày nét nên gần ổn định theo kích thước màn hình và tăng theo độ phân giải xuất.
- Nếu dùng hậu kỳ, thứ tự hữu ích là **viền thế giới → độ sâu trường ảnh → bloom trên nguồn sáng → tone map → chỉnh màu**. Viền nằm cùng pass với blur có thể biến mất; nhân vật billboard không đi qua pass viền thế giới. Render still ở độ phân giải preview và final để phát hiện nét hoặc blur đổi tỉ lệ.
- Chỉ làm mờ nền ở cận/trung cảnh khi điều đó dẫn mắt về mặt hoặc vật chính. Wide shot nên đủ rõ để nhận địa điểm. Chọn tiêu điểm theo mắt hoặc hành động; không áp một mức mờ cho mọi shot.
- Ánh sáng có hướng nhất quán với bối cảnh. Dùng màu ấm ở vùng sáng và sắc lạnh nhẹ trong bóng khi hợp câu chuyện; ánh sáng từ cửa sổ hoặc đèn cần tác động cả đạo cụ lẫn nhân vật. Không áp bảng màu rực của video tham chiếu lên look pastel đã duyệt.

## Camera, âm thanh và kiểm tra

- Camera di chuyển để nối chủ thể hoặc làm rõ hành động. Với cú lướt thông thường, thử easing đối xứng khoảng 18–40 frame ở 30 fps rồi chỉnh theo khoảng cách thật; cú nhảy lớn về địa điểm/thời gian nên cắt hoặc chuyển cảnh rõ. Đừng dùng rung tay ngẫu nhiên để tạo cảm giác chuyển động.
- Hold có thể tiến nhẹ vào chủ thể, nhưng hành động chính vẫn phải diễn ra trong cảnh. Tác động mạnh có thể thêm cú rung ngắn khoảng 6–8 frame, giảm dần; chỉ dùng khi câu chuyện có va chạm. Mọi chuyển động, ánh sáng và biểu cảm phải là hàm của frame để seek trong Remotion cho cùng kết quả.
- Khóa thời lượng hình theo **WAV TTS thật** trước khi đặt nhạc/SFX. Canh tác động hình và âm vào cue cùng một timeline; khi đổi WAV hoặc thời lượng shot, tạo lại cue, caption và mix bị ảnh hưởng. Voice TTS là nguồn lời kể, nhạc và hiệu ứng chỉ hỗ trợ; kiểm tra bằng tai sau khi duck nhạc dưới giọng.
- Kiểm tra still của từng bối cảnh, shot cận, điểm đổi cảnh và khung cuối. Xem preview ở tốc độ thường để bắt chân trượt, vật che người, viền biến mất, blur quá mạnh, cảnh đứng yên, ánh sáng sai hướng và hành động lệch lời. Với MP4 cuối, quét frame đen/trắng/đứng hình và xác nhận audio thật bằng ffprobe.

Các con số là điểm bắt đầu để thử bằng mắt, không phải tiêu chuẩn cưỡng ép cho mọi video. Phụ đề tiếng Việt và Gemini TTS vẫn theo quy trình chính của bộ skill này.
