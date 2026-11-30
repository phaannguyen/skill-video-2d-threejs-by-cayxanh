---
name: scene-render
description: Render nhân vật 2D và bối cảnh 3D toon trong Remotion, kiểm tra hoạt cảnh theo cue và xuất MP4.
---

# Scene Render

Dùng Three.js + Remotion tại 1080 × 1920, 30 fps. Lấy màu, bố cục, caption và ngôn ngữ chuyển động từ `../../references/approved-look.md`. Tách rig nhân vật, world, caption, timeline và cue để tái sử dụng giữa nhiều video. Mọi pose, camera và số đếm phải tính từ frame, không phụ thuộc lần render trước.

Khi thêm hậu kỳ, dùng [thứ tự viền, DOF, bloom, tone map và grade](../../references/threejs-look-and-motion.md). Giữ billboard nhân vật ngoài pass viền thế giới và scale tham số tính bằng pixel theo độ phân giải xuất. Kiểm tra still để chắc nét, blur và bóng tiếp xúc còn đúng ở preview lẫn final.

Đặt hành động theo cue của cụm thoại: vật/nhân vật xuất hiện, thay trạng thái, dòng tiền/đồ vật đi đúng hướng, số đếm thay đổi. Camera lướt nhẹ hỗ trợ parallax nhưng không thay cho hành động. Render still ở đầu/giữa/cuối và điểm chồng lớp, rồi clip thử có tiếng trước khi render full. Kiểm tra font tiếng Việt, vật bị cắt, thẻ che mặt và caption đè nội dung.

Khi render trên Windows, đặt TEMP/TMP sang ổ đủ trống nếu cần. Sau render kiểm tra track audio thực tế; nếu composition có tiếng sai hoặc câm, mux lại bản mix đúng bằng ffmpeg và kiểm tra đầu ra. Không coi file chỉ có hình hoặc nhạc là video hoàn chỉnh khi người dùng yêu cầu lời kể.
