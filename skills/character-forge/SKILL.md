---
name: character-forge
description: Tạo và diễn xuất nhân vật 2D dạng giấy trong cảnh 3D toon, bằng Canvas2D/SVG hoặc ảnh, khi kịch bản cần nhân vật hay biểu cảm mới.
---
## Tuyến A (mặc định — vẽ bằng code)
1. Dùng nhân vật trong starter làm mốc tỉ lệ và màu theo `../../references/approved-look.md`. Có thể vẽ trên canvas 600 × 1000 hoặc hệ tọa độ khác; giữ đầu lớn, thân bo góc, tay chân que, mắt chấm và viền tím đậm `#241726`. Tạo quần áo, tóc và phụ kiện theo vai trò mới, không chỉ thay màu nhân vật mẫu.
2. Tách đầu, thân, tay, chân và mặt để đổi pose/biểu cảm cần cho các beat của kịch bản. Không cần tạo cố định một số lượng biểu cảm nếu câu chuyện không dùng.
3. Bước đi có chân trụ bám mặt đất; thân nhún và nghiêng nhẹ theo bước. Chớp mắt ngắn, tránh idle lặp liên tục làm phân tán hành động chính. Cử chỉ quan trọng chạm điểm nhấn gần cue thoại.
4. Đặt nhân vật thành billboard hướng camera, tách khỏi viền thế giới 3D (`NOINK` hoặc tương đương), cho nhận ánh sáng cảnh và có bóng tiếp xúc. Kiểm tra hướng nắng trên nhân vật và nền cùng khung hình.
5. Khi một nhân vật có thể tái dùng, lưu layer và metadata trong thư viện project. Xem thêm [kỹ thuật hình và chuyển động](../../references/threejs-look-and-motion.md).
## Tuyến B (gen ảnh)
1. Prompt: "Flat 2D cartoon cutout character, single full body, front view, bean-shaped round
   head (height/width 0.94), head ~40% of total height, dot eyes, rounded-rectangle vertical
   torso, thin stick limbs with ink-dot hands, thick dark plum outline #241726 heavier on the
   lower edge, flat cel colors [palette], plain white background, no gradients, no cast shadow."
2. Tạo các biểu cảm thật sự cần cho chuyện, giữ cùng một thiết kế đầu và tách nền. Dùng ảnh tham chiếu nhân vật và plate cảnh khi sinh thêm pose để giữ nhất quán.
3. So tỉ lệ đầu/thân, nét viền, màu và khả năng gắn rig với look đã duyệt; sửa hoặc sinh lại ảnh lệch rõ trước khi dựng hàng loạt.
