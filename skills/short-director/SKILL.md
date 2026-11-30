---
name: short-director
description: Điều phối dựng video short hoạt hình dọc từ kịch bản tiếng Việt bằng Toon Shorts Studio.
---

# Short Director

Đọc `../../SKILL.md`, `../../README.md` và `../../references/approved-look.md`. Tạo project riêng và `STATE.md`; giữ lời kể đã chốt nguyên văn. Với lời thoại do người dùng gửi, chia TTS theo ý, kiểm tra phép nối khớp bản gốc.

1. Kiểm chứng dữ kiện khi cần; khóa nội dung và hướng hình. Tạo một câu TTS mẫu rồi các WAV còn lại; ghi đúng trạng thái quota/voice và giữ WAV hợp lệ.
2. Từ WAV thật tạo timeline và cue cụm từ. Mỗi ý cần hành động rõ, không chỉ thay chữ trên người đứng yên. Tạo nhân vật, bối cảnh, đạo cụ theo nội dung video mới và tái dùng thư viện hình khi phù hợp.
3. Phụ đề mặc định một chữ trắng viền đen. Căn mốc chữ bằng công cụ hoặc nghe chỉnh tay; nếu chỉ chia đều trong WAV, ghi `estimated`. Render still và đoạn thử trước render full.
4. Ghép giọng và nhạc, kiểm tra bằng ffprobe, nghe/xem đầu giữa cuối, quét khung đen và đứng hình. Giao MP4 và source cùng giới hạn còn lại.

Người dùng có thể đổi giọng, caption, nhịp và look cho từng video. Không áp cổng duyệt cố định khi người dùng đã giao việc dựng.
