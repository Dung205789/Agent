# Hướng dẫn đặt bàn – Reflections Restaurant (TableCheck)

- **URL:** https://www.tablecheck.com/vi/reflections-restaurant/reserve/message
- **Quan sát:** Playwright + Chromium (headless), ngày 04/12/2026. Không gửi đặt chỗ thật.
- **Mục tiêu:** gửi yêu cầu đặt bàn thành công.
- **Quy ước:** `{tham_số}` là giá trị bạn tự chọn hoặc nhập. `{số_khách} = {người_lớn} + {người_già} + {trẻ_em} + {em_bé}`.
- **Sơ đồ:** `tablecheck-reflections-restaurant-dat-ban_20261204-0459.mmd` / `.png`

## A. Các bước

1. Mở URL. Trang hiện lời chào "Dear Value Guest…".
2. Bấm **Xác nhận và tiếp tục**. Hiện form tìm bàn (Nhà hàng, Khách, Ngày, Giờ, Tìm bàn).
3. Bấm ô **Khách** (mặc định "2 Khách"). Chỉnh từng dòng bằng nút +/−, rồi bấm **Xác nhận**.

| Ô | Thuộc trường | Bắt buộc | Mặc định | Giới hạn / lựa chọn | Ghi chú |
|---|---|---|---|---|---|
| `{người_lớn}` | Khách | Có | 2 | 1–15 | Không giảm được dưới 1 |
| `{người_già}` | Khách | Không | 0 | 0–13 | Dòng "Người già – 70 trở lên" |
| `{trẻ_em}` | Khách | Không | 0 | 0–13 | Dòng "Trẻ em – Tuổi 7 - 12" |
| `{em_bé}` | Khách | Không | 0 | 0–13 | Dòng "Em bé – 6 xuống" |

   Tổng 4 ô tối đa 15 (em bé cũng tính). Đạt 15 thì mọi nút + bị khóa. Nút X đóng hộp nhưng vẫn giữ số đã đổi.

4. Bấm ô ngày (mặc định là hôm nay), chọn `{ngày}`. Lịch đóng lại sau khi chọn.
5. Bấm **Chọn thời gian**, chọn `{giờ}`. Danh sách đóng lại sau khi chọn.

| Ô | Thuộc trường | Bắt buộc | Mặc định | Giới hạn / lựa chọn | Ghi chú |
|---|---|---|---|---|---|
| `{ngày}` | Ngày | Có | Hôm nay | Từ hôm nay trở đi; ngày đã qua bị khóa; chọn được tới ít nhất 01/2028 | Chuyển tháng bằng nút mũi tên |
| `{giờ}` | Giờ | Có | Trống ("Chọn thời gian") | Bữa trưa 12:15–13:00, Bữa tối 17:30–21:00, cách 15 phút | Bỏ trống rồi bấm Tìm bàn: ô giờ viền đỏ |

6. Bấm **Tìm bàn**.
   - Còn bàn: sang trang **Hoàn tất việc đặt chỗ**, kèm dòng "Chúng tôi sẽ giữ bảng này trong 04:59 phút".
   - Hết bàn: hiện "Không có sẵn cho thời gian bạn đã chọn, xem các tùy chọn thay thế bên dưới." (xem B).
7. Điền mục "Hoặc nhập thông tin chi tiết của bạn theo cách thủ công":

| Ô | Thuộc trường | Bắt buộc | Mặc định | Giới hạn / lựa chọn | Ghi chú |
|---|---|---|---|---|---|
| `{tên}` | Thông tin khách | Có | Trống | Không giới hạn độ dài | Trống: "Tên là bắt buộc" |
| `{họ}` | Thông tin khách | Có | Trống | Không giới hạn độ dài | Trống: "Họ là bắt buộc" |
| `{email}` | Thông tin khách | Có | Trống | Định dạng email | Trống: "Email thì cần thiết"; sai: "địa chỉ email không hợp lệ" |
| `{mã_quốc_gia}` | Số điện thoại | Có | Việt Nam +84 | 244 nước, có ô tìm "Khám xét" | Bấm lá cờ cạnh ô số |
| `{sđt}` | Số điện thoại | Có | Trống (gợi ý "0912 345 678") | Theo mã quốc gia | Trống: "Số điện thoại là bắt buộc"; sai: "Số điện thoại không hợp lệ" |
| `{mục_đích}` | Chi tiết Đặt bàn | Không | "Vui lòng chọn" | 35 lựa chọn (xem B) | |
| `{yêu_cầu}` | Chi tiết Đặt bàn | Không | Trống | Văn bản tự do | |
| `{nhận_ưu_đãi}` | Cuối form | Không | Bỏ chọn | Có / không | "Nhận mời chào ưu đãi từ Reflections Restaurant và nhóm các nhà hàng" |

8. Bấm **Xác nhận đặt chỗ** trong vòng 5 phút giữ bàn.
9. Đặt chỗ được gửi. *(Màn hình xác nhận chưa kiểm chứng, xem D.)*

## B. Tham số và kết quả khác nhau

| Tham số | Giá trị | Kết quả |
|---|---|---|
| `{người_lớn}` | 1 | Nút − bị khóa (tối thiểu) |
| `{người_lớn}` | 15 | Mọi nút + bị khóa (tổng đạt 15) |
| `{người_già}` | Tối đa 13 | Còn bị giới hạn bởi tổng 15 |
| `{trẻ_em}` | Tối đa 13 | Còn bị giới hạn bởi tổng 15 |
| `{em_bé}` | 12 (với 3 người lớn) | Tổng "15 Khách"; em bé có tính vào tổng |
| Tổng `{số_khách}` | 2, 6, 8, 10 (19:00, 10/12) | Còn bàn, sang trang đặt chỗ |
| Tổng `{số_khách}` | 11, 12, 15 (19:00, 10/12) | "Không có sẵn…"; không có ngày khác từ 4/12 đến 29/12 |
| `{ngày}` | Trước hôm nay | Bị khóa trong lịch |
| `{ngày}` | Hôm nay | Các giờ đã qua bị ẩn |
| `{ngày}` | Tới 01/2028 | Vẫn chọn được |
| `{giờ}` | Bỏ trống | Bấm Tìm bàn: ô giờ viền đỏ, không chuyển trang |
| `{giờ}` | Khi chọn 15 khách | Bữa trưa hiện thêm giờ từ 11:00 |
| `{tên}` | 300 ký tự; `<>@#$%` | Không báo lỗi phía trình duyệt |
| `{email}` | `abc@` | "địa chỉ email không hợp lệ" |
| `{sđt}` | `12` | "Số điện thoại không hợp lệ" |
| `{mục_đích}` | Sinh nhật; Sinh nhật (Bản thân); Sinh nhật (Bạn bè); Sinh nhật (Cặp đôi); Sinh nhật (Vợ chồng); Sinh nhật (Gia đình); Bạn bè / Hội nhóm; Nhóm Phụ nữ; Chào đón / Chia tay (Bạn bè); Tiệc ngày lễ (Bạn bè); Đồng học / Gặp mặt; Tiếp tân Lễ cưới; Du lịch; Kinh doanh; Ăn uống trong Nhóm; Chào đón / Chia tay (Công việc); Tiệc ngày lễ (Công việc); Gia đình; Ăn mừng; Sự kiện cho Em bé; Sự kiện cho Trẻ em; Giới thiệu Gia đình; Lễ Đính hôn; Tưởng niệm; Hẹn hò; Hẹn hò theo Nhóm; Đính hôn; Kỷ niệm ngày cưới; Ăn mừng; Sự kiện; Họp chuyên đề / Gặp gỡ; Biểu diễn Âm nhạc; Triển lãm; Quay phim (TV/Phim); Khác | Không đổi luồng |
| Ô Nhà hàng | Nineteen Buffet Restaurant | Sang luồng nhà hàng khác (ra ngoài luồng) |
| Trang "Không có sẵn" | Bấm "Hiển thị ngày sau …" | Mở rộng khoảng tìm thêm khoảng 1 tháng |
| Trang "Không có sẵn" | Bấm giờ "Đặt chỗ" ở "Các chi nhánh khác còn bàn" | Sang trang thông báo của Nineteen Buffet (ra ngoài luồng) |
| Quay lại (mũi tên trên cùng) | Ở form tìm bàn / Không có sẵn / form đặt chỗ | Về trang thông báo / form tìm bàn / form tìm bàn (giữ lựa chọn) |
| Chỉnh sửa | Bấm | Panel "Chỉnh sửa Đặt chỗ": Khách, Ngày, Giờ, Tìm bàn |
| Facebook / Google | Bấm | Sang trang đăng nhập facebook.com / accounts.google.com (bị chặn, không đăng nhập) |
| Hết 5 phút giữ bàn | Chờ hơn 5 phút | "Bạn có thể cố gắng hoàn tất đặt phòng của mình, nhưng nó có thể không còn nữa."; form vẫn dùng được |
| Tải lại trang | Ở form đặt chỗ | Ở lại trang, đồng hồ giữ bàn chạy tiếp |
| Bấm đúp Xác nhận đặt chỗ | | Chỉ gửi 1 request |
| Lỗi mạng khi gửi (giả lập) | | Toast đỏ "status: unknown, url: /booking/cart/…, method: put"; ở lại form |
| Lỗi server khi gửi (giả lập) | 500 / 422 | Toast đỏ "status: 500 …" / "status: 422 …"; ở lại form |

## C. Sau khi hoàn thành

- Xác nhận đặt chỗ gửi về `{email}` (theo dòng "Vui lòng kiểm tra email của bạn. Xác nhận đặt chỗ sẽ được gửi đến địa chỉ này.").
- Liên hệ nhà hàng: (84) 28 3823 4999, culinary@caravellehotel.com.

## D. Chưa kiểm chứng

- Màn hình sau khi gửi đặt chỗ thành công (không gửi thật, đã chặn request `PUT /booking/cart/{id}`).
- Phản hồi thật khi gửi sau khi hết giờ giữ bàn, hoặc khi bàn đã bị người khác lấy.
- Lỗi 500 / 422 / mất mạng là giả lập; nội dung lỗi thật từ server có thể khác.
- Ngưỡng 10 khách chỉ thử ở 19:00 ngày 10/12.
- Luồng sau khi đăng nhập Facebook / Google.
- Nút "tháng trước" ở tháng hiện tại: không thao tác được trong lần thử (bấm bị timeout).
