# Phân tích và thiết kế: thẻ thành viên Highlands

## 1. Input / Output

| Chức năng | Dữ liệu nhập (kiểu) | Kết quả in ra khi hợp lệ | Thông báo trong các bẫy |
|---|---|---|---|
| 1 | Không có | Từng dòng `<stt>. <tiền>` và `Điểm: <p> - Hạng: <hạng>` | Lịch sử rỗng: `Chưa có hóa đơn nào.` |
| 2 | `amount_text` (str -> int trong 1.000..5.000.000) | `Đã thêm hóa đơn <tiền>. Điểm mới: <p>.` | `Lỗi: Số tiền phải là số nguyên từ 1.000 đến 5.000.000` |
| 3 | `threshold_text` (str -> int > 0) | `Có <k> hóa đơn từ <ngưỡng> trở lên.` | `Lỗi: Ngưỡng phải là số nguyên dương` |
| 4 | Không có | `Hóa đơn lớn nhất: <tiền>` | Lịch sử rỗng: `Chưa có hóa đơn nào.` |
| Menu | `choice` (str, `"1"`..`"5"`) | Gọi chức năng 1-4; chọn `5` in `Cảm ơn quý khách. Hẹn gặp lại!` và thoát | `Lựa chọn không hợp lệ, vui lòng nhập số từ 1 đến 5.` |

## 2. Luồng chương trình

1. Khởi tạo lịch sử hóa đơn bằng `make_bills()`.
2. Lặp vô hạn:
   - In menu chính (`show_menu()`), đọc lựa chọn `choice`.
   - Nếu `choice == "1"`: gọi `show_history(bills)` in từng hóa đơn (hoặc báo rỗng), tính điểm bằng `total_points` và hạng thẻ bằng `tier`.
   - Nếu `choice == "2"`: đọc số tiền, gọi `add_bill` trong `try/except ValueError`; nếu hợp lệ thì thêm vào cuối lịch sử và in điểm mới, ngược lại in `Lỗi: <thông báo>`.
   - Nếu `choice == "3"`: gọi `count_menu(bills)` đọc ngưỡng nguyên dương (sai thì báo lỗi), gọi `count_big` đệ quy đếm hóa đơn `>= threshold`.
   - Nếu `choice == "4"`: gọi `largest(bills)`; nếu `None` in `Chưa có hóa đơn nào.`, ngược lại in `Hóa đơn lớn nhất: <tiền>`.
   - Nếu `choice == "5"`: in lời tạm biệt và `break`.
   - Trường hợp khác: in `Lựa chọn không hợp lệ, vui lòng nhập số từ 1 đến 5.` và hỏi lại.

## 3. Ba hàm đệ quy

| Hàm | Trường hợp cơ sở | Bước đệ quy | Vì sao dừng |
|---|---|---|---|
| `total_points` | `bills == []` -> trả về `0` | `(bills[0] // 10000) + total_points(bills[1:])` | Mỗi lần gọi cắt bỏ 1 phần tử đầu (`bills[1:]`), độ dài list giảm đi 1 nên sau `n` bước chắc chắn về list rỗng `[]`. |
| `count_big` | `bills == []` -> trả về `0` | `(1 nếu bills[0] >= threshold ngược lại 0) + count_big(bills[1:], threshold)` | Mỗi lần gọi giảm độ dài `bills` đi 1 phần tử nên chắc chắn chạm cơ sở `[]` sau `n` bước. |
| `largest` | `bills == []` -> trả về `None`; `len(bills) == 1` -> trả về `bills[0]` | `rest_largest = largest(bills[1:])`; trả về số lớn hơn giữa `bills[0]` và `rest_largest` | Mỗi lần gọi giảm độ dài `bills` đi 1 phần tử nên sau `n - 1` bước chắc chắn chạm cơ sở `len(bills) == 1`. |

Chuỗi lời gọi của `total_points([45000, 120000, 59000])`:

```plaintext
total_points([45000, 120000, 59000])
= (45000 // 10000) + total_points([120000, 59000])
= 4 + ((120000 // 10000) + total_points([59000]))
= 4 + (12 + ((59000 // 10000) + total_points([])))
= 4 + (12 + (5 + 0))
= 4 + (12 + 5)
= 4 + 17
= 21
```

## 4. Hội viên có 5.000 hóa đơn

- **Chuyện gì xảy ra**: cả 3 hàm đệ quy (`total_points`, `count_big`, `largest`) đều sẽ dừng đột ngột và báo lỗi **`RecursionError: maximum recursion depth exceeded`**.
- **Vì sao**: mỗi lời gọi xử lý 1 hóa đơn sẽ tạo thêm 1 khung ngăn xếp (stack frame) mới trên call stack và chỉ giải phóng khi đi tới trường hợp cơ sở. Với 5.000 hóa đơn, độ sâu đệ quy cần thiết lên tới ~5.000 khung, vượt xa giới hạn mặc định của Python (thường là `1000`, xem qua `sys.getrecursionlimit()`). Ngoài ra, việc cắt lát `bills[1:]` ở mỗi tầng còn tạo ra hàng nghìn list con với tổng số phần tử sao chép cỡ $n(n - 1) / 2 \approx 12{,}5$ triệu phần tử, gây tốn thời gian O(n²) và tốn bộ nhớ.
