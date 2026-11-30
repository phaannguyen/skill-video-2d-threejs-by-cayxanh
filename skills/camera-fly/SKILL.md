---
name: camera-fly
description: Lập shot plan và chuyển cảnh bay kiểu dolly liên tục của RicksClips. Dùng sau khi có words.json. Mọi shot mở đúng vào từ đầu câu thoại, phản ứng hình rơi trước từ 0-3 frame.
---
## Tuyến A — bay thật trong không gian 3D
1. Mỗi beat 1 shot; CAMS key {frame, s: f => {pos, look, fov, roll}}.
2. Với cú lướt thông thường, thử smootherstep 18–40 frame rồi xem preview để điều chỉnh tốc độ theo khoảng cách và vật cản. Khi nhảy lớn về không gian/thời gian, dùng cut, xfade hoặc chuyển cảnh có động cơ hình rõ ràng.
3. Fly-through: đường camera XUYÊN qua cửa/hành lang/khe props sang phòng kế; prop tiền cảnh
   lướt sát ống kính tạo wipe tự nhiên (~1/3 số shot).
4. Hold có thể push-in nhẹ khi hỗ trợ nhịp kể; diễn xuất và đạo cụ vẫn phải đổi trạng thái theo thoại. Roll hoặc rung ngắn chỉ dùng khi hành động cần, không dùng thành hiệu ứng mặc định.
5. Dùng flash hoặc đổi ánh sáng khi đó là cách rõ nhất để diễn tả cú nhấn, thay đổi thời gian hay trạng thái trong câu chuyện hiện tại.
6. Dùng DOF có chọn lọc: cận/trung cảnh ưu tiên mắt hoặc vật chính, wide đủ nét để nhận bối cảnh. Xem [kỹ thuật hình và chuyển động](../../references/threejs-look-and-motion.md).
## Tuyến B — bay bằng chuỗi keyframe
1. Shot N kết thúc: "camera accelerates forward through the doorway, motion blur streaks,
   whip-pan energy". Lấy LAST FRAME clip N.
2. Nano Banana edit: last frame N + plate bối cảnh N+1 -> FIRST FRAME shot N+1
   (cùng hướng chuyển động, cùng blur, nhân vật vị trí mới).
3. Gen clip N+1: Veo 3.1 first+last frame (4/6/8s, tắt audio native) hoặc Kling 2.5 start+end
   (5/10s) -> hai clip nối như MỘT cú máy liền.
4. Fallback: ffmpeg xfade zoomin/smoothleft 0.3-0.5s (ghi vào shots.json).
