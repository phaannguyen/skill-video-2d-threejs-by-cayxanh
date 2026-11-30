---
name: genvideo-shots
description: Sinh gói prompt keyframe (Nano Banana) và prompt video 4-10s (Veo 3.1/Kling 2.5) cho từng shot, giữ nhất quán nhân vật bằng reference images, nối chuyển cảnh bằng first-last frame. Dùng cho tuyến B.
---
1. KEYFRAME (mỗi shot 2 ảnh first+last, 9:16):
   [khối style từ style_lock] + "Background: [plate, palette + hướng nắng]. Characters: [tên]
   wearing [trang phục], [emotion], [pose], positioned [vị trí]. Camera: [low wide 24mm / CU],
   [DOF]. Lighting: [day/golden]." Gửi kèm <=4 ref nhân vật + 1 plate cho MỌI lần gọi.
   Negative: [khối negative của style_lock].
2. VIDEO PROMPT (tiếng Anh, 4 phần): "Motion: [hành động nhỏ đúng chất puppet].
   Camera: [glide forward 0.8s eased / push-in / fly through doorway + motion blur].
   Timing: [hành động ở giây X khớp words.json]. Style lock: flat 2D cutout characters stay
   perfectly flat with thick plum outlines, 3D toon set, no style drift, no morphing faces,
   no extra limbs." Veo 3.1: 4/6/8s, first+last frame, 9:16, TẮT audio native.
   Kling 2.5 Turbo Pro: 5/10s, start+end frame, 1080p.
3. Nối cảnh theo chaining trong camera-fly (last frame N -> edit thành first frame N+1).
4. Ghi shots.json [{file,dur,transition,tdur}] + prompts.log; shot lỗi re-roll từ prompt đã sửa.
5. Có API key: tự gọi API, tải clip về assets/. Không key: xuất gói prompt + hướng dẫn dán tay,
   chờ user bỏ clip vào assets/ rồi assemble.
