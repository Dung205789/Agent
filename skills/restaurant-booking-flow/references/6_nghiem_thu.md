# Nghiệm thu trước khi giao

Đi hết danh sách. Mục nào không đạt thì sửa, hoặc ghi rõ lý do vào phần "chưa kiểm chứng / còn thiếu" khi báo người dùng.

## Khám phá (bước 1)
- [ ] Đã đi happy path tới ngay trước nút gửi cuối cùng, có ảnh / ghi chú mỗi màn hình.
- [ ] Mỗi ô nhập đã thử: trống, hợp lệ, biên, quá biên, sai định dạng; có thông báo lỗi nguyên văn.
- [ ] Số khách, ngày, giờ đã thử biên (nhỏ nhất, lớn nhất, quá lớn, ngày xa nhất, giờ sát, giờ hôm nay).
- [ ] Đã thử: hết bàn, quay lại, tải lại, bỏ dở rồi mở lại, để quá thời gian giữ chỗ.
- [ ] Đã đọc hết chính sách / thông báo website tự hiển thị.
- [ ] Đã soát `2_goi_y_tinh_huong.md`, mỗi nhóm có kết luận ĐÃ THẤY / CHƯA KIỂM CHỨNG / KHÔNG ÁP DỤNG.
- [ ] Đạt điều kiện bão hoà.
- [ ] Không có đặt bàn thật nào được gửi (trừ khi người dùng cho phép, và đã huỷ).

## Sơ đồ (bước 3)
- [ ] `ve_so_do.py` không in cảnh báo nào.
- [ ] Có đủ 8 nhóm nhánh bắt buộc trong `3_quy_uoc_so_do.md` (hoặc ghi KHÔNG ÁP DỤNG).
- [ ] Mỗi nhánh riêng phát hiện khi khám phá đều có trên sơ đồ.
- [ ] Không có chữ kỹ thuật (API, selector, mã HTML).
- [ ] Ảnh xem trước: chữ không tràn, nhãn không chồng, mũi tên không đè chữ.
- [ ] Bước chưa kiểm chứng có (*) và ghi chú.

## Text đặc tả (bước 4)
- [ ] Text thuần, đủ 9 phần theo khung.
- [ ] Mỗi mã trên sơ đồ có trong text, và ngược lại. Số dòng PHẦN 5 bằng số mũi tên trên sơ đồ.
- [ ] Mỗi ô nhập có ví dụ đúng, ví dụ sai, thông báo lỗi nguyên văn.
- [ ] Mỗi điểm rẽ có dấu hiệu nhận biết trên màn hình.
- [ ] Mỗi chỗ chuyển khách có mẫu tin nhắn.
- [ ] Mỗi điểm kết thúc có tên trạng thái.
- [ ] Không có mặc định cho thông tin cá nhân và ngày giờ.
- [ ] Bảng kịch bản có ít nhất một dòng cho mỗi nhánh.

## Copilot (bước 5)
- [ ] Prompt nói rõ: mỗi hình thoi là một Conditional, mỗi chuyển khách là Human Interaction, mỗi kết thúc là Terminate.
- [ ] Bảng ánh xạ bước -> block đầy đủ.
- [ ] Settings: Confirm before the final submit BẬT, Automatic retry TẮT, Wait for the user nhỏ hơn thời gian giữ bàn.
- [ ] Nếu có workflow copilot đã dựng: đã đối chiếu từng dòng chuyển bước và liệt kê chỗ thiếu.
