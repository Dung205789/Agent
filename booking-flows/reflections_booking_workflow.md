# Workflow đặt bàn — Reflections Restaurant (Caravelle Saigon) trên TableCheck

> Tài liệu này là bản text đầy đủ của sơ đồ `reflections_activity_diagram.svg`, dùng làm đặc tả cho agent khác dựng workflow.
> Mọi bước, nút bấm, nhãn và thông báo lỗi đều đã được quan sát trực tiếp trên website ngày 03/12/2026, **trừ các nhánh sau khi bấm "Confirm booking"** (đánh dấu `(*) CHƯA KIỂM CHỨNG`).

---

## 1. Tổng quan

| Mục | Giá trị |
|---|---|
| Nhà hàng | Reflections Restaurant — khách sạn Caravelle Saigon |
| Địa chỉ | 19–23 Công trường Lam Sơn, Quận 1, TP.HCM |
| Liên hệ nhà hàng (dùng khi chuyển cho khách) | (028) 3823 4999 · culinary@caravellehotel.com |
| Hệ thống đặt bàn | TableCheck |
| URL bắt đầu | `https://www.tablecheck.com/en/reflections-restaurant/reserve/landing` (dùng bản tiếng Anh `/en/` để nhãn nút ổn định) |
| Trả trước / đặt cọc | Không có |
| Chọn menu | Không có |
| Câu hỏi bắt buộc của nhà hàng | Không có |
| Đăng nhập | Không bắt buộc (có nút Facebook/Google nhưng KHÔNG dùng) |
| Captcha | Không thấy trong lần dò. Nếu xuất hiện → chuyển cho khách |
| Thời gian giữ bàn | 5 phút kể từ khi vào trang điền thông tin |

### 3 tác nhân (swimlane)
- **KH** — Khách hàng (người dùng cuối).
- **AG** — AI Agent điều khiển trình duyệt (Browser Use).
- **WEB** — Website TableCheck và nhà hàng Reflections.

---

## 2. Dữ liệu đầu vào

| Trường | Bắt buộc | Kiểu | Ghi chú / ràng buộc |
|---|---|---|---|
| `date` | Có | ngày (YYYY-MM-DD) | Từ hôm nay đến +30 ngày |
| `time` | Có | giờ (HH:MM, 24h) | Trưa 11:00–13:00 hoặc tối 17:30–21:00, bước 15 phút |
| `adults` | Có | số nguyên | ≥ 1 |
| `seniors` | Không (mặc định 0) | số nguyên | Người từ 70 tuổi |
| `children` | Không (mặc định 0) | số nguyên | Trẻ 7–12 tuổi |
| `babies` | Không (mặc định 0) | số nguyên | Em bé từ 6 tuổi trở xuống |
| `first_name` | Có | chuỗi | Tên (có dấu được), vd. "An" |
| `last_name` | Có | chuỗi | Họ và tên đệm, vd. "Nguyễn Văn" |
| `email` | Có | chuỗi | Phải có tên miền đầy đủ |
| `phone` | Có | chuỗi | Số di động Việt Nam |
| `purpose` | Không | chuỗi | Mục đích bữa ăn (xem mục 6) |
| `special_request` | Không | chuỗi | Dị ứng, chỗ ngồi mong muốn… |

**Tổng khách** = `adults + seniors + children + babies`.

---

## 3. Quy tắc kiểm tra đầu vào (bước A1)

| # | Quy tắc | Ví dụ đúng | Ví dụ sai | Nếu sai |
|---|---|---|---|---|
| R1 | `adults ≥ 1` | 1 | 0 | Hỏi lại KH |
| R2 | Tổng khách ≤ 10 | 2, 8, 10 | 11, 12, 15 | Tổng 11–15: website cho chọn nhưng luôn báo hết chỗ → **chuyển KH liên hệ nhà hàng**. Trên 15: website không cho chọn → cũng chuyển KH liên hệ nhà hàng |
| R3 | Ngày từ hôm nay đến +30 ngày | ngày mai | hôm qua, +40 ngày | Hỏi lại KH |
| R4 | Giờ trong ca, bước 15 phút | 11:00, 12:45, 17:30, 19:00, 21:00 | 15:00, 22:00, 19:10 | Hỏi lại KH, **không tự làm tròn** |
| R5 | Email có tên miền đầy đủ | a@b.co, nguyen.van.a+1@gmail.com | test@gmail, a@b, abc@ | Hỏi lại KH |
| R6 | SĐT là số di động VN | 0912345678, 912345678, +84912345678 | 0283823499 (máy bàn), 091234567 (thiếu số), 09abc | Hỏi lại KH |
| R7 | Không có yêu cầu phòng riêng / sự kiện / chỗ ngồi bắt buộc cụ thể | — | "cần phòng riêng 10 người" | Chuyển KH liên hệ nhà hàng |

Chuẩn hoá SĐT trước khi điền: bỏ khoảng trắng, dấu chấm, gạch ngang. Ô SĐT trên web không chặn ký tự chữ và không giới hạn độ dài, nên agent phải tự kiểm tra.

---

## 4. Danh sách bước (node)

Ký hiệu loại: `START` bắt đầu · `ACT` hành động · `DEC` rẽ nhánh · `END` kết thúc.

| ID | Làn | Loại | Nội dung |
|---|---|---|---|
| S | KH | START | Bắt đầu |
| C1 | KH | ACT | Yêu cầu đặt bàn: ngày, giờ, số khách (người lớn, người cao tuổi từ 70, trẻ 7–12, em bé ≤ 6), họ, tên, email, số di động, mục đích và yêu cầu đặc biệt (nếu có) |
| A1 | AG | ACT | Kiểm tra thông tin và điều kiện đặt bàn theo quy tắc R1–R7 |
| D1 | AG | DEC | Thông tin đủ và hợp lệ? |
| C2 | KH | ACT | Bổ sung thông tin hoặc chọn lịch khác |
| D2 | AG | DEC | Cần liên hệ riêng (tổng > 10 khách, phòng riêng, sự kiện)? |
| C3 | KH | ACT | Liên hệ trực tiếp nhà hàng: (028) 3823 4999 hoặc culinary@caravellehotel.com |
| E1 | KH | END | Kết thúc (khách tự liên hệ) |
| A2 | AG | ACT | Mở trang đặt bàn Reflections trên TableCheck (bản tiếng Anh) |
| W1 | WEB | ACT | Website tải trang và hiển thị lời chào của nhà hàng |
| DW1 | WEB | DEC | Trang tải được bình thường? |
| A3 | AG | ACT | Thử lại tối đa 3 lần (giãn cách tăng dần); nếu vẫn lỗi thì gửi đường link và ảnh chụp màn hình cho khách |
| C4 | KH | ACT | Tự đặt trên website hoặc gọi nhà hàng |
| E2 | KH | END | Kết thúc (chuyển cho khách) |
| A4 | AG | ACT | Đọc lời chào, bấm "Confirm and continue" để sang trang chọn lịch |
| DW2 | WEB | DEC | Đang có lượt đặt dở trong phiên? |
| W2 | WEB | ACT | Tự mở lại trang điền thông tin của lượt đặt trước |
| A5 | AG | ACT | Đối chiếu ngày, giờ, số khách; nếu khác yêu cầu thì bấm nút quay lại (lịch đã chọn được giữ nguyên) |
| A6 | AG | ACT | Chọn số khách (chi tiết mục 5.1) |
| A7 | AG | ACT | Chọn ngày (chi tiết mục 5.2) |
| D3 | AG | DEC | Ngày khách muốn còn mở? |
| C5 | KH | ACT | Chọn ngày khác hoặc dừng |
| A8 | AG | ACT | Chọn giờ (chi tiết mục 5.3) |
| D4 | AG | DEC | Có đúng giờ khách muốn trong danh sách? |
| C6 | KH | ACT | Chọn giờ gần nhất được đề xuất hoặc dừng |
| A9 | AG | ACT | Kiểm tra ô giờ đã có giá trị rồi bấm "Find availability" |
| W3 | WEB | ACT | Website kiểm tra tình trạng bàn |
| DW3 | WEB | DEC | Còn bàn đúng ngày giờ đã chọn? |
| A10 | AG | ACT | Báo hết bàn và liệt kê lịch thay thế: ngày giờ khác còn chỗ, hoặc nhà hàng Nineteen Buffet (ghi rõ là nhà hàng khác) |
| C7 | KH | ACT | Quyết định đổi lịch hoặc dừng |
| DC1 | KH | DEC | Khách chọn đổi lịch hay dừng? |
| E3 | KH | END | Kết thúc (khách dừng) |
| A11 | AG | ACT | Bấm vào ô ngày giờ khách đã chọn |
| W4 | WEB | ACT | Giữ bàn 5 phút và mở trang điền thông tin |
| A12 | AG | ACT | Điền form thủ công (chi tiết mục 5.4) |
| A13 | AG | ACT | Gửi khách bản tóm tắt (mẫu ở mục 7.1) |
| C8 | KH | ACT | Kiểm tra bản tóm tắt |
| DC2 | KH | DEC | Khách đồng ý, cần sửa hay huỷ? |
| E4 | KH | END | Kết thúc (khách huỷ) |
| D5 | AG | DEC | Đã giữ bàn quá 4 phút chưa? |
| A14 | AG | ACT | Bấm "Confirm booking" đúng một lần |
| W5 | WEB | ACT | Website tiếp nhận yêu cầu (*) |
| DW4 | WEB | DEC | Form hợp lệ? |
| A15 | AG | ACT | Đọc lỗi màu đỏ dưới ô (danh sách lỗi mục 5.5) |
| C9 | KH | ACT | Cung cấp lại thông tin đúng |
| DW5 | WEB | DEC | Bàn còn giữ được? (*) CHƯA KIỂM CHỨNG |
| A16 | AG | ACT | Báo bàn vừa hết hoặc hết thời gian giữ, tìm lại lịch |
| DW6 | WEB | DEC | Có captcha, mã xác minh hoặc mất mạng? (*) CHƯA KIỂM CHỨNG |
| A17 | AG | ACT | Không bấm lại; gửi khách đường link, ảnh chụp màn hình và thông tin đã nhập |
| C10 | KH | ACT | Tự hoàn tất trên website, kiểm tra email hoặc gọi nhà hàng |
| E5 | KH | END | Kết thúc (chuyển cho khách) |
| W6 | WEB | ACT | Hiển thị trang xác nhận và gửi email xác nhận đặt bàn (*) |
| A18 | AG | ACT | Ghi lại mã đặt chỗ, báo kết quả cho khách kèm địa chỉ |
| C11 | KH | ACT | Nhận xác nhận, đối chiếu ngày, giờ và số khách |
| E6 | KH | END | Kết thúc (thành công) |

---

## 5. Chi tiết thao tác trên website

Nhãn nút ghi theo đúng chữ trên giao diện tiếng Anh. Cột "Gợi ý định vị" là thuộc tính `data-testid` quan sát được, giúp agent bấm chính xác. Không phải API.

### 5.0 Mở trang (A2, A4)
1. Mở URL bắt đầu. Website tự chuyển sang trang lời chào (đường dẫn kết thúc bằng `/reserve/message`).
2. Trang có đoạn chào "Dear Value Guest, Thank you for choosing our brand…" và một nút **"Confirm and continue"** (`Footer Button`) → bấm.
3. Sang trang chọn lịch (đường dẫn kết thúc bằng `/reserve/landing`). Trang có các ô: tên nhà hàng, "2 Guests", ngày hôm nay (vd. "Thu Dec 3"), "Select a time", nút "Find availability".
4. **Nếu thay vào đó trang tự mở thẳng trang điền thông tin** (`/reserve/review`, có dòng "We're holding this table for …") → đó là lượt đặt dở (DW2 → W2 → A5).

### 5.1 Chọn số khách (A6)
| Bước | Thao tác | Gợi ý định vị |
|---|---|---|
| 1 | Bấm ô số khách (mặc định hiển thị "2 Guests") | `Landing Pax Panel Opener Button` |
| 2 | Bảng "Guests" mở ra với 4 ô chọn theo thứ tự: Adults, Seniors (70 and above), Children (Age 7-12), Babies (6 and under) | `Party Panel` → 4 × `Counter Select` |
| 3 | Đặt Seniors, Children, Babies về 0 trước | ô 2, 3, 4 |
| 4 | Chọn số Adults | ô 1 |
| 5 | Chọn lại Seniors, Children, Babies theo yêu cầu | ô 2, 3, 4 |
| 6 | Bấm "Confirm" | nút "Confirm" trong `Party Panel` |
| 7 | Kiểm tra ô số khách hiển thị đúng tổng (vd. "4 Guests") | |

Lưu ý: số lớn nhất của mỗi ô = 15 − tổng các ô còn lại. Khi tổng đạt 15, các ô khác bị khoá (disabled). Ô Adults không có lựa chọn 0. Đó là lý do phải hạ các ô phụ về 0 trước.

### 5.2 Chọn ngày (A7)
| Bước | Thao tác | Gợi ý định vị |
|---|---|---|
| 1 | Bấm ô ngày | `Landing Date Panel Opener Button` |
| 2 | Lịch tháng hiện ra ("Select a date", vd. "Dec 2026"). Dùng nút tháng sau nếu cần | `Calendar Next Month Button` |
| 3 | Bấm đúng số ngày | `day` |
| 4 | Kiểm tra ô ngày hiển thị đúng (vd. "Thu Dec 10") | |

Ngày không chọn được (D3 → "Ngày đóng"): ngày đã qua (bị mờ, không bấm được), ngày ngoài khoảng ~30 ngày, ngày nhà hàng đóng cửa.

### 5.3 Chọn giờ (A8)
| Bước | Thao tác | Gợi ý định vị |
|---|---|---|
| 1 | Bấm "Select a time" | `Landing Time Panel Opener Button` |
| 2 | Danh sách giờ hiện ra, chia nhóm "Lunch" (11:00 AM … 1:00 PM) và "Dinner" (5:30 PM … 9:00 PM), cách nhau 15 phút | `Landing Time Button` |
| 3 | Bấm đúng giờ, định dạng 12 giờ (vd. 19:00 → "7:00 PM") | |
| 4 | Kiểm tra ô giờ không còn chữ "Select a time" mà hiển thị giờ đã chọn | |

Nếu chọn **ngày hôm nay**: chỉ còn các giờ cách hiện tại khoảng 2,5 tiếng (vd. lúc 17:30 chỉ còn 8:00 PM – 9:00 PM).

### 5.3b Tìm bàn (A9)
- Bấm **"Find availability"** (`Landing Find A Table Button`).
- **Bắt buộc kiểm tra ô giờ đã có giá trị trước khi bấm.** Nếu chưa chọn giờ, nút này không làm gì cả, không báo lỗi.
- Kết quả:
  - **Còn bàn** → trang điền thông tin (`/reserve/review`), có dòng "We're holding this table for 05:00 minutes" → W4.
  - **Hết bàn** → trang `/reserve/availability`, có dòng "There is no availability for your chosen time, view alternative options below." → A10.

### 5.3c Trang hết bàn (A10, A11)
Các khối có thể xuất hiện:
- **"Other dates with availability"**: mỗi hàng là một ngày, kèm các ô giờ còn chỗ (`Available Time Slot Row` → `Time Grid Cell`).
- **"Other venues with availability"**: vd. "Nineteen Buffet Restaurant 5:30 PM Seat reservation". **Đây là NHÀ HÀNG KHÁC**: bấm vào sẽ sang trang của Nineteen Buffet, có lời chào và chính sách giá riêng. Phải báo rõ cho khách.
- **"Show dates after …"** (`Availability Show Dates After`): xem thêm khoảng một tháng nữa.
- **"No other availability found between … to …"**: không có lựa chọn thay thế.

A10 gửi khách danh sách lựa chọn. Khách chọn (DC1 → "Đổi lịch") → A11 bấm đúng ô giờ của ngày đó → W4.
Nếu không có lựa chọn nào, hoặc khách dừng → E3 (gợi ý gọi nhà hàng).

Lưu ý: giờ hiện ở bước chọn giờ không bảo đảm còn bàn. Kết quả ở bước Find availability mới là quyết định.

### 5.4 Điền form (A12)
Trang "Complete Your Booking". **Không bấm "Facebook" hoặc "Google"**: bấm Google sẽ chuyển cả trang sang trang đăng nhập Google, cần mật khẩu của khách. Nếu lỡ bấm thì quay lại trang trước.

| Nhãn trên web | Bắt buộc | Điền gì | Ví dụ | Gợi ý định vị |
|---|---|---|---|---|
| First name | REQ | `first_name` (tên) | An | `Guest Form First Name Input` (name=firstName) |
| Last name | REQ | `last_name` (họ + tên đệm) | Nguyễn Văn | `Guest Form Last Name Input` (name=lastName) |
| Email | REQ | `email` | an.nguyen@gmail.com | `Guest Form Email Input` (name=email) |
| Phone number – quốc gia | REQ | Giữ mặc định "Vietnam (+84)" | Vietnam (+84) | nút "Change country" |
| Phone number – số | REQ | `phone` đã chuẩn hoá, số di động | 0912345678 | `Guest Form Confirm Phone Input` (name=phone) |
| Purpose of visit | Không | Chỉ chọn nếu khách có nói; mặc định "Please select" | Birthday | `Purpose` (ô chọn có tìm kiếm) |
| Special Requests | Không | `special_request` nếu có | Dị ứng hải sản, xin bàn gần cửa sổ | `Customer Request` (name=customerRequest) |
| Receive offers from Reflections Restaurant and group venues | Không | **Để trống** (không tick) | — | `Guest Form Opt-in marketing Input` |

Phần "Reservation Details" trên trang tự hiển thị: tên nhà hàng, số khách, ngày, giờ (vd. "Reflections Restaurant · 2 Guests · Dec 10, 2026 · 7:00 PM"). Agent đối chiếu lại với yêu cầu.

Muốn đổi ngày/giờ/số khách từ trang này: bấm **"Edit"** ở Reservation Details, hoặc nút quay lại ở góc trên. Trang chọn lịch giữ nguyên lựa chọn cũ, các ô đã điền trong form cũng được giữ.

### 5.5 Lỗi trên form (DW4 → A15)
Lỗi do chính trình duyệt kiểm tra ngay khi bấm "Confirm booking", trang không chuyển đi. Chữ đỏ hiện dưới ô:

| Thông báo | Ý nghĩa | Hỏi khách |
|---|---|---|
| First name is required | Thiếu tên | Tên của anh/chị là gì? |
| Last name is required | Thiếu họ | Họ và tên đệm? |
| Email is required | Thiếu email | Email nhận xác nhận? |
| Email address is invalid | Email sai định dạng | Email đầy đủ (vd. …@gmail.com)? |
| Phone number is required | Thiếu SĐT | Số di động? |
| Phone number is invalid | SĐT sai / là số máy bàn | Số di động 10 số? |

Sau khi khách trả lời (C9) → điền lại (A12). Lưu ý đồng hồ giữ bàn vẫn tiếp tục chạy.

### 5.6 Hết thời gian giữ bàn (D5)
- Đồng hồ "We're holding this table for MM:SS minutes" đếm ngược từ 05:00.
- Khi về 0, trang **không** tự đá ra ngoài. Dòng chữ đổi thành: *"You can try to complete your booking, but it may no longer be available."* Nút "Confirm booking" vẫn bấm được.
- Quy tắc agent: nếu từ lúc vào trang điền thông tin đến lúc khách đồng ý **đã quá 4 phút** → quay lại trang chọn lịch (lịch được giữ nguyên) → bấm "Find availability" lại (A9) để giữ bàn mới → kiểm tra form vẫn còn dữ liệu → mới bấm "Confirm booking".

### 5.7 Gửi đặt bàn (A14) và kết quả (*) CHƯA KIỂM CHỨNG
- Bấm **"Confirm booking"** (`Footer Button`) **đúng một lần**, sau đó chờ trang chuyển.
- Kết quả dự kiến (chưa quan sát vì chưa đặt thật):
  - **Thành công (W6)**: trang xác nhận có mã đặt chỗ, kèm email xác nhận gửi tới khách → A18.
  - **Bàn vừa bị người khác lấy / giỏ hết hạn (DW5)** → A16 → quay lại A9.
  - **Captcha, mã xác minh SMS/email, lỗi lạ, mất mạng giữa chừng (DW6)** → A17: **không bấm lại** (có thể bị đặt 2 lần), gửi khách link + ảnh màn hình + thông tin đã nhập, nhờ khách kiểm tra email xác nhận.

---

## 6. Danh sách "Purpose of visit"
Ô chọn có 35 lựa chọn. Những lựa chọn đã thấy: Birthday, Birthday (self), Birthday (friend), Birthday (couple), Birthday (spouse), Birthday (family), Friends / Group, Women's Group, Welcome / Farewell (friends), Holiday party (friends), Alumni / Reunion, Wedding Reception, Travel / Tourism, Business, Team drinks / Meal, Welcome / Farewell (business), Holiday party (business)… Agent gõ vào ô để tìm rồi chọn. Không khớp lựa chọn nào thì bỏ trống và ghi mục đích vào Special Requests.

---

## 7. Mẫu tin nhắn agent gửi khách

### 7.1 Tóm tắt trước khi gửi (A13)
```
Mình chuẩn bị đặt bàn như sau, anh/chị kiểm tra giúp:
- Nhà hàng: Reflections Restaurant – Caravelle Saigon (19–23 Công trường Lam Sơn, Q.1)
- Ngày giờ: {Thứ}, {dd/mm/yyyy} lúc {HH:MM}
- Số khách: {adults} người lớn, {seniors} người cao tuổi, {children} trẻ em, {babies} em bé (tổng {total})
- Họ tên: {last_name} {first_name}
- Email: {email}
- Điện thoại: {phone}
- Mục đích: {purpose hoặc "không"}
- Yêu cầu đặc biệt: {special_request hoặc "không"}
Không cần đặt cọc. Trả lời "Đồng ý" để mình gửi, hoặc cho mình biết cần sửa gì.
(Bàn đang được giữ khoảng {mm:ss} nữa.)
```

### 7.2 Hết bàn (A10)
```
Lúc {HH:MM} ngày {dd/mm} đã hết bàn cho {total} khách. Các lựa chọn còn trống:
1. {ngày} – {giờ 1}, {giờ 2}, …
2. …
(Nếu có) Nhà hàng KHÁC cùng khách sạn: Nineteen Buffet – {giờ}.
Anh/chị muốn chọn lịch nào, hay dừng lại?
```

### 7.3 Chuyển cho khách (A3, A17, C3)
```
Mình không thể hoàn tất đặt bàn tự động vì: {lý do}.
- Trang đang mở: {link}
- Ảnh chụp màn hình: {ảnh}
- Thông tin đã nhập: {tóm tắt}
Anh/chị có thể tự hoàn tất trên trang này hoặc gọi nhà hàng: (028) 3823 4999 / culinary@caravellehotel.com.
```

### 7.4 Thành công (A18)
```
Đặt bàn thành công!
- Mã đặt chỗ: {code}
- Reflections Restaurant – Caravelle Saigon, 19–23 Công trường Lam Sơn, Q.1
- {Thứ}, {dd/mm/yyyy} lúc {HH:MM}, {total} khách
Email xác nhận đã gửi tới {email}. Muốn đổi/huỷ, dùng đường link trong email đó.
```

---

## 8. Bảng chuyển trạng thái (đầy đủ mọi mũi tên)

| Từ | Điều kiện (nhãn) | Đến |
|---|---|---|
| S | — | C1 |
| C1 | — | A1 |
| A1 | — | D1 |
| D1 | Thiếu hoặc sai | C2 |
| C2 | Gửi lại thông tin | A1 |
| D1 | Hợp lệ | D2 |
| D2 | Trên 10 khách, cần phòng riêng | C3 |
| C3 | — | E1 |
| D2 | Đặt qua website | A2 |
| A2 | — | W1 |
| W1 | — | DW1 |
| DW1 | Lỗi tải, captcha, hàng đợi | A3 |
| A3 | Thử lại thành công | A4 *(tiếp tục bình thường)* |
| A3 | Hết 3 lần vẫn lỗi | C4 |
| C4 | — | E2 |
| DW1 | Tải được | A4 |
| A4 | — | DW2 |
| DW2 | Có lượt đặt dở | W2 |
| W2 | — | A5 |
| A5 | Khớp yêu cầu | A12 *(điền form luôn)*; khác yêu cầu → bấm quay lại → A6 |
| DW2 | Không | A6 |
| A6 | — | A7 |
| A7 | — | D3 |
| D3 | Ngày đóng hoặc ngoài 30 ngày | C5 |
| C5 | Chọn ngày khác | A7 |
| C5 | Dừng | E3 |
| D3 | Ngày còn mở | A8 |
| A8 | — | D4 |
| D4 | Không có giờ khách muốn | C6 |
| C6 | Chọn giờ khác | A8 |
| C6 | Dừng | E3 |
| D4 | Có giờ phù hợp | A9 |
| A9 | — | W3 |
| W3 | — | DW3 |
| DW3 | Hết bàn | A10 |
| A10 | — | C7 |
| C7 | — | DC1 |
| DC1 | Dừng | E3 |
| DC1 | Đổi lịch | A11 |
| A11 | — | W4 |
| DW3 | Còn bàn | W4 |
| W4 | — | A12 |
| A12 | — | A13 |
| A13 | — | C8 |
| C8 | — | DC2 |
| DC2 | Huỷ | E4 *(agent bấm quay lại, không gửi)* |
| DC2 | Cần sửa (đổi ngày/giờ/số khách) | A6 |
| DC2 | Cần sửa (chỉ thông tin liên hệ) | A12 |
| DC2 | Đồng ý | D5 |
| D5 | Quá 4 phút: tìm lại | A9 |
| D5 | Còn trong thời gian giữ | A14 |
| A14 | — | W5 |
| W5 | — | DW4 |
| DW4 | Thông tin sai | A15 |
| A15 | — | C9 |
| C9 | Điền lại | A12 |
| DW4 | Hợp lệ | DW5 |
| DW5 | Bàn vừa hết (*) | A16 |
| A16 | — | A9 |
| DW5 | Đặt được | DW6 |
| DW6 | Captcha, mã xác minh, mất mạng (*) | A17 |
| A17 | — | C10 |
| C10 | — | E5 |
| DW6 | Thành công (*) | W6 |
| W6 | — | A18 |
| A18 | — | C11 |
| C11 | — | E6 |

---

## 9. Quy tắc an toàn cho agent
1. **Không bao giờ bấm "Confirm booking" khi khách chưa trả lời "Đồng ý"** ở bước DC2. Mỗi lần bấm là tạo một đặt bàn thật.
2. **Chỉ bấm "Confirm booking" một lần.** Lỗi mạng hoặc trang treo thì không bấm lại, chuyển sang A17.
3. **Không đăng nhập** Facebook/Google, không tạo tài khoản TableCheck.
4. **Không tự giải captcha**, không nhập mã xác minh thay khách.
5. **Không tự chọn lịch thay thế, không tự làm tròn giờ.** Mọi thay đổi lịch phải để khách quyết định.
6. **Không chọn nhà hàng khác** (Nineteen Buffet) trừ khi khách đồng ý rõ ràng sau khi được báo đó là nhà hàng khác.
7. **Không tick ô nhận ưu đãi** nếu khách không yêu cầu.
8. Giới hạn thử lại khi tải trang: 3 lần, giãn cách tăng dần (vd. 2 s, 5 s, 10 s).
9. Mỗi lần chuyển cho khách đều kèm: lý do, link trang hiện tại, ảnh chụp màn hình, thông tin đã nhập, số điện thoại nhà hàng.

---

## 10. Dạng máy đọc (YAML)

```yaml
workflow: reflections_booking
start_url: https://www.tablecheck.com/en/reflections-restaurant/reserve/landing
restaurant_contact: {phone: "(028) 3823 4999", email: "culinary@caravellehotel.com"}
hold_seconds: 300
refresh_hold_after_seconds: 240
max_page_retries: 3
limits: {min_adults: 1, max_total_online: 10, max_total_ui: 15, booking_window_days: 30}
service_hours:
  lunch: {from: "11:00", to: "13:00", step_min: 15}
  dinner: {from: "17:30", to: "21:00", step_min: 15}
same_day_lead_time_hours: 2.5   # quan sát, gần đúng
lanes: {KH: Khách hàng, AG: AI Agent, WEB: Website và nhà hàng}
nodes:
  S:   {lane: KH, type: start}
  C1:  {lane: KH, type: action, text: "Yêu cầu đặt bàn"}
  A1:  {lane: AG, type: action, text: "Kiểm tra thông tin theo R1–R7"}
  D1:  {lane: AG, type: decision}
  C2:  {lane: KH, type: action, text: "Bổ sung thông tin hoặc chọn lịch khác"}
  D2:  {lane: AG, type: decision}
  C3:  {lane: KH, type: action, text: "Liên hệ trực tiếp nhà hàng"}
  E1:  {lane: KH, type: end}
  A2:  {lane: AG, type: action, text: "Mở trang đặt bàn"}
  W1:  {lane: WEB, type: action, text: "Hiển thị lời chào"}
  DW1: {lane: WEB, type: decision}
  A3:  {lane: AG, type: action, text: "Thử lại tối đa 3 lần, rồi chuyển cho khách"}
  C4:  {lane: KH, type: action, text: "Tự đặt hoặc gọi nhà hàng"}
  E2:  {lane: KH, type: end}
  A4:  {lane: AG, type: action, ui: {click: "Confirm and continue"}}
  DW2: {lane: WEB, type: decision}
  W2:  {lane: WEB, type: action, text: "Mở lại form lượt đặt trước"}
  A5:  {lane: AG, type: action, text: "Đối chiếu; khác thì quay lại"}
  A6:  {lane: AG, type: action, ui: {open: "Landing Pax Panel Opener Button", selects: [Adults, Seniors, Children, Babies], confirm: "Confirm"}}
  A7:  {lane: AG, type: action, ui: {open: "Landing Date Panel Opener Button", pick: day}}
  D3:  {lane: AG, type: decision}
  C5:  {lane: KH, type: action, text: "Chọn ngày khác hoặc dừng"}
  A8:  {lane: AG, type: action, ui: {open: "Landing Time Panel Opener Button", pick: "Landing Time Button", format: "h:mm AM/PM"}}
  D4:  {lane: AG, type: decision}
  C6:  {lane: KH, type: action, text: "Chọn giờ khác hoặc dừng"}
  A9:  {lane: AG, type: action, precondition: "ô giờ đã có giá trị", ui: {click: "Find availability"}}
  W3:  {lane: WEB, type: action, text: "Kiểm tra tình trạng bàn"}
  DW3: {lane: WEB, type: decision}
  A10: {lane: AG, type: action, text: "Báo hết bàn + lịch thay thế (đánh dấu nhà hàng khác)"}
  C7:  {lane: KH, type: action, text: "Quyết định đổi lịch hoặc dừng"}
  DC1: {lane: KH, type: decision}
  E3:  {lane: KH, type: end}
  A11: {lane: AG, type: action, ui: {click: "Time Grid Cell đã chọn"}}
  W4:  {lane: WEB, type: action, text: "Giữ bàn 5 phút, mở form"}
  A12: {lane: AG, type: action, fields: {firstName: first_name, lastName: last_name, email: email, phone_country: "Vietnam (+84)", phone: phone, purpose: "optional", customerRequest: "optional", allowMarketing: false}, forbid: [Facebook, Google]}
  A13: {lane: AG, type: action, text: "Gửi tóm tắt cho khách"}
  C8:  {lane: KH, type: action, text: "Kiểm tra tóm tắt"}
  DC2: {lane: KH, type: decision}
  E4:  {lane: KH, type: end}
  D5:  {lane: AG, type: decision, rule: "elapsed_since_hold > 240s"}
  A14: {lane: AG, type: action, ui: {click: "Confirm booking"}, once: true}
  W5:  {lane: WEB, type: action, unverified: true}
  DW4: {lane: WEB, type: decision}
  A15: {lane: AG, type: action, text: "Đọc lỗi đỏ dưới ô"}
  C9:  {lane: KH, type: action, text: "Cung cấp lại thông tin"}
  DW5: {lane: WEB, type: decision, unverified: true}
  A16: {lane: AG, type: action, text: "Báo bàn vừa hết, tìm lại"}
  DW6: {lane: WEB, type: decision, unverified: true}
  A17: {lane: AG, type: action, text: "Không bấm lại; chuyển cho khách"}
  C10: {lane: KH, type: action, text: "Tự hoàn tất hoặc gọi nhà hàng"}
  E5:  {lane: KH, type: end}
  W6:  {lane: WEB, type: action, unverified: true, text: "Trang xác nhận + email"}
  A18: {lane: AG, type: action, text: "Ghi mã đặt chỗ, báo khách"}
  C11: {lane: KH, type: action, text: "Nhận xác nhận, đối chiếu"}
  E6:  {lane: KH, type: end}
edges:
  - [S, C1]
  - [C1, A1]
  - [A1, D1]
  - [D1, C2, "Thiếu hoặc sai"]
  - [C2, A1]
  - [D1, D2, "Hợp lệ"]
  - [D2, C3, "Trên 10 khách, cần phòng riêng"]
  - [C3, E1]
  - [D2, A2, "Đặt qua website"]
  - [A2, W1]
  - [W1, DW1]
  - [DW1, A3, "Lỗi tải, captcha, hàng đợi"]
  - [A3, A4, "Thử lại thành công"]
  - [A3, C4, "Hết lượt thử"]
  - [C4, E2]
  - [DW1, A4, "Tải được"]
  - [A4, DW2]
  - [DW2, W2, "Có lượt đặt dở"]
  - [W2, A5]
  - [A5, A12, "Khớp yêu cầu"]
  - [A5, A6, "Khác yêu cầu (đã bấm quay lại)"]
  - [DW2, A6, "Không"]
  - [A6, A7]
  - [A7, D3]
  - [D3, C5, "Ngày đóng hoặc ngoài 30 ngày"]
  - [C5, A7, "Chọn ngày khác"]
  - [C5, E3, "Dừng"]
  - [D3, A8, "Ngày còn mở"]
  - [A8, D4]
  - [D4, C6, "Không có giờ khách muốn"]
  - [C6, A8, "Chọn giờ khác"]
  - [C6, E3, "Dừng"]
  - [D4, A9, "Có giờ phù hợp"]
  - [A9, W3]
  - [W3, DW3]
  - [DW3, A10, "Hết bàn"]
  - [A10, C7]
  - [C7, DC1]
  - [DC1, E3, "Dừng"]
  - [DC1, A11, "Đổi lịch"]
  - [A11, W4]
  - [DW3, W4, "Còn bàn"]
  - [W4, A12]
  - [A12, A13]
  - [A13, C8]
  - [C8, DC2]
  - [DC2, E4, "Huỷ"]
  - [DC2, A6, "Cần sửa lịch / số khách"]
  - [DC2, A12, "Cần sửa thông tin liên hệ"]
  - [DC2, D5, "Đồng ý"]
  - [D5, A9, "Quá 4 phút: tìm lại"]
  - [D5, A14, "Còn trong thời gian giữ"]
  - [A14, W5]
  - [W5, DW4]
  - [DW4, A15, "Thông tin sai"]
  - [A15, C9]
  - [C9, A12, "Điền lại"]
  - [DW4, DW5, "Hợp lệ"]
  - [DW5, A16, "Bàn vừa hết"]
  - [A16, A9]
  - [DW5, DW6, "Đặt được"]
  - [DW6, A17, "Captcha, mã xác minh, mất mạng"]
  - [A17, C10]
  - [C10, E5]
  - [DW6, W6, "Thành công"]
  - [W6, A18]
  - [A18, C11]
  - [C11, E6]
```
