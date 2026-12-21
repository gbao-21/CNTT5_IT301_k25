# Phân tích và thiết kế: soát vé Lotte Cinema

## 1. Input / Output

| Chức năng | Dữ liệu nhập (kiểu) | Kết quả in ra khi hợp lệ | Thông báo trong các bẫy |
|---|---|---|---|
| 1 | `code_text` (str) | `Mời vào, ghế <ghế>.` | `Lỗi: Vé không thuộc suất chiếu này: <MÃ>`, `Lỗi: Vé <MÃ> đã quét, ghế <ghế>` |
| 2 | `code_text` (str) | `Đã hoàn vé, ghế <ghế> được mở bán lại.` | `Lỗi: Vé không thuộc suất chiếu này: <MÃ>`, `Lỗi: Vé đã quét, không hoàn được` |
| 3 (menu phụ) | `sub_choice` (`"1"`, `"2"`) | `1`: `Đã vào k/n khách`; `2`: `Chưa vào: <mã (ghế)>, ...` | Tất cả đã vào: `Chưa vào: không có`; menu phụ sai: `Lựa chọn không hợp lệ.` |
| 4 | Không có | `Đã vào k/n khách. Đóng cửa phòng chiếu!` và thoát | Không có |
| Menu chính | `choice` (`"1"`..`"4"`) | Điều hướng chức năng 1-4 | `Lựa chọn không hợp lệ, vui lòng nhập số từ 1 đến 4.` |

## 2. Luồng chương trình

1. Khởi tạo `tickets = make_show()` (dict 8 vé theo thứ tự bán) và `scanned = set()`.
2. Lặp vô hạn:
   - In menu chính (`show_menu()`), đọc lựa chọn `choice`.
   - `1`: đọc mã vé, gọi `scan(tickets, scanned, code_text)`: chuẩn hóa mã `strip().upper()`, kiểm tra `code in tickets`, kiểm tra `code in scanned`, nếu hợp lệ thêm vào `scanned` và in ghế.
   - `2`: đọc mã vé, gọi `refund(tickets, scanned, code_text)`: kiểm tra thuộc suất chiếu và chưa nằm trong `scanned`, sau đó xóa khỏi `tickets` bằng `tickets.pop(code)`.
   - `3`: in menu phụ; `1` in `arrived_line(tickets, scanned)`; `2` gọi `not_arrived(tickets, scanned)` liệt kê các vé chưa quét theo thứ tự bán (rỗng in `không có`).
   - `4`: in `f"{arrived_line(tickets, scanned)}. Đóng cửa phòng chiếu!"` và `break`.
   - Khác: in `Lựa chọn không hợp lệ, vui lòng nhập số từ 1 đến 4.`.

## 3. Sau từng thao tác

| Thao tác | `scanned` | Số vé của suất | Kết quả |
|---|---|---|---|
| Bắt đầu (`make_show()`) | `set()` | 8 | — |
| Quét `LT1001` | `{"LT1001"}` | 8 | `Mời vào, ghế F07.` |
| Quét `lt1001` | `{"LT1001"}` | 8 | `Lỗi: Vé LT1001 đã quét, ghế F07` |
| Quét `LT2001` | `{"LT1001"}` | 8 | `Lỗi: Vé không thuộc suất chiếu này: LT2001` |
| Quét `lt1003` | `{"LT1001", "LT1003"}` | 8 | `Mời vào, ghế G01.` |
| Hoàn `LT1005` | `{"LT1001", "LT1003"}` | 7 | `Đã hoàn vé, ghế H10 được mở bán lại.` |
| Hoàn `LT1003` | `{"LT1001", "LT1003"}` | 7 | `Lỗi: Vé đã quét, không hoàn được` |
| Quét `LT1005` (đã hoàn) | `{"LT1001", "LT1003"}` | 7 | `Lỗi: Vé không thuộc suất chiếu này: LT1005` |

## 4. Dict, set và Big-O

- **Vì sao vé của suất chiếu dùng `dict` mà vé đã quét dùng `set`?**
  - `tickets` là **`dict`** (`mã vé -> ghế`) vì mỗi mã vé cần ánh xạ trực tiếp tới **số ghế** tương ứng (tra cứu O(1)), đồng thời `dict` trong Python giữ nguyên **thứ tự bán** để liệt kê vé chưa vào đúng thứ tự.
  - `scanned` là **`set`** vì chỉ cần biết một mã vé **đã quét hay chưa** (kiểm tra thành viên `code in scanned` và thêm `scanned.add(code)` đều O(1), tự đảm bảo không trùng, không cần lưu giá trị kèm theo).

| Hàm | Big-O thời gian (trung bình) | Lý do |
|---|---|---|
| `scan(tickets, scanned, code_text)` | **O(1)** | Tra `code in tickets` (dict), `code in scanned` (set), `scanned.add(code)` đều O(1), không duyệt danh sách vé (quét 50.000/100.000 vé chạy trong vài chục mili-giây). |
| `refund(tickets, scanned, code_text)` | **O(1)** | Kiểm tra trên dict/set và xóa bằng `tickets.pop(code)` đều O(1). |
| `not_arrived(tickets, scanned)` | **O(n)** | Duyệt qua toàn bộ $n$ vé trong `tickets` một lượt, mỗi vé kiểm tra `code not in scanned` tốn O(1). *(Nếu `scanned` là `list` thì sẽ thành O(n²)!)* |
