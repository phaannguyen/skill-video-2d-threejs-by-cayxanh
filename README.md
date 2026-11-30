# Toon Shorts Studio

Skill dựng video dọc từ **bất kỳ kịch bản tiếng Việt nào** bằng nhân vật 2D dạng giấy trong bối cảnh 3D toon. Phong cách hình giữ nhất quán; địa điểm, đạo cụ, hành động, phép ẩn dụ và nhịp camera được thiết kế lại theo nội dung từng video. Mặc định 1080 × 1920, 30 fps, giọng kể và phụ đề một chữ trắng viền đen mỗi lần. Xem [quy tắc hình](references/approved-look.md).

## 1. Cài cho agent khác

Giải nén gói chia sẻ hoặc sao chép **toàn bộ thư mục** `toon-shorts-studio/` vào nơi agent đọc được. Gói chứa starter chạy được, script và ảnh tham chiếu. Trong phiên agent mới, chỉ cần gói này, kịch bản và môi trường có quyền chạy lệnh. Các lệnh bên dưới tính từ thư mục `toon-shorts-studio/` trừ khi ghi khác.

Yêu cầu môi trường: Python 3, Node/npm, ffmpeg/ffprobe, Chromium/WebGL để render Remotion + Three.js hoặc môi trường render tương đương. Kiểm tra phiên bản thực tế trước khi cài package; dùng lockfile của project và giữ các gói Remotion cùng phiên bản. Muốn tạo giọng mới cần quyền gọi API TTS. **Đặt API key trong biến môi trường `GEMINI_API_KEY`**, không dán vào script, project, log hoặc prompt chia sẻ.

Prompt mẫu để giao cho agent khác:

```text
Đọc SKILL.md trong thư mục toon-shorts-studio và làm theo phần khởi động nhanh trong README.
Khởi tạo project bằng scripts/studio.py, rồi thay câu chuyện mẫu bằng kịch bản tôi gửi.
Giữ nguyên lời thoại đã chốt. Dùng lại nhân vật, camera và phụ đề từ starter.
Giữ phong cách nhân vật giấy 2D trong thế giới 3D toon, nhưng thiết kế bối cảnh,
đạo cụ, cử động và camera riêng cho từng beat của câu chuyện này.
Phụ đề hiện từng chữ: trắng đậm, viền đen, đúng dấu tiếng Việt.
Để hình kể ý chính. Dùng đạo cụ, người và thay đổi trong cảnh theo cue.
Với đoạn giải thích, dùng chuỗi hành động có kết quả nhìn thấy được.
Xem hết đoạn giải thích ở tốc độ thường với giọng đọc và sửa những chỗ hình chờ thoại.
Khi cần đọc tên hay số, đặt nhãn nhỏ ở vùng trống, hiện đúng lúc rồi rút đi.
Nghe assets/voice/pb-fast-story.wav, đọc references/voice-direction.md.
Tạo đoạn thử bằng lời thật. Giữ nhịp nhanh, liền mạch và ít nhấn như mẫu
trước khi tạo cả bài. Dùng voice/model tôi chỉ định nếu truy cập được.
Tự mở ảnh still từng bối cảnh và một đoạn preview có chuyển cảnh để đối chiếu
với references/production-review.md. Sửa lỗi trước khi render cả video.
Giao final.mp4, voice.wav, source, STATE.md và QC.md. Ghi rõ mốc chữ còn ước lượng.

[DÁN KỊCH BẢN VÀ YÊU CẦU RIÊNG Ở ĐÂY]
```

Nếu đã có voice WAV hợp lệ, đưa vào project theo tên trong mục 4 và bỏ bước gọi API. Nếu muốn giọng khác, nêu voice/model hoặc yêu cầu agent thử các lựa chọn có sẵn; với voice đã chốt, agent không tự đổi khi API báo lỗi.

### Khởi động nhanh

1. Chạy `python scripts/studio.py init projects/video-moi`. Thư mục đích cần chưa tồn tại. Chạy `npm ci` trong project rồi quay lại thư mục skill.
2. Để thử môi trường, giữ ví dụ gieo hạt và chạy `python scripts/studio.py prepare projects/video-moi` rồi `python scripts/studio.py preview projects/video-moi`. Demo xuất MP4 540 × 960 với track im lặng. Đây là chế độ thử hình không cần key.
3. Thay `script.txt`, `script.json`, `cue-plan.json` và `src/story.jsx` bằng nội dung mới. Giữ `src/studio.jsx` và `src/index.jsx` để dùng chung nhân vật, cue, caption và camera. Trong `scenes`, cảnh đầu bắt đầu ở frame 0. Mỗi cảnh sau trỏ `start` vào tên cue và có `World` dựng nền, `Action` diễn xuất. Cue quyết định mốc đổi cảnh, nên bổ sung cue ở bất kỳ chỗ thoại đổi không gian.
4. Tạo WAV theo mục 4 và chạy lại `prepare`. Kiểm tra ảnh bằng `python scripts/studio.py still projects/video-moi --frame 45`, thay 45 bằng mốc muốn kiểm tra. Xuất thử bằng `preview` và sửa theo [tiêu chí duyệt](references/production-review.md).
5. Chạy `python scripts/studio.py final projects/video-moi` để xuất 1080 × 1920 và kiểm tra track bằng ffprobe. Lệnh dừng khi thiếu WAV hoặc một đoạn WAV câm hoàn toàn. Có thể dùng bản mix theo mục 5 nếu cần nhạc. Mỗi lần đổi thoại hoặc WAV, chạy lại `prepare` trước khi render. Sau khi căn chữ thủ công, giữ bộ timing đã căn và chỉ chạy lại cue nếu cần. `prepare` sẽ tạo lại mốc ước lượng.

Nếu phiên AI chỉ đọc tài liệu, dùng môi trường agent có terminal và có thể mở ảnh render để hoàn thành video. Nếu công cụ render báo lỗi, giữ source và ghi chính xác bước đã chạy được.

## 2. Giữ phong cách, đổi thế giới theo chuyện

Đọc toàn bộ lời kể và lập `beat-plan.md` **trước khi dựng**. Mỗi beat ghi: đoạn thoại/line ID, không gian và thời gian, vật quan trọng, hành động có nghĩa, biểu cảm, camera, cue từ khóa, background mới hoặc biến đổi nền. Đổi bối cảnh khi câu chuyện đổi địa điểm, ngày/đêm, góc nhìn, lựa chọn hoặc phép ẩn dụ. Có thể dùng cut, che bởi vật tiền cảnh hoặc camera glide; chuyển cảnh phải dễ hiểu. Mỗi 2–4 giây nên có thay đổi hình có nghĩa nếu lời kể cho phép, tránh lặp đúng một pose/nền.

| Loại nội dung | Cách chuyển nội dung thành hình (ví dụ, không phải khuôn bắt buộc) |
| --- | --- |
| Bán hàng | Page tin nhắn → kho kiểm hàng → bàn đóng gói → giao vận; bong bóng chat, thước size, kiện hàng chuyển động theo thoại. |
| Tài chính | Quyết định mua → tiền ra/vào → lịch đổi mốc → số liệu đếm theo lời kể; màu hai nhân vật hoặc hai lựa chọn giữ nhất quán. |
| Giáo dục/khoa học | Câu hỏi → mô hình đơn giản → thử nghiệm/biến đổi → kết luận; vật thể thay đổi trạng thái thay cho bảng chữ dài. |
| Lịch sử/tiểu sử | Địa điểm và mốc thời gian hiện rõ; đạo cụ/kiến trúc hợp thời; không đưa biểu tượng hiện đại vào cảnh cũ nếu kịch bản không yêu cầu. |
| Ẩn dụ/trừu tượng | Dựng không gian tượng trưng riêng cho ý đó, rồi quay lại không gian chuyện để người xem không lạc mạch. |

Giữ silhouette đầu tròn, thân bo góc, tay chân que, biểu cảm rõ và viền tím đậm. Bảng màu kem/san hô/xanh ngọc, ánh sáng mềm, nền có tiền/trung/hậu cảnh. Đạo cụ và nhân vật đổi trạng thái theo từ khóa. Camera lướt nhẹ. Phụ đề nằm trong vùng an toàn, cách vật kể chuyện. Xem kích thước, màu và caption ở [approved-look.md](references/approved-look.md).

Cho nhân vật, đạo cụ và phần nền nhận diện được chiếm không gian chính. Với thoại so sánh, cho người xem nhìn và thấy mỗi bên hoạt động trước, rồi hiện số ngắn đúng lúc. Biển hiệu gắn trên quán có thể mang chữ A/B. Giá có thể hiện cạnh tay người mua rồi biến mất khi camera đi vào trong. Dùng công thức ngắn ở một đoạn riêng nếu phép tính cần chữ. Mở preview và kiểm tra xem hành động có đủ rõ khi che các nhãn giải thích hay chưa. Xem ví dụ và cách chữa cảnh quá nhiều chữ trong [tiêu chí duyệt](references/production-review.md).

Với đoạn giải thích, lập riêng các nhịp thao tác và kết quả. Ví dụ trong clip P/B, người xem thấy quán mở, tài sản đi thanh lý, tiền được chia và cân nghiêng giữa hai thương vụ. Công thức xuất hiện ở nhịp tính. Dùng [hướng dẫn dựng nhịp](references/production-review.md#dựng-nhịp-cho-đoạn-giải-thích) để áp dụng cách làm này cho chủ đề mới và duyệt đoạn có tiếng trước khi render cuối.

## 3. Cấu trúc project và dữ liệu

Tạo thư mục riêng, ví dụ `projects/chu-de-moi/`:

```text
projects/chu-de-moi/
  script.txt            # lời kể gốc đã chốt
  script.json           # lời chia thành các đoạn TTS
  beat-plan.md          # mỗi beat: nền, hành động, đạo cụ, camera, cue
  cue-plan.json         # cụm thoại và hành động dự kiến
  STATE.md              # tiến độ, lỗi còn lại, cách chạy lại
  audio/                # WAV từng line, voice.wav và metadata
  src/                  # Remotion/Three.js hoặc source dựng tương đương
  out/                  # preview.mp4, final.mp4, stills
```

`script.json` tối thiểu:

```json
{
  "title": "Tên video mới",
  "lang": "vi",
  "lines": [
    {"id": 1, "text": "Câu đầu tiên đúng nguyên văn.", "style": "Vietnamese, natural, curious"},
    {"id": 2, "text": "Câu tiếp theo đúng nguyên văn.", "style": "Vietnamese, confident"}
  ]
}
```

Giữ `id` là số nguyên ổn định vì script TTS hỗ trợ `--line 1`. Nối `lines[].text` theo dấu cách và so với `script.txt`; không viết lại số liệu hoặc lời kể để ép thời lượng. Nếu người dùng yêu cầu rút gọn, lưu bản gốc và bản được duyệt riêng. Với thông tin có thể kiểm chứng, ghi nguồn trong project khi cần.

`cue-plan.json` tối thiểu (cụm từ phải xuất hiện **đúng ký tự** trong line đã chọn):

```json
{
  "cues": [
    {"id": "vat_xuat_hien", "line_id": 1, "phrase": "Câu đầu tiên", "visual_action": "vật chính trượt vào khung"},
    {"id": "nhan_vat_phan_ung", "line_id": 2, "phrase": "Câu tiếp theo", "visual_action": "nhân vật đổi pose và camera tiến gần"}
  ]
}
```

Hai ví dụ trên chỉ minh họa schema. Agent phải viết thoại, hành động và scene riêng từ kịch bản thật. Nếu một cụm lặp trong cùng line, thêm `"occurrence": 2` cho lần xuất hiện thứ hai. `make_cues.py` báo lỗi nếu phrase không khớp.

## 4. Tạo giọng, timeline và cue

Gói có [WAV mẫu giọng kể nhanh](assets/voice/pb-fast-story.wav). Làm theo [hướng dẫn nghe và sửa giọng](references/voice-direction.md) trước khi tạo cả bài. Để trống `style` để dùng mặc định nhanh, liền mạch và ít nhấn. Nếu phiên agent không nghe được WAV, gửi đoạn thử để người dùng nghe trước khi chạy hàng loạt khi chất giọng là yêu cầu chính.

Script TTS có sẵn tại `skills/voice-audio/scripts/tts_generate.py`. Mặc định script dùng `gemini-3.8-flash-lite-tts` và voice riêng `voice_yq3l7g0sydnd` của bộ video mẫu. **Voice này có thể không thuộc quyền API key của agent khác.** Thiết lập `GEMINI_TTS_MODEL`/`GEMINI_TTS_VOICE` theo yêu cầu dự án và xác nhận bằng một câu. Model/voice có thể đổi về sau; kiểm tra khả năng thực tế của API thay vì đoán từ tên. Không đưa key vào command line. Một ví dụ PowerShell để đặt key trong phiên hiện tại: `$env:GEMINI_API_KEY = (Read-Host 'Gemini API key')` (đừng ghi giá trị key vào lịch sử lệnh).

```bash
python skills/voice-audio/scripts/tts_generate.py projects/chu-de-moi --dry-run
python skills/voice-audio/scripts/tts_generate.py projects/chu-de-moi --line 1
python skills/voice-audio/scripts/tts_generate.py projects/chu-de-moi
python scripts/prepare_timeline.py projects/chu-de-moi
python scripts/make_cues.py projects/chu-de-moi
```

Nghe câu thử trước khi chạy cả bài. TTS lưu `audio/vo-s<ID>-raw.wav` cùng `.sha256` và `.tts.json`; chạy lại toàn bài sẽ dùng WAV đúng text/voice/style đã có, ghép `audio/voice.wav`. `prepare_timeline.py` tạo `timeline.json`, `timing.json`, `captions.json`, `words.json`, `public/voice.wav`; nếu thiếu WAV, nó tạo **preview im lặng** và báo `missing_wav`. Không dùng preview đó làm bản final. `make_cues.py` tạo `cues.json` gồm frame và hành động. Script tính mốc từng chữ theo tỷ lệ, đánh dấu `estimated: true`; nghe và chỉnh hoặc dùng aligner nếu cần khớp chính xác. Tạo lại timeline/cue sau mỗi lần đổi audio.

Nếu đã có WAV riêng, đặt đúng tên `audio/vo-s<ID>-raw.wav` cho từng line và tạo `.sha256` bằng SHA-256 của **chính chuỗi `text` UTF-8** trong `script.json`. WAV cần cùng số kênh, bit depth và sample rate trước khi ghép. Không tái dùng WAV khi lời khác. Có thể chọn WAV tham chiếu riêng qua `GEMINI_VOICE_SAMPLE` hoặc `audio/voice_reference.wav`. `--calibrate` chỉ in thời lượng và thông số của mẫu. Hãy mở WAV để nghe.

Khi gặp lỗi TTS: `404` với voice riêng thường là key không thấy/không có quyền voice, không kết luận hết credit; `429` là rate/quota, lưu WAV xong và đọc thời gian chờ trong phản hồi; `401/403` cần kiểm tra key/quyền mà không in key. Thử model khác khi người dùng cho phép, **giữ voice đã chốt** và nghe điểm nối vì sắc giọng có thể đổi. Nếu vẫn thiếu tiếng, tiếp tục hình/still với timing tạm, ghi `STATE.md`, rồi hỏi người dùng về quyền voice hoặc giọng khác.

## 5. Dựng, render và kiểm tra

Tách dữ liệu `script/timeline/cues` khỏi rig nhân vật và world. Mỗi pose, camera, đạo cụ và background phải là hàm của frame (`useCurrentFrame()` trong Remotion), để seek/render cho cùng kết quả. Mỗi shot ghi `world_id`, mốc frame, vị trí camera, nhân vật, hành động và chuyển cảnh; phủ từ frame 0 đến hết timeline, không có khoảng trống hay shot 0 frame. Chèn cue vào hành động với chuẩn bị → điểm nhấn → settle. Dựng background mới cho mỗi địa điểm/thời gian/ý trừu tượng; giữ thống nhất màu/viền để video vẫn cùng phong cách.

Render still **cho từng loại bối cảnh**, frame cue chính và frame đổi cảnh; sau đó render clip thử vài giây có tiếng. Kiểm tra lỗi dấu tiếng Việt, caption chỉ một token, chữ không che mặt/đạo cụ, mép card, chân trượt, cảnh quá tĩnh, cue sớm/muộn và background không hợp thoại. Khi ổn, render video dọc 1080 × 1920, 30 fps. Ghép giọng/nhạc nền với mức nhạc thấp dưới lời; nghe đầu, giữa, cuối và điểm nối WAV. Nếu picture chưa có audio, mux từ thư mục project:

```bash
ffmpeg -i out/picture.mp4 -i audio/mix.wav -map 0:v:0 -map 1:a:0 -c:v copy -c:a aac -b:a 192k -movflags +faststart out/final.mp4
ffprobe -v error -show_streams -show_format -of json out/final.mp4
```

Chỉ dùng lệnh mux khi picture và mix đã khớp thời lượng; nếu composition đã xuất final có audio đúng, kiểm tra trực tiếp file đó. Xác nhận 1080 × 1920, 30 fps, video + audio track, thời lượng đầy đủ; quét khung đen, đoạn câm bất thường và cảnh đứng lâu. `QC.md` ghi kết quả và giới hạn thật. Giao file MP4, WAV giọng đọc, source, `STATE.md` và `QC.md`; không gọi preview im lặng hoặc mốc phụ đề ước lượng là final đã hoàn chỉnh.
