# Hướng dẫn đặt bàn – Reflections Restaurant (TableCheck)

- **URL:** https://www.tablecheck.com/vi/reflections-restaurant/reserve/message
- **Quan sát:** Playwright + Chromium (headless), ngày 04/12/2026. Không gửi đặt chỗ thật.
- **Mục tiêu:** gửi yêu cầu đặt bàn thành công.
- **Quy ước:** `{tham_số}` là giá trị bạn tự chọn hoặc nhập.
- **Sơ đồ:** `tablecheck-reflections-restaurant-dat-ban_20261204-0455.puml` / `.png`

## A. Các bước

1. Mở URL. Trang hiện lời chào "Dear Value Guest…".
2. Bấm **Xác nhận và tiếp tục**. Hiện form tìm bàn.
3. Bấm ô **Khách**, chọn `{số_khách}` bằng nút +/−, bấm **Xác nhận**.
4. Bấm ô ngày, chọn `{ngày}` trong lịch.
5. Bấm **Chọn thời gian**, chọn `{giờ}` (mục Bữa trưa hoặc Bữa tối).
6. Bấm **Tìm bàn**.
   - Còn bàn: sang trang **Hoàn tất việc đặt chỗ**, kèm dòng "Chúng tôi sẽ giữ bảng này trong 04:59 phút".
   - Hết bàn: hiện "Không có sẵn cho thời gian bạn đã chọn…" (xem B).
7. Điền thông tin (hoặc dùng Facebook / Google, xem B):

| Ô | Bắt buộc | Ghi chú |
|---|---|---|
| Tên `{tên}` | Có | Trống: "Tên là bắt buộc" |
| Họ `{họ}` | Có | Trống: "Họ là bắt buộc" |
| Email `{email}` | Có | Trống: "Email thì cần thiết"; sai: "địa chỉ email không hợp lệ". Email xác nhận gửi về địa chỉ này |
| Số điện thoại `{sđt}` | Có | Chọn mã quốc gia (244 nước). Trống: "Số điện thoại là bắt buộc"; sai: "Số điện thoại không hợp lệ" |
| Mục đích của chuyến viếng thăm `{mục_đích}` | Không | 35 lựa chọn (Sinh nhật, Kinh doanh, Hẹn hò, Kỷ niệm ngày cưới, Khác…) |
| Yêu cầu `{yêu_cầu}` | Không | Ô văn bản tự do |
| Nhận mời chào ưu đãi | Không | Checkbox, mặc định bỏ chọn |

8. Bấm **Xác nhận đặt chỗ** trong vòng 5 phút giữ bàn.
9. Đặt chỗ được gửi. *(Màn hình xác nhận chưa kiểm chứng, xem D.)*

## B. Tham số và kết quả khác nhau

| Tham số / thao tác | Giá trị | Kết quả |
|---|---|---|
| `{số_khách}` | Người lớn 1–15; Người già (≥70), Trẻ em (7–12), Em bé (≤6) 0–13 | Tổng tối đa 15 (nút + bị khóa); người lớn tối thiểu 1 |
| `{số_khách}` | 2, 6, 8, 10 (19:00, 10/12) | Còn bàn, sang trang đặt chỗ |
| `{số_khách}` | 11, 12, 15 | "Không có sẵn…"; không có ngày khác từ 4/12 đến 29/12 |
| `{ngày}` | Trước hôm nay | Bị khóa trong lịch |
| `{ngày}` | Tới 01/2028 | Vẫn chọn được (không thấy giới hạn trên) |
| `{giờ}` | Bữa trưa 12:15–13:00; Bữa tối 17:30–21:00 (bước 15 phút) | Với 15 khách, danh sách trưa bắt đầu từ 11:00. Hôm nay: các giờ đã qua bị ẩn |
| `{giờ}` | Bỏ trống | Bấm Tìm bàn: ô giờ viền đỏ, không chuyển trang |
| Đổi nhà hàng (ô nhà hàng) | Nineteen Buffet Restaurant | Sang luồng của nhà hàng khác (ngoài phạm vi) |
| Trang "Không có sẵn": Các chi nhánh khác | Ô giờ "Đặt chỗ" | Sang trang thông báo của Nineteen Buffet |
| Trang "Không có sẵn": Hiển thị ngày sau | Bấm | Mở rộng khoảng tìm thêm khoảng 1 tháng |
| Quay lại (mũi tên trên cùng) | Ở form tìm bàn / không có sẵn / đặt chỗ | Về trang thông báo / form tìm bàn / form tìm bàn (giữ lựa chọn) |
| Chỉnh sửa (Chi tiết Đặt bàn) | Bấm | Panel "Chỉnh sửa Đặt chỗ" (khách, ngày, giờ, Tìm bàn) |
| Facebook / Google | Bấm | Chuyển sang trang đăng nhập facebook.com / accounts.google.com (dừng, không đăng nhập) |
| Tên | 300 ký tự, ký tự đặc biệt `<>@#$%` | Không báo lỗi phía trình duyệt |
| Hết 5 phút giữ bàn | Chờ hơn 5 phút | Hiện "Bạn có thể cố gắng hoàn tất đặt phòng của mình, nhưng nó có thể không còn nữa."; form vẫn dùng được |
| Tải lại trang | Ở trang đặt chỗ | Ở lại trang, đồng hồ giữ bàn chạy tiếp |
| Bấm đúp Xác nhận đặt chỗ | | Chỉ gửi 1 request |
| Lỗi mạng khi gửi | (giả lập) | Toast đỏ "status: unknown, url: /booking/cart/…, method: put"; ở lại form |
| Lỗi server khi gửi | 500 / 422 (giả lập) | Toast đỏ "status: 500 …" / "status: 422 …"; ở lại form |

## C. Sau khi hoàn thành

- Xác nhận đặt chỗ gửi về `{email}` (theo dòng "Vui lòng kiểm tra email của bạn").
- Liên hệ nhà hàng: (84) 28 3823 4999, culinary@caravellehotel.com.

## D. Chưa kiểm chứng

- Màn hình sau khi gửi đặt chỗ thành công (không gửi thật, đã chặn request `PUT /booking/cart/{id}`).
- Thông báo thật khi gửi sau khi hết giờ giữ bàn hoặc khi bàn đã bị người khác lấy.
- Lỗi 500 / 422 / mất mạng là giả lập bằng chặn request; nội dung lỗi từ server thật có thể khác.
- Ngưỡng 10 khách chỉ thử ở 19:00 ngày 10/12; giờ hoặc ngày khác có thể khác.
- Luồng sau khi đăng nhập Facebook / Google.
