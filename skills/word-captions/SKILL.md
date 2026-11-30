---
name: word-captions
description: Tạo phụ đề tiếng Việt từng chữ, trắng đậm viền đen và đồng bộ với WAV cho video dọc.
---

# Word Captions

Mặc định một token tách theo khoảng trắng mỗi lần, giữ nguyên dấu câu và dấu tiếng Việt; người dùng có thể đổi số từ hoặc tắt caption. Dùng mốc từng từ đã align nếu có. Nếu chia đều theo thời lượng WAV từng đoạn, ghi `estimated: true` và nghe chỉnh đoạn nói nhanh, số nhiều âm tiết hoặc khoảng nghỉ.

Tại 1080 × 1920: Segoe UI hoặc font có glyph tiếng Việt, khoảng 84 px, weight 900, fill trắng, viền đen khoảng 5 px, bóng đen nhẹ, căn giữa ở vùng đáy khoảng 210 px. Không dùng hộp nền. Cho pop nhẹ tối đa 0,25 giây, kiểm tra chữ dài không cắt mép. Render thử các chữ có dấu trước khi render cả video.

Caption là một khoảng `[from, to)` theo frame; kiểm tra phủ đủ lời, không trùng hoặc thiếu token. Nếu dùng ASS, ánh xạ tương đương và kiểm tra thứ tự lớp để viền không nuốt chữ.
