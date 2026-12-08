# Phân tích và thiết kế: dọn đơn Pharmacity

## 1. Input / Output

| Chức năng | Dữ liệu nhập (kiểu) | Kết quả in ra khi hợp lệ | Thông báo trong các bẫy |
|---|---|---|---|
| 1 | Không có | Từng dòng `<i>. <mã> \| <trạng thái> \| <tiền>` và `Tổng: <n> đơn` | Danh sách rỗng: `Chưa có đơn nào.` |
| 2 | `code` (str: `PC` + 4 chữ số), `amount_text` (str -> int > 0) | `Đã nhận đơn <MÃ>. Hiện có <n> đơn.` | `Lỗi: Mã đơn phải có dạng PC và 4 chữ số`, `Lỗi: Số tiền phải là số nguyên dương` |
| 3 | `code` (str) | `Đã hủy <k> đơn.` | Không có đơn đang `"MOI"`: `Lỗi: Không có đơn <MÃ> đang chờ` |
| 4 (3 mục phụ) | `sub_choice` (`"1"`, `"2"`, `"3"`) | `1`: `Đã bỏ <k> đơn hủy. Còn <n> đơn.`; `2`: `Đã gộp <k> đơn trùng. Còn <n> đơn.`; `3`: `Đã đảo thứ tự danh sách.` | Menu phụ sai: `Lựa chọn không hợp lệ.` |
| Menu chính | `choice` (`"1"`..`"5"`) | Gọi chức năng 1-4; chọn `5` in `Đã chốt danh sách đơn. Tạm biệt!` và thoát | `Lựa chọn không hợp lệ, vui lòng nhập số từ 1 đến 5.` |

## 2. Luồng chương trình

1. Khởi tạo danh sách 9 đơn mẫu bằng `make_orders()`.
2. Lặp vô hạn:
   - In menu chính (`show_menu()`), đọc lựa chọn `choice`.
   - `1`: gọi `show_orders(orders)` in từng đơn kèm tổng.
   - `2`: đọc mã đơn và số tiền, gọi `add_order` trong `try/except ValueError`.
   - `3`: đọc mã đơn, gọi `cancel_order` chuyển mọi đơn `"MOI"` trùng mã sang `"HUY"`.
   - `4`: gọi `clean_menu(orders)` với menu phụ:
     - `1`: `drop_cancelled(orders)` gọi `compact(orders)` rồi cắt đuôi `del orders[kept:]` một lần.
     - `2`: `merge_duplicates(orders)` dùng hai chỉ số `read`/`write` giữ đơn đầu mỗi nhóm liền nhau rồi `del orders[write:]`.
     - `3`: `reverse_in_place(orders)` hoán đổi bằng hai chỉ số `left`/`right` đi từ hai đầu vào giữa.
   - `5`: in `Đã chốt danh sách đơn. Tạm biệt!` và `break`.
   - Khác: in thông báo lựa chọn menu chính không hợp lệ.

## 3. Chạy tay compact

Danh sách mẫu ban đầu (`0..8`):
`[PC1001(M), PC1002(H), PC1003(M), PC1003(M), PC1004(H), PC1005(M), PC1005(M), PC1005(M), PC1006(M)]`

| Chỉ số đọc (`read`) | Chỉ số ghi (`write` sau bước) | Danh sách mã sau bước | Số lần gán (cộng dồn) |
|---|---|---|---|
| 0 (`PC1001`, MOI) | 1 (`read == write`, không đổi) | `PC1001, PC1002, PC1003, PC1003, PC1004, PC1005, PC1005, PC1005, PC1006` | 0 |
| 1 (`PC1002`, HUY) | 1 (bỏ qua) | `PC1001, PC1002, PC1003, PC1003, PC1004, PC1005, PC1005, PC1005, PC1006` | 0 |
| 2 (`PC1003`, MOI) | 2 (đổi ô 1 và ô 2) | `PC1001, PC1003, PC1002, PC1003, PC1004, PC1005, PC1005, PC1005, PC1006` | 2 |
| 3 (`PC1003`, MOI) | 3 (đổi ô 2 và ô 3) | `PC1001, PC1003, PC1003, PC1002, PC1004, PC1005, PC1005, PC1005, PC1006` | 4 |
| 4 (`PC1004`, HUY) | 3 (bỏ qua) | `PC1001, PC1003, PC1003, PC1002, PC1004, PC1005, PC1005, PC1005, PC1006` | 4 |
| 5 (`PC1005`, MOI) | 4 (đổi ô 3 và ô 5) | `PC1001, PC1003, PC1003, PC1005, PC1004, PC1002, PC1005, PC1005, PC1006` | 6 |
| 6 (`PC1005`, MOI) | 5 (đổi ô 4 và ô 6) | `PC1001, PC1003, PC1003, PC1005, PC1005, PC1002, PC1004, PC1005, PC1006` | 8 |
| 7 (`PC1005`, MOI) | 6 (đổi ô 5 và ô 7) | `PC1001, PC1003, PC1003, PC1005, PC1005, PC1005, PC1004, PC1002, PC1006` | 10 |
| 8 (`PC1006`, MOI) | 7 (đổi ô 6 và ô 8) | `PC1001, PC1003, PC1003, PC1005, PC1005, PC1005, PC1006, PC1002, PC1004` | 12 |

-> Trả về `(7, 12)`: 7 đơn `"MOI"` ở đầu giữ nguyên thứ tự gốc, 2 đơn `"HUY"` (`PC1002`, `PC1004`) dồn về cuối, tổng cộng 12 lần gán phần tử vào list.

## 4. remove trong vòng lặp và dồn tại chỗ

| Cách | Số phần tử bị dịch (với $n$ đơn, $m$ đơn hủy) | Big-O |
|---|---|---|
| `remove` trong vòng lặp | Mỗi lần `remove` phải tìm đơn và dịch tối đa $n - 1$ phần tử phía sau sang trái; với $m = n/2$ đơn hủy xen kẽ (ví dụ 100.000 trong 200.000 đơn), tổng số lượt dịch cỡ $\approx n^2 / 4 \approx 10^{10}$ | **O(n²)** |
| Dồn tại chỗ (2 chỉ số `read`/`write`) | Duyệt đúng 1 lượt qua $n$ phần tử, mỗi đơn `"MOI"` chuyển tối đa 1 lần (tối đa $2n$ phép gán) rồi cắt đuôi 1 lần | **O(n)** |

**Vì sao `del orders[k:]` ở cuối chỉ chạy một lần là chấp nhận được?**
Vì phần bị xóa nằm ở **cuối danh sách** (từ chỉ số `k` đến hết), nên Python không phải dịch chuyển bất kỳ phần tử nào phía sau lên (số phần tử sau `orders[k:]` bằng 0). Thao tác chỉ giảm độ dài list và giảm bộ đếm tham chiếu của $n - k$ phần tử bị bỏ, tốn tổng cộng O(n - k) ≤ O(n) và chỉ thực hiện **đúng một lần**, nên tổng độ phức tạp của `drop_cancelled` vẫn giữ nguyên là **O(n)**.
