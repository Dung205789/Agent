# Quy ước vẽ sơ đồ luồng đặt bàn

Sơ đồ dùng để người vận hành nhìn một lần là thấy đủ luồng: ai làm gì, rẽ ở đâu, kết thúc thế nào.
Nó cũng là "bản gốc" cho text đặc tả: mỗi ô trên sơ đồ là một bước trong text, mỗi mũi tên là một dòng chuyển bước.

## 1. Làn (lane)

Số làn không cố định. Mỗi bên **tự làm việc hoặc tự ra quyết định** trong luồng thì có một làn riêng.
Bên nào chỉ "bị nhắc tên" mà không làm gì thì không cần làn.

| Làn thường gặp | Khi nào cần |
|---|---|
| Khách hàng | luôn có: đưa yêu cầu, sửa thông tin, duyệt tóm tắt, tự làm phần agent không được làm |
| AI Agent (Browser Use) | luôn có: kiểm tra thông tin, thao tác trên website, báo khách |
| Website đặt bàn | luôn có: hiển thị, báo lỗi, báo còn / hết bàn, giữ chỗ |
| Nhà hàng | khi nhân viên phải duyệt yêu cầu, gọi lại, gửi link cọc |
| Cổng thanh toán | khi có cọc / trả trước trên web (nhập thẻ, OTP ngân hàng) |
| Email / SMS / Zalo | khi có mã xác minh hoặc xác nhận gửi qua kênh riêng mà luồng phụ thuộc vào |

Gộp làn khi hai bên luôn đi cùng nhau (ví dụ "Website và nhà hàng" nếu nhà hàng không làm gì riêng).
Thứ tự làn: Khách hàng bên trái, Agent kế tiếp, rồi website, các bên còn lại theo thứ tự xuất hiện.

## 2. Hình

| Hình | Dùng cho | Cách viết chữ |
|---|---|---|
| Chấm đen (start) | điểm bắt đầu, đúng **một** | không chữ |
| Hộp bo góc (action) | một việc của một bên | động từ đầu câu: "Chọn số khách...", "Điền Email...", "Hiển thị..." |
| Hình thoi (decision) | điểm rẽ | câu hỏi ngắn có dấu hỏi: "Còn bàn?", "Khách đồng ý?" |
| Vòng tròn kép (end) | điểm kết thúc | không chữ; ý nghĩa đọc từ ô ngay trước |

Mỗi mũi tên ra từ hình thoi **phải có nhãn**: kết quả cụ thể ("Hết bàn", "Thông tin sai", "Captcha, mã, lỗi lạ"),
không dùng "Có / Không" trừ khi câu hỏi thật sự là có / không.

## 3. Cách viết chữ trong ô

- Ngôn ngữ của người đặt bàn bằng tay: thấy gì, bấm gì, điền gì, website báo gì.
- Nhãn nút / thông báo của website viết nguyên văn trong ngoặc kép: Bấm "Confirm and continue".
- Không API, không mã HTML, không selector, không tên biến.
- Một ô một việc. Ô quá 3 dòng thì tách hoặc rút gọn; chi tiết đưa xuống text đặc tả.
- Bước **chưa kiểm chứng** (thường là sau khi gửi) thêm `(*)` cuối câu và ghi chú ở `note`.

## 4. Những nhánh sơ đồ nào cũng phải có

Thiếu một trong các nhánh dưới đây thì sơ đồ chưa đạt, trừ khi ghi rõ KHÔNG ÁP DỤNG trong bảng tình huống:

1. Kiểm tra thông tin khách -> thiếu / sai -> hỏi lại -> quay lại kiểm tra (vòng lặp).
2. Yêu cầu không đặt online được (nhóm lớn, phòng riêng, sự kiện) -> chuyển liên hệ nhà hàng -> kết thúc.
3. Website lỗi / captcha / bắt đăng nhập ngay khi vào -> chuyển khách -> kết thúc.
4. Hết bàn -> đưa lựa chọn website gợi ý -> khách chọn lại (quay về bước chọn) hoặc dừng.
5. Tóm tắt -> khách đồng ý / cần sửa (quay lại) / huỷ.
6. Gửi -> lỗi thông tin (quay lại sửa) / captcha, mã, lỗi lạ (chuyển khách, không bấm lại) / đã gửi.
7. Sau khi gửi: đặt được ngay hay chờ nhà hàng duyệt; có cọc hay không.
8. Mọi nhánh riêng của website này phát hiện ở bước khám phá (chọn menu, câu hỏi bắt buộc, chọn khu vực,
   hết giờ giữ chỗ, lượt đặt dở...).

## 5. File json cho `scripts/ve_so_do.py`

```json
{
  "title": "Luồng đặt bàn tại <tên nhà hàng>",
  "lane_width": 330,
  "lanes": [ {"id": "KH", "name": "Khách hàng"}, {"id": "AG", "name": "AI Agent (Browser Use)"} ],
  "nodes": [
    {"id": "S",  "lane": "KH", "type": "start"},
    {"id": "C1", "lane": "KH", "type": "action", "text": "Yêu cầu đặt bàn ..."},
    {"id": "A1", "lane": "AG", "type": "action", "text": "Kiểm tra thông tin ...", "with": "C1"},
    {"id": "D1", "lane": "AG", "type": "decision", "text": "Thông tin hợp lệ?"},
    {"id": "E1", "lane": "KH", "type": "end"}
  ],
  "edges": [
    {"from": "S", "to": "C1"},
    {"from": "D1", "to": "C2", "label": "Thiếu hoặc sai"}
  ],
  "note": "(*) Chưa kiểm chứng: ..."
}
```

- `type`: `start`, `action`, `decision`, `end`.
- **Thứ tự trong `nodes` là thứ tự hàng từ trên xuống.** Mỗi nút một hàng mới, trừ khi có `"with": "<id nút trước>"`
  thì nằm cùng hàng với nút đó (dùng cho hai bên làm việc cùng lúc, hoặc ô phản hồi đặt ngang hàng ô hỏi).
- Đặt các nút theo đúng trình tự happy path, chèn nhánh phụ ngay sau điểm rẽ của nó, để mũi tên ngắn và ít cắt nhau.
- Mã nút dùng lại y nguyên trong text đặc tả. Gợi ý: S start, C khách hàng, A agent, W website, N nhà hàng,
  P thanh toán, D... hình thoi (DC của khách, DW của website), E kết thúc.
- `lane_width` 300 đến 380; chữ dài thì tăng lên.

Chạy:

```
python3 scripts/ve_so_do.py luong.json so_do.svg --png so_do.png
```

Script tự kiểm tra và in cảnh báo: số điểm bắt đầu khác 1, ô kết thúc có mũi tên ra, ngõ cụt, nút không tới được,
hình thoi ít hơn 2 ngả, ngả rẽ thiếu nhãn, nút không đi tới được điểm kết thúc. **Sửa hết cảnh báo** rồi mới giao.
Sau đó mở ảnh png xem: chữ không tràn, mũi tên không đè chữ, nhãn không chồng nhau. Nếu chồng, đổi thứ tự nút
hoặc dùng `with` để đổi hàng rồi vẽ lại.

Ví dụ đầy đủ: `assets/vi_du_luong.json` (ảnh: `assets/vi_du_so_do.png`). Đây là ví dụ cấu trúc chung,
không phải luồng của nhà hàng thật; mỗi nhà hàng phải vẽ từ kết quả khám phá của chính nó.
