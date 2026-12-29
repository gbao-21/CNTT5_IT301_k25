# Phân tích và thiết kế: tra cứu kho trang sức PNJ

## 1. Input / Output

| Chức năng | Dữ liệu nhập (kiểu) | Kết quả in ra khi hợp lệ | Thông báo trong các bẫy |
|---|---|---|---|
| 1 | Không có | Từng dòng `<vị trí>. <mã> \| <tên>` (vị trí từ 0) | Kho rỗng: `Kho đang trống.` |
| 2 | `code_text` (str, `PNJ` + 4 chữ số) | `Tìm thấy <mã> \| <tên> ở vị trí <i> (<k> lần xét)` hoặc `Không có <mã> (<k> lần xét)` | `Lỗi: Mã sản phẩm phải có dạng PNJ và 4 chữ số`; kho rỗng trả `Không có <mã> (0 lần xét)` |
| 3 | `code_text` (str), `name_text` (str, 1..30 ký tự) | `Đã thêm <MÃ> ở vị trí <i>` | `Lỗi: Mã sản phẩm phải có dạng PNJ và 4 chữ số`, `Lỗi: Mã sản phẩm đã có: <MÃ>`, `Lỗi: Tên sản phẩm phải có từ 1 đến 30 ký tự` |
| 4 | Không có | `Kho có <n> sản phẩm. Tạm biệt!` và thoát | Không có |
| Menu | `choice` (str, `"1"`..`"4"`) | Điều hướng chức năng 1-4 | `Lựa chọn không hợp lệ, vui lòng nhập số từ 1 đến 4.` |

## 2. Luồng chương trình

1. Khởi tạo kho mẫu 7 sản phẩm đã xếp tăng dần theo mã bằng `make_stock()`.
2. Lặp vô hạn:
   - In menu chính (`show_menu()`), đọc lựa chọn `choice`.
   - `1`: duyệt in danh sách theo chỉ số từ 0.
   - `2`: đọc mã sản phẩm, chuẩn hóa bằng `check_code`, gọi `find_item(items, code)` tìm nhị phân trên `[lo, hi]` kèm đếm số lần xét, in kết quả.
   - `3`: đọc mã và tên sản phẩm, gọi `add_item(items, code_text, name_text)` (kiểm tra mã, tìm vị trí chèn bằng `insert_position`, kiểm tra trùng mã, kiểm tra độ dài tên 1..30, chèn vào đúng chỗ).
   - `4`: in `Kho có {len(items)} sản phẩm. Tạm biệt!` và `break`.
   - Khác: in `Lựa chọn không hợp lệ, vui lòng nhập số từ 1 đến 4.`.

## 3. Tìm kiếm nhị phân: giải thuật, lưu đồ, chạy tay

**Giải thuật từng bước (`find_item`):**
- **B1**: Chuẩn hóa `target = code.strip().upper()`, đặt `lo = 0`, `hi = len(items) - 1`, `steps = 0`.
- **B2**: Kiểm tra `lo <= hi`. Nếu sai thì dừng và trả về `(None, steps)`.
- **B3**: Tính `mid = (lo + hi) // 2`, tăng `steps += 1`.
- **B4**: Nếu `items[mid][0] == target` → trả về `(mid, steps)`.
- **B5**: Nếu `items[mid][0] < target` → `lo = mid + 1`; ngược lại → `hi = mid - 1`. Quay lại B2.

**Lưu đồ:**

```mermaid
flowchart TD
    A["lo = 0, hi = len(items) - 1, steps = 0"] --> B{"lo <= hi?"}
    B -- Không --> Z["Trả về (None, steps)"]
    B -- Có --> C["mid = (lo + hi) // 2; steps += 1"]
    C --> D{"items[mid][0] == target?"}
    D -- Có --> E["Trả về (mid, steps)"]
    D -- Không --> F{"items[mid][0] < target?"}
    F -- Có --> G["lo = mid + 1"]
    F -- Không --> H["hi = mid - 1"]
    G --> B
    H --> B
```

**Chạy tay trên 7 mã mẫu (`0..6`: `PNJ1003, PNJ1008, PNJ1012, PNJ1017, PNJ1021, PNJ1026, PNJ1030`):**

- **Tra `PNJ1003` (mã đầu, vị trí 0):**
  1. `lo=0, hi=6, mid=3`: `PNJ1017 > PNJ1003` → `hi = 2` (1 lần xét)
  2. `lo=0, hi=2, mid=1`: `PNJ1008 > PNJ1003` → `hi = 0` (2 lần xét)
  3. `lo=0, hi=0, mid=0`: `PNJ1003 == PNJ1003` → trả `(0, 3)`.

- **Tra `PNJ1030` (mã cuối, vị trí 6):**
  1. `lo=0, hi=6, mid=3`: `PNJ1017 < PNJ1030` → `lo = 4` (1 lần xét)
  2. `lo=4, hi=6, mid=5`: `PNJ1026 < PNJ1030` → `lo = 6` (2 lần xét)
  3. `lo=6, hi=6, mid=6`: `PNJ1030 == PNJ1030` → trả `(6, 3)`.

- **Tra `PNJ1020` (không có):**
  1. `lo=0, hi=6, mid=3`: `PNJ1017 < PNJ1020` → `lo = 4` (1 lần xét)
  2. `lo=4, hi=6, mid=5`: `PNJ1026 > PNJ1020` → `hi = 4` (2 lần xét)
  3. `lo=4, hi=4, mid=4`: `PNJ1021 > PNJ1020` → `hi = 3` (3 lần xét)
  4. `lo=4 > hi=3` → dừng, trả `(None, 3)`.

## 4. Vì sao `lo <= hi`; vì sao vòng lặp dừng

- **Vì sao phải là `lo <= hi`**: đoạn tìm kiếm là đoạn đóng `[lo, hi]`. Khi chỉ còn đúng 1 phần tử (`lo == hi`), phần tử đó **chưa được xét** và vẫn có thể là mã cần tìm. Nếu viết `while lo < hi`:
  - Khi tra mã đầu `PNJ1003`: sau 2 bước `lo = 0, hi = 0`, điều kiện `0 < 0` là `False` nên vòng lặp thoát ngay mà **bỏ sót ô 0**, báo sai "không có" (tương tự với mã cuối `PNJ1030` tại `lo = 6, hi = 6`).
- **Vì sao vòng lặp luôn dừng**: vì `lo <= mid <= hi`, mỗi vòng chưa tìm thấy hoặc đặt `lo = mid + 1` (tăng `lo` ít nhất 1) hoặc đặt `hi = mid - 1` (giảm `hi` ít nhất 1). Độ dài đoạn `hi - lo + 1` giảm ít nhất một nửa sau mỗi bước nên chắc chắn trở thành `<= 0` (`lo > hi`) sau hữu hạn vòng.

## 5. Số lần xét nhiều nhất và Big-O

- **Số lần xét nhiều nhất với `n` mã**: $\lfloor \log_2 n \rfloor + 1$ (với `n = 7` là `3` lần; với `n = 9.000` là $\lfloor \log_2 9000 \rfloor + 1 = 13 + 1 = 14$ lần).
- **Big-O thời gian**:
  - **Tra cứu (`find_item`)**: **O(log n)** (bộ nhớ phụ O(1)).
  - **Thêm sản phẩm (`add_item`)**: tìm vị trí chèn bằng `insert_position` tốn **O(log n)**, nhưng thao tác `items.insert(pos, ...)` trên Python `list` phải dồn tối đa $n$ phần tử phía sau sang phải tốn **O(n)** → tổng cộng **O(n)**.
