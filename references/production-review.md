# Duyệt hình, chuyển động và tiếng

## Trước khi dựng

Ghi một dòng cho mỗi thay đổi nội dung hoặc không gian. Ví dụ “mầm xanh nhú lên” → khung cửa sổ sáng buổi sớm → mầm mọc từ chậu → lá mở ra → camera lướt nhẹ. Mẫu chạy được nằm trong `assets/starter/src/story.jsx`.

| Thành phần | Điều cần thấy trong preview |
| --- | --- |
| Bối cảnh | Phân biệt địa điểm hoặc thời gian ngay cả khi tắt tiếng. Đổi ít nhất những yếu tố giúp nhận ra cảnh, như hình phòng, mặt sàn, ánh sáng và đồ vật đặc trưng. |
| Diễn xuất | Ý chính tạo ra một thay đổi đọc được trong pose hay trạng thái vật thể. Kiểm tra ở tốc độ thường, trước và sau từ khóa. |
| Chi tiết phụ | Chọn vài chi tiết hợp chỗ đang kể. Ví dụ đèn LED chạy qua mặt tiền mới sơn, bụi bay trong quán vắng, màn hình tắt từng dãy. Cho chúng chuyển động nhẹ để người xem vẫn thấy hành động chính trước. |
| Bố cục | Giữ một điểm nhìn chính và khoảng trống ở vùng phụ đề. Đặt nhãn nhỏ gần vật hoặc ở khoảng trống, hiện đúng cue rồi thu lại. Nếu cảnh so sánh bị chật, tách hai vế theo nhịp kể hoặc đổi góc camera. |

## Ví dụ ưu tiên hoạt họa

- [Hạt rơi vào chậu](frames/starter-seed.png). Cử chỉ và hướng rơi dẫn mắt vào chậu. Phụ đề ở dưới, tách khỏi hành động.
- [Mầm nghiêng về phía sáng](frames/starter-sprout.png). Cửa sổ, mặt trời và dáng mầm kể ý chính. Đổi bối cảnh ở cue “Vài ngày sau”.

**Ví dụ áp dụng cho hai quán net**

| Lời kể | Cách dàn cảnh |
| --- | --- |
| “Quán A nhìn hơi cũ, quán B đèn LED đẹp” | Camera lướt từ biển phai trên quán A sang dải LED đổi màu trên quán B. Cho mặt tiền hiện rõ. Nếu cần giá, cho hiện từng số ở khoảng trống cạnh người mua khi họ chỉ vào quán. |
| “Kiểm kê tài sản” | Mở cửa theo cue, đưa camera vào bên trong. Quán A có dãy máy bật sáng nối tiếp. Quán B hiện ghế trống, màn hình cũ nhấp nháy và bàn phím hỏng. |
| “Giá bán so với giá trị bên trong” | Cho giá và nhóm đồ kiểm kê lần lượt ra hình, ví dụ đặt lên hai đĩa cân. Chỉ đưa cặp số cần so vào cùng khung lúc đọc phép tính, ở vùng có chỗ trống. |

Tránh lặp lời thoại thành các bảng “tên quán”, “giá bán” và “ruột bên trong” xuất hiện đồng thời trên mặt tiền. Dời chồng bảng đi chỗ khác vẫn làm mắt người xem phải đọc nhiều. Bỏ các dòng mô tả đã có trong lời hoặc chuyển chúng thành hành động và đạo cụ trước khi cân nhắc dời các con số còn lại.

## Dựng nhịp cho đoạn giải thích

1. **Tách theo ý nghe được.** Ghi lần lượt câu hỏi, thao tác, kết quả và phản ứng nếu có. Mỗi nhịp ghi cụm thoại kích hoạt, vật người xem cần nhìn, trạng thái trước và sau, điểm cắt hoặc khung hình cần kiểm tra. Nếu dùng mốc ước lượng, nghe đoạn WAV để chỉnh các chỗ đổi ý và lộ kết quả dễ nhận ra.
2. **Dùng đạo cụ người xem đã gặp.** Khi chuyển từ chuyện sang khái niệm, giữ một vật có thể nhận ra ngay. Cho vật đó mở ra, đổi tay, được cân, được thử hoặc cho thấy hệ quả theo nội dung. Chọn một hành động chính trong mỗi nhịp. Dùng camera cận khi cần thấy tay hoặc vật nhỏ, rồi mở khung khi cần thấy kết quả hoặc phản ứng. Đèn, bụi và chuyển động nền hỗ trợ không gian.
3. **Canh nhịp theo cấu trúc lời kể.** Khoảng 2–4 giây là gợi ý để rà những đoạn hình ít thay đổi. Nếu lời còn tiếp, cho vật đi tiếp tới đích hoặc chuyển sang bước tiếp theo đúng cụm thoại. Có thể giữ một nhịp ngắn để đọc kết quả. Zoom nhẹ, chữ nảy và hạt nền có thể nhấn nhịp, nhưng khi rà chất lượng hãy đếm các thay đổi làm rõ ý.
4. **Đưa chữ vào đúng lúc.** Đặt số cạnh vật đại diện cho số đó. Cho hiện các toán hạng theo thứ tự đọc và kết quả tại cue kết quả. Kiểm tra ở cỡ xem trên điện thoại, cả khi số đang chuyển động. Chừa vùng phụ đề và thu nhãn khi chuyển sang ý khác.

| Nhịp trong clip quán net | Hành động và điểm cần duyệt |
| --- | --- |
| Từ chuyện hai quán sang P/B | Mở mặt tiền để lộ máy bên trong. Cho giá và tài sản vào lần lượt, rồi hiện phép chia. Hai vế phải phân biệt được bằng vật đại diện. |
| Giải thích Book Value bằng ví dụ trong kịch bản | Quán đóng cửa. Nhà xưởng, máy móc và hàng tồn lần lượt chạy tới điểm bán, thành tiền rồi tiền đi tới các cổ đông. Kiểm tra vật thực sự đến đích và biến mất khi đổi thành tiền. |
| Tính cho quán A và B | Tiền và máy lần lượt vào hai đĩa cân, cân nghiêng khi đã đủ dữ kiện. Lộ 0.5 rồi 3.3 theo hai lượt thoại. Cho người mua phản ứng sau kết quả để kết thúc mỗi lượt. |
| So với giá cổ phiếu | Hai mức giá trượt vào theo lời, sau đó lộ tài sản và P/B tương ứng. Mắt phải nối được mỗi kết quả với đúng bên. |

Với chủ đề khác, lấy hành động từ câu chuyện mới. Ví dụ khi giải thích trợ lý bán hàng, cho một tin nhắn đi qua kiểm kho, chọn cỡ, đóng gói và giao hàng. Mỗi bước cần một kết quả mà bước sau có thể dùng.

## Trước khi giao

1. Mở một still của mọi bối cảnh, các khung vừa đổi cảnh và khung cuối. Nhìn cả khung, rồi tạm ẩn nhãn giải thích để kiểm tra. Người xem phải nhận ra địa điểm, vật chính và thay đổi đang xảy ra. Nếu hành động chỉ hiểu được khi đọc bảng, bổ sung diễn xuất hoặc thay góc nhìn. Khi bật nhãn lại, kiểm tra chữ có dấu, đạo cụ và mặt tiền vẫn rõ, phụ đề vẫn chỉ hiện một chữ.
2. Xem preview theo thời gian thực ở đoạn mở đầu, toàn bộ đoạn giải thích nếu có, và một chuyển cảnh. Với clip có giọng, nghe cụm thoại so với cue và phụ đề. Xem đoạn giải thích thêm một lượt khi ẩn các nhãn mô tả để kiểm tra người xem có theo được trình tự thao tác và kết quả. Ghi timestamp của chỗ hình chờ thoại, lộ kết quả sớm, che phụ đề hoặc khó hiểu. Sửa và xem lại khoảng đó ở tốc độ thường. Nếu mốc chia đều lệch dễ thấy, chỉnh các điểm lệch hoặc dùng công cụ căn theo WAV. Ghi rõ nếu còn ước lượng.
3. Mở MP4 đã xuất và kiểm tra đầu, giữa, đoạn nối WAV và câu cuối. Dùng ffprobe kiểm tra đủ video/audio và thời lượng. Có thể quét lỗi dài bằng lệnh sau, rồi nghe/xem lại những mốc bị báo để phân biệt lỗi với khoảng nghỉ có chủ ý:

   ```bash
   ffmpeg -hide_banner -i out/final.mp4 -vf "blackdetect=d=0.25,freezedetect=d=1" -af "silencedetect=n=-50dB:d=1" -f null -
   ```

4. Ghi `QC.md` với mốc cảnh đã mở, lỗi đã sửa, thông số MP4 và giới hạn timing hoặc âm thanh còn lại. Nếu thiếu tiếng hoặc chưa render, ghi đúng trạng thái trong `STATE.md` và giao đầu ra đã có dưới tên preview.
