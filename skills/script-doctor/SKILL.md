---
name: script-doctor
description: Chia kịch bản tiếng Việt thành đoạn TTS và beat dựng hình mà vẫn giữ lời kể người dùng đã chốt.
---

# Script Doctor

Nếu người dùng đưa lời kể hoàn chỉnh, lưu `script.txt` và giữ nguyên văn từng câu, thứ tự, số liệu, dấu câu trong `script.json.lines[].text`. Chỉ chia đoạn theo ý để tạo TTS, gắn nhãn beat và gợi ý cảnh; kiểm tra phép nối các đoạn khớp bản gốc. Không ép vào công thức sáu beat, không rút ngắn để đạt số giây mục tiêu.

Nếu người dùng yêu cầu viết hoặc sửa lời thoại, mới dùng cấu trúc hook → câu chuyện → chuyển biến → kết luận khi hợp nội dung. Ghi bản gốc và bản biên tập riêng để người dùng dễ đối chiếu. Chỉ dẫn diễn giọng ở `style`, không chèn vào `text`. Dữ kiện cần nguồn thì ghi nguồn, không tự sửa một ví dụ hư cấu thành lời khuyên tài chính chắc chắn.
