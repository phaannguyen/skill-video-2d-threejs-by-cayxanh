---
name: qc-review
description: Kiểm tra video short sau render: hình, tiếng, phụ đề tiếng Việt và chuyển động theo thoại.
---

# QC Review

1. Xác nhận MP4 có track hình và tiếng, đúng kích thước/fps/thời lượng bằng ffprobe. Quét đoạn đen/trắng, đứng hình, cú nhảy hình và câm ngoài chủ ý; xem/nghe lại mốc bị báo để phân biệt lỗi với dụng ý. Nghe đầu, giữa, cuối và điểm đổi model TTS nếu có.
2. Xem still đầu/giữa/cuối cùng các cue quan trọng. Kiểm tra hành động xảy ra khi ý được nói, đạo cụ vào đúng hướng, số liệu hiện đúng, các lớp không đè nhân vật hoặc phụ đề. Cảnh dài không nên chỉ có nhân vật đứng và chữ thay đổi.
3. Kiểm tra font có đủ dấu tiếng Việt, mỗi phụ đề đúng một chữ khi người dùng chọn mặc định, trắng viền đen và không tràn vùng an toàn. Đếm token phụ đề so với script; không tự gọi timing ước lượng là đã align.
4. Ghi lỗi có frame và sửa đúng phần nguồn. Sau sửa, kiểm tra lại rủi ro cụ thể. Báo phần chưa kiểm chứng thay vì gọi preview thiếu tiếng là bản cuối.
