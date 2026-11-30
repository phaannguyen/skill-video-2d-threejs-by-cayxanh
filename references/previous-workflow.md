# Toon Shorts Studio

Dựng video dọc với nhân vật hoạt hình 2D trong bối cảnh 3D bằng Three.js và Remotion. Giọng kể tiếng Việt do Gemini TTS tạo. Video mặc định để trống phần phụ đề để bổ sung sau khi dựng.

## 1. Đưa vào dự án

Đặt cùng thư mục `toon-shorts-studio/` hai tệp `SKILL.md` và `README.md`. Nếu gửi file trực tiếp cho agent, gửi cả hai và bảo agent đọc `SKILL.md` trước. Nếu agent chỉ nhận tài liệu đính kèm, README này có đủ quy trình để thực hiện độc lập.

| Agent | Thư mục trong dự án | Cách gọi |
| --- | --- | --- |
| Codex | `.agents/skills/toon-shorts-studio/` | `$toon-shorts-studio` hoặc gọi tên trong yêu cầu |
| Claude Code | `.claude/skills/toon-shorts-studio/` | `/toon-shorts-studio` |
| Antigravity CLI | `.agents/skills/toon-shorts-studio/` | Yêu cầu dùng `toon-shorts-studio` |

Tài liệu cài đặt [Codex](https://learn.chatgpt.com/docs/build-skills), [Claude Code](https://code.claude.com/docs/en/skills), [Antigravity](https://antigravity.google/docs/skills).

Ví dụ yêu cầu để gửi cho agent.

```text
Dùng toon-shorts-studio. Đọc SKILL.md và README.md. Dựng video dọc từ
projects/lam-phat/input.txt, giữ nội dung thoại và nhắm khoảng 30 giây.
Nhân vật đầu tròn nối thân chữ nhật bo góc, tay chân que có cử động rõ.
Dùng cấu hình Gemini TTS trong README, không hiện chữ theo thoại.
Kiểm tra cảnh thử, rồi giao MP4, WAV giọng đọc và source dựng.
```

Kiểm tra `node --version`, `npm --version`, `ffmpeg -version` và `ffprobe -version` trước khi chạy. Dùng Node tương thích với phiên bản Remotion trong repo. Giữ các gói Remotion cùng phiên bản và dùng lockfile có sẵn. Python có thể dùng để gọi REST. Agent cần truy cập đến repo, asset, môi trường render có Chromium/WebGL và endpoint Gemini nếu tạo giọng mới. Đọc và dùng asset hiện có nếu đúng vai trò trong kịch bản và có quyền sử dụng.

## 2. Thứ tự dựng

| Bước | Công việc | Bằng chứng hoàn thành |
| --- | --- | --- |
| 1 | Đọc kịch bản, xác định tỷ lệ, thời lượng và phạm vi. Kiểm chứng sự kiện hoặc số liệu khi cần, ghi nguồn cho từng dữ kiện. | `script.json`, `STATE.md` |
| 2 | Chia câu theo cụm ý, chỉ định cách đọc. Tạo một câu thử Gemini và nghe trước khi chạy hết. | WAV thử và nhận xét phát âm, nhịp, sắc giọng |
| 3 | Tạo WAV từng câu, kiểm tra thiếu chữ, ghép thành giọng kể. Đo mốc bắt đầu/kết thúc và mốc nhấn. | `audio/voice.wav`, `timing.json`, tùy chọn `words.json` |
| 4 | Chia shot theo nội dung đã khóa thời gian. Chốt hành động, pose, đạo cụ, ánh nhìn, cỡ cảnh và chuyển cảnh cho từng ý. | `shots.json`, `cast.json`, bản xem thử |
| 5 | Dựng cảnh và hoạt họa. Render still đầu/giữa/cuối mỗi shot ở nửa kích thước và clip thử cho vài giây quan trọng, có tiếng khi đã có WAV. | `out/preview.mp4`, stills và ghi chú sửa |
| 6 | Render hình, mix/ghép audio, kiểm tra hình tiếng và file MP4. | `out/final.mp4`, `audio/voice.wav`, source dựng, `STATE.md` |

Mở đầu bằng một tình huống cụ thể khiến người xem muốn biết kết quả. Với chuyện dài có thể chia thành hook, bối cảnh, trở ngại, leo thang, giải thích và kết quả. Với clip giải thích 30 giây, dùng hook, ví dụ minh họa và kết luận nếu hợp tự nhiên. Lấy thời lượng mục tiêu để biên tập. Khi thoại người dùng đã chốt, giữ câu chuyện và báo nếu thời lượng thực tế vượt mốc thay vì cắt âm thanh. Dùng câu ngắn, dễ đọc thành tiếng và ngắt nhịp đúng chỗ. Tên riêng, số liệu quan trọng và ngữ nghĩa cần khớp bản gốc.

## 3. Tạo giọng đọc tiếng Việt với Gemini TTS

**Cấu hình ưu tiên** dùng model `gemini-3.8-flash-lite-tts`, giọng `voice_yq3l7g0sydnd` theo yêu cầu, thiên về nam trẻ, tự nhiên và truyền cảm. Lấy key từ biến môi trường `GEMINI_API_KEY`. Có thể cấu hình riêng `GEMINI_TTS_VOICE` để đổi giọng khi người dùng yêu cầu. Giữ key ở môi trường chạy, ngoài JSON dự án, log và gói chia sẻ.

Dùng mẫu REST sau cho từng câu hoặc cụm thoại đủ ngữ cảnh.

```python
import os

line = {
    "text": "Cùng mười nghìn đồng, sao hôm nay chỉ mua được một cái?",
    "style": "Giọng nam trẻ, nói tiếng Việt tự nhiên, tò mò nhẹ, nhấn vào một cái.",
}

payload = {
    "model": "gemini-3.8-flash-lite-tts",
    "input": [
        {
            "type": "user_input",
            "content": [
                {
                    "type": "text",
                    "text": line["text"],
                    "annotations": [
                        {
                            "type": "speech_metadata",
                            "style": line.get("style", "natural"),
                        }
                    ],
                }
            ],
        }
    ],
    "response_format": {"type": "audio"},
    "generation_config": {
        "speech_config": [
            {"voice": os.environ.get("GEMINI_TTS_VOICE") or "voice_yq3l7g0sydnd"}
        ]
    },
}
```

1. Gửi JSON UTF-8 bằng `POST https://generativelanguage.googleapis.com/v1beta/interactions` với `Content-Type: application/json` và header `x-goog-api-key` lấy từ môi trường. Dùng `style` cho sắc thái, tốc độ hoặc điểm nhấn của câu. Giữ lời cần đọc trong `text`.
2. Kiểm tra HTTP và trạng thái phản hồi. Đọc các phần `type == "audio"` trong `steps[]` có `type == "model_output"`, sau đó giải mã trường `data` từ Base64. Xác định định dạng theo header của bytes, metadata và ffprobe. Nếu dữ liệu là PCM thô, dùng đúng sample rate, số kênh, độ sâu bit và thứ tự byte theo metadata hoặc hợp đồng của API rồi đóng gói WAV. Chuẩn hóa các đoạn về cùng cấu hình WAV trước khi ghép, ví dụ mono 48 kHz PCM s16le.
3. Nghe câu thử để kiểm tra phát âm tiếng Việt, độ trẻ của giọng, cách ngắt và chữ cuối câu. Đối chiếu với mẫu cục bộ `E:\DỰ Án của Nguyên\threejs\vo-s1-raw.wav` nếu agent có quyền đọc. File mẫu dùng để nghe tham chiếu, không đính kèm vào payload này. Có thể dùng đường dẫn khác nếu người dùng gửi WAV sang môi trường đang chạy.
4. Xử lý `400` bằng cách kiểm tra payload và thông báo API, đặc biệt lỗi voice ID. Với `401/403`, kiểm tra key và quyền truy cập mà không in key. Với giới hạn tạm thời hoặc lỗi mạng/`5xx`, thử lại có giới hạn và tôn trọng `Retry-After` nếu có. Nếu voice ID bị từ chối, báo lỗi đúng dòng và giữ lựa chọn giọng cho người dùng. Với WAV đã có, chuyển sang đo timing từ WAV đó. Khi chưa có audio thật, ghi `timing_status: "provisional"` và dùng mốc tạm cho preview.
5. Tạo theo từng câu hoặc cụm ý, lưu theo ID như `audio/lines/l01.wav`. Tái dùng đoạn đã kiểm tra khi model, voice, text và style giữ nguyên. Nghe rà đoạn câm, cụt chữ, âm vỡ và nhảy sắc giọng. Tạo lại phần bị lỗi, hỗ trợ chỉnh dấu câu, số đọc và nhịp ngắt. Chỉ cắt khoảng im thừa sau khi nghe và giữ phần hơi nghỉ cần thiết.
6. Ghép `voice.wav` với khoảng nghỉ có chủ đích. Đo `start_ms`/`end_ms` từ vị trí mẫu âm thanh trong WAV ghép sau khi cắt hoặc chèn khoảng nghỉ. Nếu cần khớp từ khóa, căn chỉnh tiếng Việt từ WAV đã ghép bằng công cụ phù hợp hoặc nghe và đánh dấu trực tiếp. Ghi phạm vi đã đo. Chỉ chia đều thời lượng theo chữ khi làm preview tạm.

Tham khảo [Gemini Speech Generation](https://ai.google.dev/gemini-api/docs/interactions/speech-generation) và [danh mục model Gemini](https://ai.google.dev/gemini-api/docs/pricing). Khả năng phát đúng voice ID tùy API key và quyền sử dụng giọng. Xác nhận bằng câu thử thực tế trước khi tạo cả bài.

## 4. Dữ liệu dự án

Lưu JSON UTF-8. Dùng ID ổn định khi sửa. Ghi đường dẫn asset tương đối tính từ thư mục video. Đặt bộ dữ liệu sau trong `projects/<ten-video>/`.

| Tệp | Trường cần có |
| --- | --- |
| `script.json` | `title`, `lang`, `target_s`, `lines[]` với `id`, `text`, `style` và tùy chọn `original_text`. Ghi `facts[]` với `claim`, `source_url` cho dữ kiện có nguồn. |
| `timing.json` | `timing_status` là `measured` hoặc `provisional`, `duration_ms`, `lines[]` với `id`, `start_ms`, `end_ms`. |
| `words.json` | Tùy chọn. Ghi `words[]` với `line_id`, `text`, `start_ms`, `end_ms` khi đã căn từ hoặc cụm nhấn. |
| `cast.json` | `characters[]` với `id`, palette, trang phục, danh sách bộ phận, anchor khớp và pose chính. |
| `shots.json` | `fps`, `duration_frames`, `shots[]` với `id`, `line_ids`, `from_frame`, `to_frame`, `world_id`, `camera`, `actions[]` và chuyển cảnh nếu có. |
| `STATE.md` | Bước đã xong, tệp tạo ra, kết quả kiểm tra, việc còn lại và điều kiện để tiếp tục. |

Các khoảng dùng quy ước `[start, end)`. Chuyển mốc biên chung bằng `Math.round(ms * fps / 1000)` và dùng lại mốc đó cho hai shot liền nhau. Tổng frame dùng `Math.ceil(masterDurationMs * fps / 1000)`. Phủ timeline từ frame 0 đến hết và kiểm tra không có khe hở, khoảng âm hoặc shot 0 frame. Nếu có đoạn blend, ghi riêng thời lượng overlap trong kế hoạch camera. Không nhân đôi thời lượng của đoạn này. Hành động gắn từ khóa có thể đến trước 0–3 frame nếu nhìn tự nhiên và vẫn trong shot. Sau khi thoại thay đổi, cập nhật từ timing tới shot và bản ghép ở đoạn bị ảnh hưởng. Sau khi chỉ sửa pose/camera mà không đổi timing, giữ WAV đã duyệt.

## 5. Nhân vật, bối cảnh và camera

- **Nhân vật.** Dùng silhouette đầu tròn, thân chữ nhật đứng bo tròn, mắt đơn giản và tay chân que. Có thể bắt đầu với chiều cao khoảng 3–3,5 đường kính đầu. Tỉ lệ phải thống nhất giữa các cảnh. Vẽ trên Canvas2D trong suốt. Đặt pivot ở cổ, vai, hông và tách khớp khi cần. Khi đưa lên card, neo tại đế chân, đặt chiều sâu theo mặt sàn và giữ viền nhân vật độc lập với viền thế giới.
- **Chuyển động.** Mỗi ý có một hành động nhìn ra được, như chỉ vật, nhấc đồ, đổi ánh nhìn hoặc lùi vì bất ngờ. Tạo pose chuẩn bị, hành động, điểm nhấn và trở về. Dùng chớp mắt, thở, chuyển trọng tâm và rung quán tính vừa đủ. Khi đi, bố trí chân trụ đứng yên theo tọa độ thế giới lúc tiếp đất. Thêm bóng tiếp xúc mềm theo chân. Mỗi tay, chân giữ đúng vai trò qua các frame.
- **Bối cảnh.** Dựng tiền, trung và hậu cảnh để camera có parallax. Đặt nhân vật và đạo cụ kể chuyện ở lớp dễ đọc. Dùng ít đạo cụ lớn, hoa văn nhẹ và preset sáng ngày hoặc nắng ấm. Giữ độ tương phản giữa người và nền. Dùng asset nguyên bản hoặc asset repo được phép tái sử dụng.
- **Camera.** Xen góc toàn để hiểu không gian, trung để đọc cử chỉ, cận khi biểu cảm hoặc vật thể cần nhấn. Với cú lướt trong cùng không gian, nội suy vị trí và điểm nhìn qua khoảng 18–40 frame nếu phù hợp. Kiểm tra quỹ đạo qua cửa hoặc lối đi. Khi đổi địa điểm có thể dùng cut hoặc một vật tiền cảnh che chuyển tiếp. Giữ khoảng thở cho pose và tránh rung, zoom, DOF cùng lúc. Dùng blur nhẹ ở cảnh cận khi phải dẫn mắt, và giữ cảnh rộng đủ nét.
- **Code dựng.** Dùng chung module cấu hình kích thước, màu, tỉ lệ và ánh sáng. Tách dữ liệu shot khỏi rig và world. Tính mọi tư thế và camera theo frame của Remotion, ví dụ `useCurrentFrame()`. Với ngẫu nhiên, cố định seed. Dùng một nguồn thời gian cho xem trước và render để seek đến frame bất kỳ vẫn cho cùng kết quả.

Nếu người dùng chọn clip sinh bằng AI, giữ pipeline thoại và timeline ở trên. Thiết kế ảnh đầu/cuối, dùng lại bộ tham chiếu nhân vật, đồng nhất hướng chuyển động giữa hai clip rồi kiểm tra khớp độ dài thực sau khi cắt/ghép. Ghi trạng thái và xuất prompt cho cảnh thiếu công cụ hoặc quyền gọi API.

## 6. Xem thử, ghép và giao file

1. Kiểm tra stills đầu/giữa/cuối của từng shot và frame chuyển quan trọng. Render clip thử, bật tiếng khi đã có WAV. Ưu tiên hook, một đoạn cử động và một điểm chuyển cảnh. Kiểm tra clipping, lộ mép card, chân trượt, biểu cảm, hình tối bất thường, lệch hành động với chữ nhấn và cảnh lặp bố cục. Sửa đúng module gây lỗi.
2. Khi timing là `measured` và preview ổn, render composition dọc H.264. Nếu audio chưa nằm trong composition, xuất `out/picture.mp4` và đúng một `audio/mix.wav` theo thời lượng hình. Có thể dùng riêng voice nếu chưa có nhạc/SFX. Khi có nhạc, giảm phần nền trong đoạn có lời và kiểm tra đầu câu/cuối câu bằng tai. Chuẩn hóa loudness nếu cần, mục tiêu tham khảo −14 LUFS và true peak ≤ −1,5 dBTP. Pad phần lặng cuối có chủ đích theo mốc master trước khi ghép.
3. Chỉ dùng lệnh mux dưới đây khi `picture.mp4` đã có codec và pixel format phù hợp và hai đầu vào đã được khớp thời lượng. Nếu composition đã có bản mix đúng thì giữ bản xuất đó. Chạy lệnh từ thư mục video. Đặt đường dẫn Windows trong dấu nháy và lưu JSON ở UTF-8.

   ```bash
   ffmpeg -i out/picture.mp4 -i audio/mix.wav -map 0:v:0 -map 1:a:0 -c:v copy -c:a aac -b:a 192k -movflags +faststart out/final.mp4
   ffprobe -v error -show_streams -show_format -of json out/final.mp4
   ```
4. Kiểm tra độ phân giải, tốc độ khung hình, số track và thời lượng. Sai khác dài hơn một frame hoặc mức trễ padding hợp lệ của codec cần xem lại. Nghe đoạn đầu/cuối và điểm chuyển ở tốc độ thường. Phụ đề mặc định tắt trong composition và ở khâu mux. Chỉ xuất hoặc chèn caption khi người dùng yêu cầu. Giao MP4, WAV giọng riêng và vị trí source. Ghi rõ đầu ra nào còn là preview hoặc thiếu kiểm tra.
