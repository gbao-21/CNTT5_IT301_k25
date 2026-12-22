# Phân tích lỗi: báo cáo số phép so sánh

## 1. Mỗi dòng dem += 1 đang đếm gì

| Hàm | Vị trí bộ đếm (mã cũ) | Thực ra đếm |
|---|---|---|
| `selection_sort_dem` | Ngoài vòng `for j`, ngay trước lệnh đổi chỗ `a[i], a[min_index] = ...` | Số **lượt chọn (vòng ngoài)** — luôn bằng `n - 1` (với 5 phần tử luôn ra `4`), không phải số phép so sánh. |
| `bubble_sort_dem` | Bên trong khối `if a[j] > a[j + 1]:` | Số **lần đổi chỗ (swap)**, bỏ qua mọi lần so sánh mà cặp đã đúng thứ tự. |
| `insertion_sort_dem` | Bên trong thân `while j >= 0 and a[j] > key:` | Số **lần dịch phần tử sang phải (shift)**, bỏ qua lần so sánh `a[j] > key` trả `False` làm vòng dừng lại. |

## 2. Selection trên list đã xếp

Chạy tay trên `[12, 18, 25, 31, 40]` ($n = 5$):
- Lượt `i = 0`: `j` chạy `1, 2, 3, 4` → **4** phép so sánh.
- Lượt `i = 1`: `j` chạy `2, 3, 4` → **3** phép so sánh.
- Lượt `i = 2`: `j` chạy `3, 4` → **2** phép so sánh.
- Lượt `i = 3`: `j` chạy `4` → **1** phép so sánh.

-> Tổng số phép so sánh thật là `4 + 3 + 2 + 1 = 10` ($= \frac{n(n-1)}{2}$), không phải `4`.

## 3. Bubble trên list gần xếp xong

Chạy tay trên `[12, 25, 18, 31, 40]`:
- **Lượt `i = 0`** (`j = 0..3`):
  - `(12, 25)`: không đổi
  - `(25, 18)`: **đổi chỗ** → `[12, 18, 25, 31, 40]`, `swapped = True`
  - `(25, 31)`: không đổi
  - `(31, 40)`: không đổi
  → 4 phép so sánh, 1 lần đổi chỗ.
- **Lượt `i = 1`** (`j = 0..2`):
  - `(12, 18)`, `(18, 25)`, `(25, 31)`: không cặp nào đổi chỗ → `swapped = False` → `break`.
  → 3 phép so sánh, 0 lần đổi chỗ.

-> Số phép so sánh thật: **`4 + 3 = 7`**; mã cũ chỉ báo **`1`** (số lần đổi chỗ).

## 4. Insertion trên list gần xếp xong

Chạy tay trên `[12, 25, 18, 31, 40]`:
- **`i = 1` (`key = 25`)**: so `12 > 25` (`False`) → vòng dừng vì **gặp phần tử `<= key`** (1 lần so, 0 lần dịch).
- **`i = 2` (`key = 18`)**: so `25 > 18` (`True`, dịch `25`); so `12 > 18` (`False`) → vòng dừng vì **gặp phần tử `<= key`** (2 lần so, 1 lần dịch).
- **`i = 3` (`key = 31`)**: so `25 > 31` (`False`) → vòng dừng vì **gặp phần tử `<= key`** (1 lần so, 0 lần dịch).
- **`i = 4` (`key = 40`)**: so `31 > 40` (`False`) → vòng dừng vì **gặp phần tử `<= key`** (1 lần so, 0 lần dịch).

-> Trong mã cũ, cả 4 lần so làm vòng dừng đều **không được đếm** nên chỉ báo **`1`** (số lần dịch) thay vì **`1 + 2 + 1 + 1 = 5`**.

## 5. Vì sao dòng xếp ngược trùng số đúng

Với list xếp ngược hoàn toàn `[40, 31, 25, 18, 12]`:
- **Bubble sort**: mọi phép so sánh `a[j] > a[j + 1]` đều cho kết quả **`True`** và đều dẫn tới đổi chỗ → số lần đổi chỗ bằng đúng số phép so sánh ($\frac{n(n-1)}{2} = 10$).
- **Insertion sort**: ở mọi lượt `i`, `key` nhỏ hơn tất cả các phần tử đứng trước nên mọi phép so sánh `a[j] > key` đều **`True`** và vòng dịch chỉ dừng vì **`j < 0`** (không hề có lần so `False` nào bị bỏ sót) → số lần dịch bằng đúng số phép so sánh ($\frac{n(n-1)}{2} = 10$).

## 6. Bảng sau khi sửa và thuật toán nên dùng

| Dữ liệu | Selection | Bubble (có cờ) | Insertion | Thuật toán nên dùng |
|---|---|---|---|---|
| đã xếp | 10 | 4 | 4 | **Insertion** hoặc **Bubble có cờ** (đều O(n), $n - 1$ phép so sánh) |
| gần xếp xong | 10 | 7 | 5 | **Insertion sort** (ít so sánh nhất; chỉ cần dịch các phần tử lệch chỗ) |
| xáo trộn | 10 | 9 | 8 | **Insertion sort** (ít so sánh nhất trong ba thuật toán cơ bản với list nhỏ; nếu list lớn dùng thuật toán O(n log n) như Timsort/Merge sort) |
| xếp ngược | 10 | 10 | 10 | Cả ba đều O(n²) phép so sánh; nếu bắt buộc chọn trong 3 thuật toán này thì **Selection sort** ít thao tác đổi chỗ nhất (tối đa $n - 1$ lần swap), còn thực tế với dữ liệu lớn nên dùng `sorted()` O(n log n) |

## 7. Đếm thêm j >= 0

- Trong Insertion sort, mỗi lượt `i` vòng `while` kiểm tra `j >= 0` bằng đúng số phép so sánh dữ liệu `a[j] > key` (khi dừng do `a[j] <= key`), hoặc nhiều hơn đúng **1 lần** (khi dừng do `j == -1`). Do đó tổng số lần kiểm tra tăng thêm tối đa $n - 1$ (hoặc nhân đôi hệ số hằng từ $c$ lên $\le 2c$).
- **Kết luận "gấp đôi $n$ thì số đếm gấp bao nhiêu lần" không đổi**:
  - Với list đã xếp (O(n)): gấp đôi $n$ → số đếm tăng khoảng **2 lần**.
  - Với list xếp ngược / xáo trộn (O(n²)): gấp đôi $n$ → số đếm tăng khoảng **4 lần**.
  Vì hệ số hằng không làm thay đổi bậc tăng trưởng Big-O.

## 8. Bộ dữ liệu thử

| Dữ liệu | Selection | Bubble | Insertion |
|---|---|---|---|
| `[]` (list rỗng) | `0` | `0` | `0` |
| `[7]` (một phần tử) | `0` | `0` | `0` |
| `list(range(100))` (100 phần tử đã xếp) | `4950` | `99` | `99` |
| `list(range(100, 0, -1))` (100 phần tử xếp ngược) | `4950` | `4950` | `4950` |
