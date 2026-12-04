# Chiến lược khám phá website đặt bàn

Mục tiêu: tìm ra **mọi** đường đi mà một khách đặt bàn bằng tay có thể gặp, nhanh nhất có thể, và không đoán.

Chiến lược này ghép bốn kỹ thuật kiểm thử phần mềm đã được dùng lâu năm, chỉnh lại cho việc đặt bàn:

| Kỹ thuật | Trả lời câu hỏi | Dùng ở pha |
|---|---|---|
| Bản đồ trạng thái (state transition) | Website có những màn hình nào, đi từ màn nào sang màn nào? | Pha 2 |
| Phân nhóm giá trị + giá trị biên (equivalence partitioning, boundary value) | Mỗi ô nhập / lựa chọn có những nhóm giá trị nào cư xử khác nhau? | Pha 3 |
| Đoán lỗi (error guessing) và các "chuyến đi" khám phá (exploratory tours) | Người thật hay làm sai gì, hay gặp trục trặc gì? | Pha 3, 4 |
| Bão hoà (saturation) | Khi nào thì dừng? | Pha 6 |

Lý do không dùng danh sách tình huống cố định: mỗi website có màn hình, ô nhập và thông báo riêng. Danh sách cố
định vừa thừa (hỏi những thứ website không có) vừa thiếu (bỏ qua thứ riêng của website). Bản đồ trạng thái
lấy chính website làm nguồn, nên đủ theo đúng website đó.

---

## Pha 0. Chuẩn bị (1 lần mỗi phiên)

- Kiểm tra mở được trang đặt bàn bằng trình duyệt tự động. Nếu bị chặn mạng / thiếu tài nguyên (trang trắng,
  nút không phản hồi, lỗi tải script), đổi sang trình duyệt khác (trình duyệt cloud) ngay, đừng gỡ rối lâu.
- Dùng giao diện tiếng Anh nếu website có, vì nhãn nút ổn định hơn; ghi chú nếu khách Việt sẽ thấy bản tiếng Việt.
- Chuẩn bị dữ liệu giả rõ ràng là giả (vd. tên "Test", email để trống khi thử lỗi) để không bao giờ lỡ tạo
  một đặt bàn trông như thật.
- Mở được 2 phiên trình duyệt song song thì dùng: một phiên đi dọc luồng chính, một phiên thử nhánh phụ
  (nhóm đông, ngày xa...). Một số nhánh (thời gian giữ chỗ) cần chờ, chờ ở phiên này trong khi làm việc ở phiên kia.

## Pha 1. Trinh sát (khoảng 5 phút)

Mục tiêu: biết mình đang đối mặt với gì trước khi bấm sâu.

1. **Nhận ra nền tảng** từ đường link và giao diện: TableCheck, SevenRooms, OpenTable, eRestaurants /
   restaurants.sg, Bistrochat, Easytable, Google Form, form riêng trên website nhà hàng, trang khách sạn...
   Nếu đã từng khám phá nền tảng này, đọc lại kết quả cũ để biết nên chú ý đâu, nhưng vẫn phải đi thử, vì mỗi
   nhà hàng bật / tắt tính năng khác nhau (cọc, menu, câu hỏi, đăng nhập, giới hạn khách).
2. **Màn hình đầu tiên khách thấy là gì:** lời chào, popup chính sách, chọn cơ sở, chọn lịch ngay, form ngay,
   thông báo ngừng nhận đặt, trang lỗi.
3. **Đọc hết chữ chính sách nhà hàng ghi sẵn.** Chính sách thường nói trước các nhánh: cọc từ bao nhiêu khách,
   nhóm lớn liên hệ riêng, không nhận trẻ dưới X tuổi, giữ bàn bao lâu nếu đến muộn, huỷ trước bao lâu,
   chỉ phục vụ set menu, dị ứng phải báo trước. Mỗi câu chính sách có thể là một nhánh. Ghi lại nguyên văn.
4. **Ghi các bên tham gia** sẽ thành làn trên sơ đồ: chỉ có website, hay nhân viên nhà hàng gọi lại xác nhận,
   hay có cổng thanh toán, email / SMS gửi mã.

## Pha 2. Đi happy path và lập bản đồ trạng thái

Đi luồng bình thường nhất (2 người lớn, ngày trong tuần sắp tới, giờ giữa ca) đến **ngay trước nút gửi cuối cùng**.

Ở mỗi màn hình, ghi một "thẻ trạng thái":

```
TRẠNG THÁI: [tên ngắn, vd. "Trang chọn lịch"]
Nhận ra bằng: [tiêu đề / dòng chữ đặc trưng nguyên văn]
Thấy gì: [các ô, nút, lựa chọn, thông báo; nhãn nguyên văn]
Ô nhập / lựa chọn: [tên ô] - bắt buộc? - kiểu giá trị - giá trị mặc định
Nút: [tên nút nguyên văn] -> đi đâu
Thông tin website cho biết thêm: [giới hạn, ghi chú, đồng hồ đếm ngược...]
```

Bản đồ trạng thái là tập các thẻ này cộng các mũi tên giữa chúng. Đây là bộ xương của sơ đồ sau này.

Mẹo nhanh: ở mỗi trạng thái, liệt kê **tất cả** nút và lựa chọn nhìn thấy, kể cả cái không thuộc happy path
(nút đăng nhập, "Edit", "Back", "Show more", "See more experiences", chọn cơ sở khác...). Mỗi cái là một
mũi tên tiềm năng phải thử ở pha 3, trừ những nút nguy hiểm (gửi cuối, thanh toán, đăng nhập).

## Pha 3. Thử có hệ thống ở từng trạng thái

Đi lại từng thẻ trạng thái. Với mỗi thứ khách có thể tác động:

### 3a. Ô nhập chữ (tên, email, số điện thoại, ghi chú...)
Thử theo nhóm, mỗi nhóm 1 giá trị là đủ:
- Trống
- Hợp lệ điển hình
- Sai định dạng (email thiếu đuôi tên miền, số điện thoại có chữ, thiếu số, số máy bàn, số nước ngoài)
- Biên: rất ngắn, rất dài; ký tự có dấu tiếng Việt; ký tự đặc biệt
Ghi lại: website chặn ngay khi gõ, báo khi bấm tiếp, hay không báo gì. Thông báo nguyên văn.
Để không lỡ gửi thật: khi thử ô này, luôn để trống một ô bắt buộc khác.

### 3b. Lựa chọn số lượng (số khách, nhóm tuổi)
- Nhỏ nhất (thường 1), 0 nếu chọn được
- Điển hình (2)
- Ngưỡng chính sách (vd. cọc từ 5 khách, nhóm lớn từ 7 khách): thử đúng ngưỡng và ngưỡng trừ 1
- Lớn nhất website cho chọn, và lớn nhất + 1 nếu gõ được
- Kết hợp nhóm tuổi (có trẻ em, chỉ có trẻ em không có người lớn)
Ghi lại: lựa chọn nào bị khoá, kết quả tìm bàn thay đổi thế nào. Chú ý: website cho chọn không có nghĩa là
đặt được, phải bấm tìm bàn mới biết.

### 3c. Ngày
- Hôm nay, ngày mai, ngày trong tuần, cuối tuần
- Ngày đã qua (có bấm được không)
- Ngày xa nhất bấm được, ngày ngay sau đó
- Ngày nhà hàng đóng cửa (nhìn lịch xem ngày nào bị mờ / ghi "closed")
- Ngày lễ nếu đang gần (Giáng sinh, Tết)

### 3d. Giờ
- Đầu ca, giữa ca, cuối ca của từng ca (trưa / tối)
- Hôm nay: còn giờ nào, giờ sát hiện tại có không
- Giờ ngoài ca, giờ lệch bước (khách hay nói "7 giờ 10")
- Giờ hiện "còn" nhưng tìm bàn thì báo hết

### 3e. Nút và thứ tự thao tác
- Bấm nút đi tiếp khi chưa chọn đủ (chưa chọn giờ, chưa tick đồng ý)
- Bấm quay lại / "Edit" ở từng màn hình: quay về đâu, dữ liệu đã nhập còn hay mất
- Tải lại trang giữa chừng
- Mở lại link đặt bàn khi đang có lượt dở
- Các nút phụ: "Show more dates", gợi ý cơ sở khác, "See more experiences"...
  Bấm để xem nó dẫn đi đâu (trừ nút nguy hiểm).

### 3f. Lựa chọn bắt buộc của nhà hàng
Menu / set / trải nghiệm, khu vực ngồi, câu hỏi bắt buộc (dị ứng, mục đích, đồng ý chính sách):
- Liệt kê đủ các lựa chọn nguyên văn
- Thử bỏ qua: website báo gì
- Lựa chọn nào làm phát sinh cọc / trả trước / câu hỏi phụ

## Pha 4. Đoán lỗi theo kinh nghiệm người thật

Những thứ khách đặt tay hay gặp, phải chủ động tìm dù website không gợi ý:

- **Hết chỗ:** website gợi ý gì (giờ khác, ngày khác, cơ sở / nhà hàng khác, danh sách chờ), hay không gợi ý gì.
- **Hết thời gian giữ chỗ:** đồng hồ về 0 thì sao (bị đá ra, cảnh báo, vẫn cho gửi). Chờ thật đủ thời gian
  ở phiên phụ trong lúc làm việc khác.
- **Captcha / kiểm tra robot:** lúc vào trang, lúc gửi. Lần khám phá không gặp thì ghi "không gặp", vẫn giữ
  nhánh xử lý trên sơ đồ vì có thể bật lên lúc đông người.
- **Mã xác minh** qua SMS / email / Zalo trước khi xác nhận.
- **Bắt đăng nhập / tạo tài khoản.**
- **Cọc / trả trước:** mức tiền, điều kiện, trả ngay trên web hay nhà hàng gửi link sau.
- **Đặt được ngay hay chỉ là yêu cầu:** "Your request has been recorded, our staff will contact you" nghĩa là
  còn một bước nhà hàng xác nhận sau (thêm làn Nhà hàng).
- **Trùng đặt bàn**, **mất mạng sau khi bấm gửi**, **không nhận được email xác nhận.**
- **Chọn nhầm cơ sở / nhà hàng** khi website gộp nhiều cơ sở.

## Pha 5. Phần sau khi gửi

Mặc định không gửi thật. Ghi "CHƯA KIỂM CHỨNG" cho: trang thành công trông thế nào, mã đặt chỗ, email xác nhận,
lỗi khi gửi (bàn vừa hết, trùng, captcha lúc gửi, mã xác minh).

Lấy thêm manh mối không cần gửi: chính sách ghi "nhân viên sẽ liên hệ xác nhận", "deposit link will be sent
to your email", chữ trên nút gửi ("Confirm booking" khác "Request booking", "Pay 1,000,000₫").

Nếu người dùng cho phép đặt thật rồi huỷ: đặt với thông tin thật của người dùng, giờ ít khách, ghi lại mọi
màn hình, rồi huỷ ngay qua link huỷ và báo người dùng.

## Pha 6. Khi nào dừng (bão hoà)

Dừng khi đủ cả bốn:
1. Mọi trạng thái trong bản đồ đã ghé ít nhất một lần.
2. Mọi nút / lựa chọn nhìn thấy (trừ nút nguy hiểm) đã bấm thử ít nhất một lần.
3. Mọi ô nhập đã thử đủ các nhóm giá trị ở pha 3.
4. Ba lần thử gần nhất không lộ ra trạng thái mới hay thông báo mới.

Nếu không dừng được vì bị chặn (website lỗi, hết thời gian), ghi rõ phần nào chưa khám phá và lý do.

## Cách làm nhanh

- Đi thẳng pha 2 đến sát nút gửi trước, rồi mới thử pha 3 ở trạng thái gần cuối (form). Form là nơi nhiều
  tình huống nhất, và đến được form nghĩa là đã ghé mọi trạng thái trước.
- Thử nhóm giá trị của form trong một lần: điền nhiều ô sai cùng lúc, bấm gửi một lần, đọc hết thông báo lỗi.
  (Vẫn để trống ít nhất một ô bắt buộc.)
- Việc cần chờ (thời gian giữ chỗ) chạy ở phiên phụ, làm việc khác trong lúc chờ.
- Ghi thẻ trạng thái ngay lúc thấy, đừng để cuối mới nhớ lại.
- Chụp ảnh màn hình mỗi trạng thái mới: vừa để đối chiếu, vừa để người dùng kiểm.

## Bảng tình huống đầu ra

Mỗi dòng:

```
[Mã] [Tình huống] | [Kết luận: ĐÃ THẤY / CHƯA KIỂM CHỨNG / KHÔNG ÁP DỤNG] | [Website hiển thị gì, nguyên văn] | [Xử lý]
```

Mã tình huống đặt theo giai đoạn: V (vào trang), L (chọn lịch / số khách), T (tìm bàn), F (form),
C (cọc / thanh toán), G (gửi / xác nhận), K (thông tin khách đưa vào), S (sau khi đặt). Thêm số thứ tự.
Tình huống mới do website lộ ra thì thêm mã mới, đừng nhét vào mã có sẵn.
