# Gợi ý tình huống (danh sách nhắc việc, không phải danh sách đủ)

Dùng danh sách này **sau** khi đã đi bản đồ trạng thái, để soát xem có loại tình huống phổ biến nào chưa thử.
Website có thứ không nằm ở đây thì thêm tình huống mới. Thứ ở đây mà website không có thì ghi KHÔNG ÁP DỤNG kèm lý do.

Mỗi dòng: tình huống — cần nhìn gì trên website — cách xử lý chuẩn của agent.

## K. Thông tin khách đưa vào (agent kiểm trước khi mở website)

- **Thiếu trường bắt buộc** — website bắt buộc những gì — hỏi khách đúng trường còn thiếu, không đoán.
- **Thừa thông tin không có chỗ điền** (ghế em bé, bàn cửa sổ, bánh sinh nhật, dị ứng) — có ô ghi chú không,
  giới hạn bao nhiêu chữ — đưa vào ghi chú; không có ô ghi chú thì báo khách tự dặn nhà hàng.
- **Sai trường / lẫn trường** (đưa số điện thoại vào chỗ email, họ tên đảo thứ tự) — website tách Họ / Tên không —
  tách theo quy ước, không chắc thì hỏi.
- **Email sai** (thiếu @, thiếu đuôi, gõ nhầm "gmial.com") — thông báo lỗi nguyên văn — hỏi lại, không tự sửa.
- **Số điện thoại sai** (thiếu / thừa số, có chữ, số máy bàn, số nước ngoài) — dạng số nào được nhận, đổi mã
  quốc gia được không — hỏi lại; số nước ngoài thì đổi mã quốc gia nếu được.
- **Tên có dấu, tên rất dài, chỉ có một chữ** — website nhận không — điền đúng như khách đưa.
- **Ngày nói tự nhiên** ("mai", "thứ 7 tuần sau") hoặc **mơ hồ** (03/04 là ngày 3 tháng 4 hay ngày 4 tháng 3) —
  — quy ra ngày cụ thể kèm thứ, đọc lại cho khách xác nhận.
- **Giờ mơ hồ** ("7 giờ" không rõ sáng tối, "buổi trưa") — — hỏi lại.
- **Ngày / giờ đã qua, quá xa, ngoài giờ mở cửa, lệch bước giờ** — giới hạn của website — báo khoảng hợp lệ,
  đưa giờ gần nhất cho khách chọn, không tự làm tròn.
- **Số khách 0, không có người lớn, vượt giới hạn online** — giới hạn và thông báo của website — nhóm lớn thì
  chuyển khách liên hệ nhà hàng.
- **Có trẻ em / người già / em bé** — website chia nhóm tuổi không, nhà hàng có không nhận trẻ dưới X tuổi
  không — điền đúng nhóm, báo trước nếu nhà hàng không nhận.
- **Đặt hộ người khác** — có ô tên người đến ăn riêng không — dùng tên người đến ăn, ghi người liên hệ vào ghi chú.
- **Khách không có / không muốn đưa email** — email bắt buộc không — báo khách nếu bắt buộc.
- **Yêu cầu vượt khả năng đặt online** (phòng riêng, sự kiện, bao trọn, chọn đúng một bàn) — — chuyển liên hệ nhà hàng.
- **Khách đổi ý giữa chừng** — nút sửa / quay lại, dữ liệu có mất không — quay lại đúng bước.
- **Khách muốn đặt nhiều bàn / nhiều khung giờ cùng lúc** — — làm từng lượt, hỏi lại khách.

## V. Vào trang đặt bàn

- Trang đầu tiên là gì: lời chào, popup chính sách phải đồng ý, chọn cơ sở, chọn lịch, form.
- Popup cookie / quảng cáo / chọn ngôn ngữ che màn hình.
- Trang chậm, trắng, lỗi — thử lại tối đa 3 lần, vẫn lỗi thì chuyển khách.
- Hàng đợi / phòng chờ lúc đông người.
- Captcha / kiểm tra robot ngay khi vào — không tự giải, chuyển khách.
- Ngừng nhận đặt online, trang không tồn tại, đường link đặt bàn đã đổi.
- Nhiều cơ sở / nhiều nhà hàng trên cùng trang — chọn đúng cơ sở.
- Website nhớ lượt đặt dở trước đó và tự mở lại.
- Bắt đăng nhập / tạo tài khoản — không đăng nhập thay khách, chuyển khách.

## L. Chọn ngày, giờ, số khách, lựa chọn của nhà hàng

- Cách chọn số khách (một ô hay theo nhóm tuổi), giới hạn từng ô, ô bị khoá khi đủ số.
- Cách chọn ngày, ngày mờ, sang tháng sau, ngày xa nhất, ngày đóng cửa, ngày lễ.
- Cách chọn giờ, các ca, bước giờ, giờ hôm nay còn lại.
- Bấm đi tiếp khi chưa chọn đủ — website phản ứng gì (báo lỗi, không làm gì).
- Phải chọn khu vực ngồi (trong nhà / ngoài trời / quầy bar / phòng riêng).
- Phải chọn menu / set / trải nghiệm; số phần phải bằng số khách; menu có câu hỏi bắt buộc.
- Có thời lượng bữa ăn, giờ phải trả bàn.

## T. Kết quả tìm bàn

- Còn bàn: sang bước nào, có giữ chỗ tạm không, giữ bao lâu.
- Hết bàn đúng giờ: gợi ý giờ khác, ngày khác, cơ sở / nhà hàng khác, danh sách chờ, hay không gợi ý.
- Gợi ý nhà hàng khác cùng hệ thống — báo rõ là nhà hàng khác, chỉ chọn khi khách đồng ý.
- Giờ hiện còn nhưng bấm vào báo hết.
- Hết thời gian giữ chỗ — bị đá ra hay vẫn cho gửi.

## F. Điền form

- Danh sách ô bắt buộc / không bắt buộc, tên nguyên văn.
- Mã quốc gia số điện thoại mặc định.
- Câu hỏi bắt buộc của nhà hàng và các lựa chọn.
- Ô tick đồng ý điều khoản / chính sách huỷ.
- Ô tick nhận quảng cáo — không tick nếu khách không yêu cầu.
- Nút đăng nhập Facebook / Google / Zalo / Apple — không dùng.
- Thông báo lỗi khi để trống, khi sai định dạng (nguyên văn).
- Giới hạn chữ ô ghi chú.
- Quay lại sửa lịch thì dữ liệu form còn hay mất.

## C. Cọc, thanh toán

- Có cọc / trả trước không, bao nhiêu, theo điều kiện nào (số khách, ngày cao điểm, menu, khu vực).
- Trả ngay trên web hay nhà hàng gửi link sau qua email / Zalo.
- Phí huỷ, chính sách hoàn cọc.
- Trang nhập thẻ, ví điện tử, chuyển khoản — không nhập thay khách, chuyển khách.
- Xác thực thanh toán OTP ngân hàng — chuyển khách.

## G. Gửi và xác nhận

- Trước khi gửi: agent gửi khách tóm tắt, chờ khách đồng ý (luôn có, mọi nhà hàng).
- Chữ trên nút gửi cuối cùng (nguyên văn) — gợi ý loại xác nhận ("Confirm", "Request", "Pay").
- Captcha khi gửi.
- Mã xác minh SMS / email / Zalo.
- Đặt được ngay (có mã) hay chỉ là yêu cầu chờ nhà hàng xác nhận; nhà hàng xác nhận qua kênh nào, bao lâu.
- Bàn vừa hết / hết thời gian giữ đúng lúc gửi.
- Trùng đặt bàn.
- Mất mạng / trang treo sau khi bấm gửi — không bấm lại, nhờ khách kiểm tra email hoặc gọi nhà hàng.
- Trang thành công hiển thị gì.
- Không nhận được email xác nhận — kiểm tra thư rác, gọi nhà hàng.

## S. Sau khi đặt (ghi nhận để agent trả lời khách, không phải làm)

- Cách sửa, cách huỷ, hạn huỷ miễn phí.
- Giữ bàn bao lâu nếu đến muộn.
- Quy định trang phục, trẻ em, đồ uống mang theo, phí phục vụ, phụ thu.
