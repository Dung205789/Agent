# Chuẩn bị cho copilot dựng workflow

## Mục lục
1. Copilot làm việc thế nào (mẫu CoT thật)
2. Các loại block và khi nào dùng
3. Ánh xạ nhánh trong đặc tả sang block
4. Khung workflow mẫu
5. Workflow Settings nên đặt
6. Đối chiếu workflow copilot đã dựng

## 1. Copilot làm việc thế nào

Mẫu chuỗi suy nghĩ (CoT) copilot in ra khi nhận một bản đặc tả đặt bàn:

```
1. Inspect TableCheck Reflections Restaurant landing page to understand page structure and selectors
2. Define workflow parameters
3. Build and test workflow blocks
4. Verify workflow step execution and reply to user
```

Và kết quả nó dựng (rút gọn):

```
Tham số: booking_date (mặc định "Fri Dec 10"), booking_time (mặc định "7:00 PM"), adults (2), seniors (0),
  children (0), babies (0), first_name ("An"), last_name ("Nguyen Van"), email ("an.nguyen@example.com"),
  phone_number ("0912345678"), purpose_of_visit, special_requests
Block:
  1. goto_landing_page (Go to URL)
  2. confirm_welcome_message (Browser Task): bấm "Confirm and continue"
  3. select_guests_date_time (Browser Task): chọn khách, ngày, giờ, bấm "Find availability"
  4. fill_guest_details (Browser Task): điền form
  5. confirm_and_complete_booking (Browser Task): rà soát và bấm "Confirm booking"
  6. extract_booking_result (Extraction)
```

Nhận xét, rút ra cách copilot "nghĩ":

| Điều copilot làm | Hậu quả | Cách đặc tả chặn trước |
|---|---|---|
| Chỉ inspect trang đầu rồi dựng | không biết các trạng thái sâu (hết bàn, hết giờ giữ, lượt đặt dở) | mô tả từng màn hình và dấu hiệu nhận biết trong PHẦN 4 |
| Biến đặc tả thành một đường thẳng 6 bước | mất toàn bộ nhánh rẽ, vòng lặp, điểm chuyển khách | PHẦN 5 danh sách chuyển bước + yêu cầu mỗi điểm rẽ là một Conditional |
| Đặt giá trị mặc định cho tên, email, điện thoại | chạy thiếu thông tin vẫn đặt bằng dữ liệu giả | ghi rõ "không có mặc định, thiếu thì hỏi khách" |
| Mặc định ngày dạng "Fri Dec 10" | sai thứ, hết hạn khi chạy ngày khác | ngày nhận dạng YYYY-MM-DD, agent tự quy ra cách hiển thị |
| Gộp "rà soát và bấm gửi" vào một block | gửi thật khi khách chưa duyệt | tách: Extraction tóm tắt -> Human Interaction duyệt -> Browser Action gửi |
| Không có Terminate theo từng trạng thái | không biết vì sao dừng, không trả lời khách đúng | liệt kê trạng thái kết thúc, mỗi cái một Terminate |
| Không nói tiêu chí hoàn thành cho mỗi block | Browser Task chạy lan man, tự bấm tiếp | mỗi bước ghi "Xong khi thấy ...", "Dừng và báo khi thấy ..." |
| Bước 4 "Verify ... reply to user" chỉ chạy happy path | nhánh lỗi chưa từng được thử | PHẦN 8 bảng kịch bản, yêu cầu copilot thử ít nhất các kịch bản không cần gửi thật |

Kết luận: copilot **làm đúng những gì được viết rõ và cắt bớt mọi thứ mơ hồ**. Đặc tả phải nói thẳng cấu trúc
nhánh, block nào cho bước nào, và tiêu chí xong / dừng của từng block.

## 2. Các loại block

| Block | Làm gì | Dùng trong luồng đặt bàn |
|---|---|---|
| Go to URL | mở một địa chỉ | mở link đặt bàn (bản ngôn ngữ cố định) |
| Browser Task | agent tự thao tác nhiều bước theo mô tả, có mục tiêu | qua trang lời chào / popup, chọn số khách + ngày + giờ, điền form, chọn menu, trả lời câu hỏi bắt buộc |
| Browser Action | một thao tác đơn, rõ ràng | bấm nút gửi cuối cùng **đúng một lần**, bấm "Find", bấm quay lại |
| Extraction | đọc màn hình ra dữ liệu có cấu trúc | trạng thái sau khi tìm bàn (còn / hết / giờ gợi ý), tóm tắt trước khi gửi, lỗi form, kết quả sau gửi (mã đặt chỗ) |
| AI Validation | kiểm tra một điều kiện trên trang có đúng không | xác nhận ngày / giờ / số khách trên trang khớp yêu cầu; xác nhận đang ở đúng nhà hàng |
| Text Prompt | xử lý chữ, không cần trình duyệt | kiểm tra và chuẩn hoá thông tin khách trước khi mở web; soạn tin nhắn gửi khách |
| Conditional | rẽ nhánh theo dữ liệu | mọi hình thoi trên sơ đồ |
| Loop | lặp | thử lại khi tải trang lỗi (tối đa 3); thử các giờ gợi ý khách đã đồng ý |
| Human Interaction | hỏi / chờ khách | thông tin thiếu hoặc sai, chọn lịch khác, duyệt tóm tắt, captcha, mã xác minh, thanh toán |
| Wait | chờ một khoảng | chờ trang tải giữa các lần thử lại |
| Login | đăng nhập bằng thông tin lưu sẵn | **không dùng** cho tài khoản khách; nhà hàng bắt đăng nhập thì chuyển khách |
| File Download | tải file | thường không cần (trừ khi nhà hàng cho tải phiếu xác nhận PDF) |
| HTTP Request | gọi dịch vụ ngoài | thường không cần; có thể dùng gửi kết quả về hệ thống nhắn tin nếu nền tảng yêu cầu |
| Terminate | kết thúc với trạng thái | mỗi điểm kết thúc trên sơ đồ một Terminate có tên trạng thái |

## 3. Ánh xạ nhánh sang block

| Trong đặc tả / sơ đồ | Block |
|---|---|
| Bước kiểm tra thông tin của agent (trước khi mở web) | Text Prompt -> Conditional |
| Hỏi khách bổ sung / sửa | Human Interaction, rồi quay lại Text Prompt kiểm tra |
| Chuyển liên hệ nhà hàng | Human Interaction (gửi số điện thoại, email) -> Terminate CHUYEN_LIEN_HE_NHA_HANG |
| Mở trang, qua lời chào / popup | Go to URL -> Browser Task |
| Trang lỗi | Loop (Browser Task + Wait, tối đa 3) -> Conditional -> Human Interaction -> Terminate LOI_WEBSITE |
| Mỗi màn hình website có nhiều khả năng | Extraction (đọc trạng thái) -> Conditional |
| Chọn số khách / ngày / giờ | Browser Task (mô tả từng thao tác, xong khi thấy ...) |
| Kiểm tra trang khớp yêu cầu | AI Validation |
| Hết bàn, có gợi ý | Extraction (danh sách gợi ý) -> Human Interaction (khách chọn) -> Conditional (đổi / dừng) |
| Điền form | Browser Task |
| Tóm tắt trước khi gửi | Extraction -> Human Interaction (đồng ý / sửa / huỷ) -> Conditional |
| Gửi | Browser Action (một lần, không thử lại) |
| Kết quả sau gửi | Extraction -> Conditional (đã đặt / chờ duyệt / lỗi form / captcha, mã / lỗi lạ) |
| Captcha, mã xác minh, đăng nhập, thanh toán | Human Interaction (hand off) hoặc Terminate CHUYEN_KHACH_TU_LAM |
| Mỗi điểm kết thúc | Terminate với tên trạng thái |

## 4. Khung workflow mẫu

Đây là hình dạng đích, sửa theo nhánh thực tế của từng nhà hàng:

```
[Text Prompt] kiem_tra_thong_tin
  -> [Conditional] thong_tin_hop_le?
       thiếu/sai  -> [Human Interaction] hoi_lai_khach -> quay lại kiem_tra_thong_tin
       liên hệ riêng -> [Human Interaction] bao_lien_he_nha_hang -> [Terminate] CHUYEN_LIEN_HE_NHA_HANG
       hợp lệ     -> tiếp
[Go to URL] mo_trang_dat_ban
[Browser Task] qua_trang_dau (lời chào, popup, chọn cơ sở)
[Extraction] trang_thai_trang -> [Conditional]
       lỗi/captcha/đăng nhập -> [Human Interaction] chuyen_khach -> [Terminate] LOI_WEBSITE / CHUYEN_KHACH_TU_LAM
       lượt đặt dở  -> [AI Validation] khop_yeu_cau? -> khớp: sang dien_form / lệch: quay lại chọn
       bình thường -> tiếp
[Browser Task] chon_khach_ngay_gio
[Extraction] ket_qua_tim_ban -> [Conditional]
       hết bàn -> [Human Interaction] dua_lua_chon -> [Conditional] đổi: quay lại chon_khach_ngay_gio / dừng: [Terminate] HET_BAN
       còn bàn -> tiếp
(nếu có) [Browser Task] chon_menu / tra_loi_cau_hoi
[Browser Task] dien_form
[Extraction] tom_tat_truoc_khi_gui
[Human Interaction] khach_duyet -> [Conditional]
       sửa -> quay lại dien_form (hoặc chon_khach_ngay_gio)   huỷ -> [Terminate] KHACH_HUY
       đồng ý -> tiếp
[Browser Action] bam_gui_mot_lan
[Extraction] ket_qua_gui -> [Conditional]
       lỗi form -> [Human Interaction] hoi_lai -> quay lại dien_form
       captcha/mã/thanh toán/lỗi lạ -> [Human Interaction] chuyen_khach (không bấm lại) -> [Terminate] CHUYEN_KHACH_TU_LAM
       chờ nhà hàng duyệt -> [Terminate] CHO_NHA_HANG_XAC_NHAN
       đặt thành công -> [Terminate] THANH_CONG (kèm mã đặt chỗ)
```

Lưu ý thời gian giữ bàn: nếu website chỉ giữ bàn N phút sau khi chọn giờ, bước khach_duyet phải nhanh hơn N.
Ghi trong đặc tả: hỏi khách duyệt **trước** khi bấm giữ bàn nếu website cho phép (tóm tắt từ dữ liệu khách), hoặc
nếu quá N phút thì đọc lại trạng thái trang trước khi gửi.

## 5. Workflow Settings nên đặt

| Cài đặt | Nên đặt | Lý do |
|---|---|---|
| Model | giữ mặc định của nền tảng | |
| Automatic retry | TẮT | chạy lại cả workflow có thể gửi đặt bàn hai lần |
| Hand Off: Captcha or bot check | BẬT | agent không giải captcha |
| Hand Off: Sign-in or verification code | BẬT | đăng nhập, mã SMS / email là của khách |
| Hand Off: Anything else that blocks the page | BẬT | lỗi lạ chuyển khách thay vì đoán |
| Hand Off: Ask when the input does not settle a choice | BẬT, Questions per run 3 | giờ mơ hồ, lựa chọn website gợi ý; quá 3 câu thì nên dừng và gọi khách |
| Hand Off: Confirm before the final submit | **BẬT** | lớp an toàn thứ hai ngoài bước duyệt tóm tắt; mặc định đang TẮT, phải bật |
| Wait for the user | nhỏ hơn thời gian giữ bàn của website (vd. giữ 5 phút thì đặt 3 đến 4 phút) | khách trả lời chậm hơn thời gian giữ thì bàn có thể mất |
| Note for the user | 1 đến 2 câu: nhà hàng, đang làm gì, khách cần làm gì khi được chuyển | khách hiểu vì sao bị hỏi |
| Max Run Time | 15 đến 30 phút | đặt bàn không cần 4 giờ; chạy treo lâu dễ gửi muộn |
| Execute on Any Outcome | để trống, hoặc block gửi kết quả cho khách nếu nền tảng hỗ trợ | |
| Secrets | masked | |
| Overlap | không cho chạy chồng nếu cùng một khách | tránh đặt trùng |
| Browser | Fresh session | không mang lượt đặt dở / đăng nhập từ lần trước |

## 6. Đối chiếu workflow copilot đã dựng

Khi người dùng đưa workflow copilot dựng (hoặc CoT / overview của nó):

1. Lấy PHẦN 5 (danh sách chuyển bước) của đặc tả. Với mỗi dòng, tìm block / nhánh tương ứng. Ghi THIẾU nếu không có.
2. Mỗi hình thoi phải có Conditional với đủ số ngả. Mỗi điểm chuyển khách phải có Human Interaction.
   Mỗi điểm kết thúc phải có Terminate đúng tên.
3. Kiểm tham số: không có mặc định cho thông tin cá nhân và ngày giờ; định dạng ngày không gắn thứ.
4. Kiểm block gửi: là Browser Action riêng, đứng sau Human Interaction duyệt, không nằm trong Loop.
5. Kiểm Settings theo mục 5.
6. Trả kết quả cho người dùng thành danh sách: thiếu gì, sai loại block gì, cài đặt nào phải đổi,
   và đoạn text bổ sung để dán lại cho copilot.
