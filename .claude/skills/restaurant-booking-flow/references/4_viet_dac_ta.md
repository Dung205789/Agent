# Viết text đặc tả cho copilot

Text đặc tả là đầu vào duy nhất copilot đọc để dựng workflow. Copilot không nhìn sơ đồ, không tự đi khám phá
lại cho kỹ (nó chỉ "inspect" lướt trang đầu), nên **cái gì không viết ra thì workflow sẽ không có**.

## Nguyên tắc

1. **Text thuần**, không markdown (không #, **, bảng |). Tách phần bằng dòng `====`, tách giai đoạn bằng `----`.
2. **Đứng được một mình:** người chưa từng thấy website đọc xong vẫn đặt được bàn và xử lý được mọi nhánh.
3. **Trùng mã với sơ đồ:** mỗi ô trên sơ đồ là một bước cùng mã; mỗi mũi tên là một dòng "Tiếp theo" hoặc một ngả rẽ.
   Không có bước trong text mà không có trên sơ đồ, và ngược lại.
4. **Ngôn ngữ người đặt bàn bằng tay:** thấy gì, bấm gì, điền gì. Nhãn nút và thông báo của website viết **nguyên văn**
   trong ngoặc kép, đúng ngôn ngữ giao diện đã chọn (thường chọn bản tiếng Anh để nhãn cố định).
5. **Mỗi ô nhập có ví dụ đúng và ví dụ sai**, kèm thông báo lỗi nguyên văn của website.
6. **Mỗi điểm rẽ có dấu hiệu nhận biết:** agent nhìn thấy chữ gì / ô gì trên màn hình thì biết đang ở ngả nào.
7. **Mỗi chỗ chuyển cho khách có mẫu tin nhắn** viết sẵn: nói chuyện gì, đưa lựa chọn gì, cần khách làm gì.
8. **Mỗi điểm kết thúc có tên trạng thái** cố định (vd. THANH_CONG, CHO_NHA_HANG_XAC_NHAN, KHACH_HUY, HET_BAN,
   CHUYEN_KHACH_TU_LAM, CHUYEN_LIEN_HE_NHA_HANG, LOI_WEBSITE) để copilot gắn vào khối kết thúc.
9. **Giới hạn nói bằng số:** giữ bàn bao nhiêu phút, khách tối đa bao nhiêu, đặt trước tối đa bao nhiêu ngày,
   các ca giờ, bước giờ, số lần thử lại.
10. **Phân biệt rõ ĐÃ THẤY và CHƯA KIỂM CHỨNG.** Bước chưa kiểm chứng ghi kèm cách xử lý an toàn khi gặp thực tế khác.
11. **Không để copilot tự điền mặc định** thông tin cá nhân (tên, email, số điện thoại) hay ngày giờ. Ghi rõ:
    "các thông tin này không có giá trị mặc định; thiếu thì hỏi khách".

## Cấu trúc bắt buộc (theo `assets/khung_dac_ta.txt`)

- PHẦN 1. Thông tin chung: nhà hàng, địa chỉ, liên hệ, nền tảng, link bắt đầu, ngày khám phá, có cọc / menu /
  câu hỏi bắt buộc / đăng nhập / captcha không, thời gian giữ bàn, các bên tham gia (= các làn).
- PHẦN 2. Thông tin cần lấy từ khách: bắt buộc, không bắt buộc, giá trị mặc định chỉ cho trường không phải cá nhân.
- PHẦN 3. Quy tắc kiểm tra trước khi mở website: mỗi quy tắc có ví dụ đúng / sai và cách xử lý.
- PHẦN 4. Luồng chi tiết từng bước theo giai đoạn. Mỗi bước:
  ```
  <MÃ> (<Bên làm>) <Việc làm, cách làm, chữ nguyên văn trên màn hình>
  Dấu hiệu nhận biết: ...            (nếu là trạng thái màn hình)
  - <Ngả 1>: sang <MÃ>.              (nếu là điểm rẽ)
  - <Ngả 2>: sang <MÃ>.
  Tiếp theo: <MÃ>.                   (nếu là bước thường)
  ```
- PHẦN 5. Danh sách chuyển bước: mỗi dòng `MÃ_NGUỒN -> MÃ_ĐÍCH (nhãn)`. Đây là bảng copilot và người nghiệm thu
  dùng để đối chiếu, phải khớp số mũi tên trên sơ đồ.
- PHẦN 6. Mẫu tin nhắn gửi khách: tóm tắt trước khi gửi, hết bàn, thông tin sai, chuyển khách tự làm, thành công,
  chờ nhà hàng xác nhận, cọc.
- PHẦN 7. Quy tắc an toàn: không bấm gửi hai lần, không đăng nhập, không giải captcha, không nhập thẻ / OTP,
  không tick nhận quảng cáo, không chọn nhà hàng khác khi khách chưa đồng ý, luôn chờ khách duyệt tóm tắt.
- PHẦN 8. Bảng kịch bản và kết quả mong đợi: mỗi dòng một kịch bản (đầu vào -> đường đi qua các mã -> trạng thái
  kết thúc). Ít nhất: happy path, mỗi lỗi kiểm tra, hết bàn có đổi / không đổi, khách sửa / huỷ ở tóm tắt,
  lỗi form khi gửi, captcha khi gửi, hết giờ giữ chỗ, và mọi nhánh riêng của website.
- PHẦN 9. Điều chưa kiểm chứng và giả định.

## Lỗi hay gặp khi viết

- Viết "chọn ngày giờ" mà không nói **bấm vào đâu, lịch hiện ra thế nào, ngày mờ nghĩa là gì, sang tháng bằng nút nào**.
- Gộp nhiều nhánh vào một câu "nếu có lỗi thì báo khách": copilot sẽ dựng một khối duy nhất, mất phân nhánh.
- Quên vòng quay lại (sửa thông tin, đổi giờ): copilot dựng luồng thẳng một chiều.
- Ghi ví dụ ngày cụ thể ("Fri Dec 10") làm mặc định: sai thứ / hết hạn khi chạy ngày khác.
- Để bước "bấm xác nhận đặt bàn" ngay sau bước điền form, không có bước duyệt của khách.
