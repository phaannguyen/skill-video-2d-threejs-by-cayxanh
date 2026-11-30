---
name: world-forge
description: Dựng bối cảnh 3D toon 3 lớp (texture vẽ tay, hero props, nền phẳng xa) đúng palette style-lock. Dùng khi script sang bối cảnh mới.
---
0. Lập bảng bối cảnh cho từng beat: địa điểm, thời gian, ánh sáng, sàn/tường và đạo cụ nền nhận diện được. Khi câu chuyện đổi địa điểm hoặc chuyển sang phép ẩn dụ, thay các yếu tố này theo cue thay vì kéo một background xuyên video. Giữ palette chung và khoảng trống cho nhân vật, bảng thông tin, phụ đề.
1. LỚP 1 Texture: vẽ/generate texture tranh vẽ tay (gỗ, gạch, ngói, terrazzo...) seam tô tối màu.
   Interior mặc định dùng interior_palette_from_user_frame trong style_lock.json.
2. LỚP 2 Hero props: vật lớn đặc trưng dựng 3D low-poly toon 2 tông (hoặc gen model 3D).
   Props nhỏ (thùng, ghế, chai) viết bằng primitive trong code, không gen.
3. LỚP 3 Bầu trời/hậu cảnh xa: chọn ảnh painted hoặc geometry đơn giản theo góc camera và mức parallax cần có. Dùng blur nhẹ khi cần tách chủ thể; fog nên hòa với màu chân trời của ánh sáng hiện tại.
4. Tuyến B: xuất background plate 9:16 không nhân vật, cùng palette + hướng nắng,
   lưu projects/_library/worlds/<id>/ cho mọi shot dùng chung.
5. Kiểm tra đường nhìn từ mọi camera key và khung chuyển động: vật không được che chủ thể hoặc biến thành mảng khó nhận ra ở mép khung. Vẽ seam tối trong texture, chọn viền 3D theo silhouette/góc lồi khi cần; xem [kỹ thuật hình và chuyển động](../../references/threejs-look-and-motion.md).
