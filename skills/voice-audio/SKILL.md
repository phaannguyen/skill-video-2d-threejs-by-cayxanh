---
name: voice-audio
description: Tạo giọng kể tiếng Việt nguyên văn bằng Gemini TTS, kiểm tra quyền voice, quota và mốc thời gian WAV.
---

# Voice Audio

Đọc [hướng dẫn giọng kể](../../references/voice-direction.md) và nghe [mẫu kể nhanh](../../assets/voice/pb-fast-story.wav) cùng đoạn thử của kịch bản mới trước khi tạo hàng loạt.

Dùng model và voice đã chọn cho project. Script TTS có mặc định từ video mẫu (`gemini-3.8-flash-lite-tts`, `voice_yq3l7g0sydnd`), nhưng voice riêng có thể không thuộc quyền key của agent khác; kiểm tra bằng một câu. Dùng `GEMINI_API_KEY` trong môi trường, không lưu hoặc in key. Khi người dùng đã cho phép model khác, thử model đó với **cùng voice ID** qua một câu mẫu. Không đổi giọng chỉ vì model cũ hết quota.

1. Lưu lời kể gốc và chia thành đoạn đủ ngữ cảnh. `text` chỉ chứa lời cần đọc; không thêm chỉ dẫn vào lời thoại. Kiểm tra phép nối các đoạn khớp bản gốc. Dùng `speech_metadata.style` nếu model hỗ trợ; model cũ có thể trả 400 với trường này.
2. Kiểm tra `GET /v1beta/voices/<voice_id>`. 404 là không có quyền hoặc không tìm thấy voice; 429 là giới hạn, ghi thời gian retry. Test tạo audio thật một đoạn trước khi chạy hàng loạt. Model 2.5 có thể chỉ chấp nhận giọng tích hợp; không âm thầm thay voice.
3. Ghi WAV RIFF nguyên bản theo từng đoạn, sidecar hash của lời thoại và thông tin model/voice. Tái dùng WAV hợp lệ; không tạo file rỗng khi API lỗi. Nếu 429 giữa chừng, báo ngay số đoạn đã xong, giữ file đó và thử model khác cùng voice nếu được phép.
4. Ghép WAV, đo mốc đầu/cuối từng đoạn và nghe điểm nối khi đổi model. Mốc từng chữ cần align bằng công cụ hoặc nghe chỉnh tay; chia đều theo số token chỉ là `estimated`. Tạo lại cue và caption khi thời lượng audio đổi.
5. Giảm nhạc dưới giọng và kiểm tra đoạn đầu, giữa, cuối; tham khảo mục tiêu −14 LUFS và true peak không quá −1,5 dBTP. Ghi lỗi phát âm, thiếu chữ, đoạn câm hoặc nhảy giọng để tạo lại đúng đoạn.

Mẫu request và cách giải mã WAV trong `../../README.md`; script thực thi tại `scripts/tts_generate.py`.
