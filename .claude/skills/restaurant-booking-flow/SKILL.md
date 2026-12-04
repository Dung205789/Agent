---
name: restaurant-booking-flow
description: Khám phá luồng đặt bàn (hoặc đặt chỗ, đặt lịch) trên website của một nhà hàng, vẽ sơ đồ luồng nhiều làn đủ happy path và mọi edge case, viết bản text đặc tả để copilot dựng workflow tự động (các block Browser Task, Extraction, Conditional, Human Interaction...). Dùng skill này mỗi khi người dùng đưa link đặt bàn / link nhà hàng và muốn làm luồng đặt bàn, tìm edge cases, vẽ diagram luồng, viết đặc tả hoặc prompt cho copilot / agent browser, kiểm tra một workflow đặt bàn có đủ nhánh chưa, kể cả khi họ chỉ nói "làm luồng cho nhà hàng X", "dò trang đặt bàn này", "viết text cho copilot dựng workflow", hay đưa danh sách nhà hàng TableCheck, SevenRooms, eRestaurants, OpenTable, form riêng.
---

# Luồng đặt bàn: khám phá -> sơ đồ -> đặc tả -> workflow copilot

Mục tiêu cuối cùng: copilot (nền tảng dựng workflow agent trình duyệt) đọc bản đặc tả của mình là dựng được
workflow đặt bàn **đúng và đủ nhánh** cho một nhà hàng, để khi khách nhắn "đặt bàn" thì agent đã có sẵn
toàn bộ hiểu biết về trang web, chạy nhanh và không sai.

Đây là một chuỗi phụ thuộc. Lỗi ở khâu trước lan xuống mọi khâu sau, nên khâu khám phá quan trọng nhất:

```
1. Khám phá website   ->  2. Danh sách nhánh   ->  3. Sơ đồ   ->  4. Text đặc tả   ->  5. Workflow copilot
   (đi thử thật)          (happy + edge cases)      (SVG)          (text thuần)         (block + settings)
```

Người đọc sơ đồ và text là người vận hành, không phải lập trình viên. Viết bằng tiếng Việt, theo ngôn ngữ của
một người đặt bàn bằng tay: thấy gì, bấm gì, điền gì, website báo gì. Không đưa API, mã HTML, selector vào sơ đồ
và text đặc tả. (Phần ghi chú cho copilot ở bước 5 được phép gợi ý nhãn nút nguyên văn để nó bấm đúng.)

## Đầu vào cần có

- Tên nhà hàng, link website, link đặt bàn.
- Người dùng có cho phép đặt thật rồi huỷ để kiểm chứng phần sau khi gửi không. Mặc định là KHÔNG.
- Nếu có: workflow copilot hiện có, hoặc chuỗi suy nghĩ (CoT) copilot đã in ra, để đối chiếu.

Không đủ thông tin thì hỏi người dùng một lần, gộp các câu hỏi. Không đoán link đặt bàn.

## Bước 1. Khám phá website

Đọc `references/1_chien_luoc_kham_pha.md` trước khi mở trang. Tóm tắt chiến lược:

1. **Trinh sát:** nhận ra nền tảng đặt bàn, trang vào đầu tiên, các chính sách nhà hàng ghi sẵn.
2. **Đi happy path đến ngay trước nút gửi cuối cùng**, ghi lại mỗi màn hình là một "trạng thái": thấy gì,
   có ô nào, nút nào, đi tiếp sang đâu.
3. **Ở từng trạng thái, thử có hệ thống:** mỗi ô nhập thử theo nhóm giá trị (trống, hợp lệ, biên, quá biên,
   sai định dạng); mỗi nút thử bấm sai thứ tự, bấm lùi, bấm khi chưa đủ điều kiện; mỗi lựa chọn thử giá trị
   khác thường (nhóm đông, ngày xa, giờ sát).
4. **Thử môi trường:** tải lại, quay lại, mở lại sau khi bỏ dở, để quá thời gian giữ chỗ.
5. **Đọc hết chữ website tự hiển thị:** chính sách, thông báo, ô mờ, ô bắt buộc. Mỗi thông báo là một nhánh.
6. **Dừng khi bão hoà:** mọi trạng thái đã ghé, mọi ô đã thử đủ nhóm giá trị, vài lần thử gần nhất không
   phát hiện trạng thái hay thông báo mới.

Tình huống mỗi website mỗi khác, không có danh sách cố định nào đủ. `references/2_goi_y_tinh_huong.md` là danh
sách gợi ý để không bỏ sót loại tình huống phổ biến, nhưng nguồn chính là những gì website tự lộ ra khi thử.
Khi website có thứ không nằm trong gợi ý, thêm vào kết quả như một tình huống mới.

Quy tắc an toàn khi khám phá (lý do: mỗi lần gửi là một đặt bàn thật, tốn chỗ của nhà hàng và ảnh hưởng khách khác):
- Không bấm nút gửi cuối cùng với thông tin hợp lệ. Muốn xem lỗi form thì để trống ít nhất một ô bắt buộc.
- Không nhập thẻ, không đăng nhập, không giải captcha, không nhập mã xác minh.
- Phần sau khi gửi ghi "CHƯA KIỂM CHỨNG", trừ khi người dùng cho phép đặt thật rồi huỷ.

Kết thúc bước 1 bằng **bản đồ trạng thái** và **bảng tình huống**, mỗi tình huống có một trong ba kết luận:
ĐÃ THẤY (kèm điều website hiển thị, nguyên văn) / CHƯA KIỂM CHỨNG (kèm lý do) / KHÔNG ÁP DỤNG (kèm lý do).

## Bước 2. Gom thành danh sách nhánh

Từ bản đồ trạng thái, liệt kê:
- **Happy path:** chuỗi bước ngắn nhất từ lúc khách yêu cầu đến lúc nhận xác nhận.
- **Mỗi điểm rẽ:** câu hỏi rẽ là gì, có những ngả nào, ngả nào dẫn đi đâu.
- **Mỗi điểm cần người:** khách phải quyết định (chọn lịch khác, duyệt tóm tắt) hoặc phải tự làm
  (captcha, mã xác minh, đăng nhập, thanh toán, website lỗi).
- **Mỗi điểm kết thúc:** thành công, khách dừng, khách huỷ, chuyển khách tự làm, chuyển khách gọi nhà hàng.

Mọi ngả phải dẫn tới một bước tiếp hoặc một điểm kết thúc. Không có ngả cụt.

## Bước 3. Vẽ sơ đồ

Đọc `references/3_quy_uoc_so_do.md`. Số làn tuỳ luồng, miễn mỗi bên tham gia có một làn khi nó làm việc
riêng (thường là Khách hàng, AI Agent, Website; thêm Nhà hàng nếu nhân viên phải xác nhận, Cổng thanh toán nếu
có cọc, Email/SMS nếu có mã xác minh...).

Vẽ bằng script có sẵn, không vẽ SVG tay (vẽ tay rất tốn thời gian và hay lệch mũi tên):

```
python3 scripts/ve_so_do.py <file_luong.json> <file_ra.svg> [--png file_xem_truoc.png]
```

Cấu trúc `file_luong.json` có trong `references/3_quy_uoc_so_do.md`, ví dụ ở `assets/vi_du_luong.json` (ảnh mẫu đã vẽ: `assets/vi_du_so_do.png`).
Sau khi vẽ, mở ảnh xem trước kiểm tra chữ không tràn, mũi tên không đè chữ. Sửa file json rồi vẽ lại.

## Bước 4. Viết text đặc tả

Đọc `references/4_viet_dac_ta.md` và dùng khung `assets/khung_dac_ta.txt`. Text thuần, không markdown.
Mỗi ô trên sơ đồ là một bước cùng mã trong text, mỗi mũi tên là một dòng trong danh sách chuyển bước.
Text phải đứng được một mình: copilot không nhìn sơ đồ vẫn dựng đủ luồng.

## Bước 5. Chuẩn bị cho copilot

Đọc `references/5_copilot_workflow.md`. File này mô tả các loại block của copilot, phần cài đặt Workflow
Settings (Hand Off to the User, Confirm before the final submit, Automatic retry...), cách copilot suy nghĩ
khi dựng (kèm mẫu CoT thật và những gì nó đã làm rơi), và cách ánh xạ từng loại nhánh sang block.

Đầu ra bước 5:
- Prompt giao việc cho copilot (khung `assets/prompt_copilot.txt`), đính kèm text đặc tả.
- Bảng ánh xạ gợi ý: bước nào trong đặc tả -> block nào, cài đặt nào phải bật / tắt.
- Nếu người dùng đưa workflow copilot đã dựng: đối chiếu với danh sách chuyển bước, liệt kê nhánh thiếu,
  block sai loại, cài đặt sai.

## Nghiệm thu

Trước khi giao, tự kiểm theo `references/6_nghiem_thu.md` và báo rõ cho người dùng: cái gì đã đủ,
cái gì CHƯA KIỂM CHỨNG, cái gì còn thiếu và vì sao.

## Đầu ra giao cho người dùng

Lưu trong một thư mục theo tên nhà hàng:
- `bang_tinh_huong.txt`: bản đồ trạng thái và bảng tình huống (bước 1)
- `luong.json` và `so_do.svg` (+ ảnh xem trước png): sơ đồ (bước 3)
- `dac_ta.txt`: text đặc tả (bước 4)
- `prompt_copilot.txt`: prompt giao copilot và bảng ánh xạ block (bước 5)

Trả lời người dùng ngắn gọn: luồng có những nhánh nào, chỗ nào phải chuyển cho khách, chỗ nào chưa kiểm chứng.
