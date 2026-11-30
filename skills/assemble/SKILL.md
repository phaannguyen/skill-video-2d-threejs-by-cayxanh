---
name: assemble
description: Ghép clip/render + mix audio + burn caption thành final.mp4 bằng ffmpeg. Dùng sau khi có đủ assets và audio.
---
1. Chạy: python scripts/assemble.py projects/<ten>   (ffmpeg phải trong PATH).
2. Tuyến A: shots.json 1 entry (render liền mạch) -> chỉ mux audio + caption.
   Tuyến B: N entry -> tự ghép bằng chuỗi xfade, transition lấy từ shots.json.
   ffmpeg cũ (<4.3) không có xfade -> script tự fallback cắt cứng + cảnh báo nâng cấp.
3. Windows CMD trước khi chạy: chcp 65001 và set PYTHONUTF8=1.
4. Cần audio/voice.wav (từ tts_generate.py); có audio/music.mp3 thì tự duck + loudnorm.
5. Xong mở out/final.mp4 cho Nguyên xem rồi chuyển qc-review.
