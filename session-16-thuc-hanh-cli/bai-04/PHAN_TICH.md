# Phân tích và thiết kế: thứ tự lên máy bay Vietjet

## 1. Input / Output

| Chức năng | Dữ liệu nhập (kiểu) | Kết quả in ra khi hợp lệ | Thông báo trong các bẫy |
|---|---|---|---|
| 1 | Không có | Từng dòng `<stt>. <mã vé> \| <nhóm> \| ghế <ghế>` xếp theo thứ tự lên máy bay | Hết khách: `Không còn khách chờ` |
| 2 | `ticket` (`VJ` + 4 chữ số), `group` (str), `seat` (`1..40` + `A..F`) | `Đã check-in <MÃ>` | `Lỗi: Mã vé phải có dạng VJ và 4 chữ số`, `Lỗi: Hành khách đã check-in: <MÃ>`, `Lỗi: Nhóm phải là một trong: Hỗ trợ đặc biệt, SkyBoss, Thường`, `Lỗi: Ghế phải gồm hàng 1-40 và chữ A-F, ví dụ 31F`, `Lỗi: Ghế <ghế> đã có người` |
| 3 | `k_text` (str -> int 1..n) | `Mời lên máy bay: <mã1>, <mã2>, ...` (và xóa khỏi danh sách chờ) | `Lỗi: Số khách phải từ 1 đến <n>`; hết khách: `Không còn khách chờ` |
| 4 | Không có | `Còn <n> khách chờ. Tạm biệt!` và thoát | Không có |
| Menu | `choice` (str, `"1"`..`"4"`) | Điều hướng chức năng 1-4 | `Lựa chọn không hợp lệ, vui lòng nhập số từ 1 đến 4.` |

## 2. Luồng chương trình

1. Khởi tạo danh sách 6 khách mẫu bằng `make_passengers()`.
2. Lặp vô hạn:
   - In menu chính (`show_menu()`), đọc lựa chọn `choice`.
   - `1`: gọi `boarding_order(passengers)` xếp bằng Insertion sort trên bản chép sâu, in danh sách (hoặc `Không còn khách chờ`).
   - `2`: đọc mã vé, nhóm, ghế; gọi `check_in(passengers, ticket, group, seat)` kiểm tra định dạng/trùng mã, chuẩn hóa nhóm qua `group_rank`, chuẩn hóa ghế qua `parse_seat`, kiểm tra trùng ghế rồi thêm cuối.
   - `3`: nếu còn khách thì đọc `k_text`, gọi `board(passengers, k_text)` mời `k` khách đầu thứ tự lên máy bay và xóa khỏi `passengers`.
   - `4`: in `Còn {len(passengers)} khách chờ. Tạm biệt!` và `break`.
   - Khác: in thông báo lựa chọn menu không hợp lệ.

## 3. Khóa so sánh ba tiêu chí

Để so sánh hai hành khách bằng đúng một phép so sánh tuple tăng dần (`key_a > key_b`), ta ánh xạ mỗi khách `[mã vé, nhóm, ghế]` thành bộ 3 phần tử:

```python
key = (group_rank(nhóm), -hàng_ghế, chữ_ghế)
```

- **Tiêu chí 1 (`group_rank`)**: `"Hỗ trợ đặc biệt" -> 0`, `"SkyBoss" -> 1`, `"Thường" -> 2` (tăng dần → nhóm ưu tiên cao lên trước).
- **Tiêu chí 2 (`-hàng_ghế`)**: vì hàng ghế cần xếp **giảm dần** (hàng 31 trước hàng 12) trong khi tuple so sánh tăng dần, ta **đổi dấu sang số âm** (`-31 < -12`), nên hàng lớn hơn có khóa nhỏ hơn và đứng trước!
- **Tiêu chí 3 (`chữ_ghế`)**: `'A' < 'B' < ... < 'F'` (tăng dần → cùng hàng thì `'31A'` trước `'31F'`).

## 4. Insertion sort: giải thuật, lưu đồ, chạy tay

**Giải thuật từng bước:**
- **B1**: Chép sâu từng hành khách sang list mới `copied = [p[:] for p in passengers]`.
- **B2**: Với `i` chạy từ `1` đến `len(copied) - 1`:
  - Lấy `current = copied[i]`, tính `current_key = _boarding_key(current)`, đặt `j = i - 1`.
  - Chừng nào `j >= 0` và `_boarding_key(copied[j]) > current_key`: dịch `copied[j + 1] = copied[j]` và giảm `j -= 1`.
  - Đặt `copied[j + 1] = current`.
- **B3**: Trả về `copied`.

**Lưu đồ:**

```mermaid
flowchart TD
    A["Bắt đầu: copied = [p[:] for p in passengers], i = 1"] --> B{"i < n?"}
    B -- Không --> Z["Trả về copied"]
    B -- Có --> C["current = copied[i], j = i - 1"]
    C --> D{"j >= 0 và key(copied[j]) > key(current)?"}
    D -- Có --> E["copied[j + 1] = copied[j]; j = j - 1"]
    E --> D
    D -- Không --> F["copied[j + 1] = current; i = i + 1"]
    F --> B
```

**Chạy tay trên 6 khách mẫu:**
Ban đầu:
- `VJ1001` `(2, -12, 'C')`, `VJ1002` `(1, -2, 'A')`, `VJ1003` `(2, -31, 'F')`, `VJ1004` `(0, -18, 'B')`, `VJ1005` `(2, -31, 'A')`, `VJ1006` `(1, -1, 'C')`

| Lượt `i` | Chèn khách (khóa) | Thứ tự mã vé sau lượt |
|---|---|---|
| `i = 1` | `VJ1002` `(1, -2, 'A')` | `VJ1002, VJ1001, VJ1003, VJ1004, VJ1005, VJ1006` |
| `i = 2` | `VJ1003` `(2, -31, 'F')` | `VJ1002, VJ1003, VJ1001, VJ1004, VJ1005, VJ1006` |
| `i = 3` | `VJ1004` `(0, -18, 'B')` | `VJ1004, VJ1002, VJ1003, VJ1001, VJ1005, VJ1006` |
| `i = 4` | `VJ1005` `(2, -31, 'A')` | `VJ1004, VJ1002, VJ1005, VJ1003, VJ1001, VJ1006` |
| `i = 5` | `VJ1006` `(1, -1, 'C')` | `VJ1004, VJ1002, VJ1006, VJ1005, VJ1003, VJ1001` |
