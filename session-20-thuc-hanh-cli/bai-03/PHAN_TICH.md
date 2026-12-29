# Phân tích và thiết kế: lọc sản phẩm theo giá Nguyễn Kim

## 1. Input / Output

| Chức năng | Dữ liệu nhập (kiểu) | Kết quả in ra khi hợp lệ | Thông báo trong các bẫy |
|---|---|---|---|
| 1 | Không có | Từng dòng `<stt>. <mã> \| <tên> \| <giá>` và `Có <n> sản phẩm` | Danh mục rỗng: `Có 0 sản phẩm` |
| 2 (menu phụ) | `sub_choice` (`"1"`..`"4"`); giá nhập (`str -> int 0..200.000.000`) | Danh sách sản phẩm thỏa điều kiện và `Có <k> sản phẩm` | `Lỗi: Lựa chọn lọc phải từ 1 đến 4`, `Lỗi: Giá phải là số nguyên từ 0 đến 200000000`, `Lỗi: Khoảng giá không hợp lệ: <từ> - <đến>` |
| 3 | `budget` (`str -> int 0..200.000.000`) | `Vừa túi tiền nhất: ...` và `Rẻ nhất vượt ngân sách: ...` | Không có một phía hoặc cả hai phía in `không có`; giá sai báo `Lỗi: Giá phải là số nguyên từ 0 đến 200000000` |
| 4 | `price_text`, `code` (`NK` + 4 chữ số), `name` (1..40 ký tự) | `Đã thêm <MÃ> ở vị trí <i>` (từ 1) | `Lỗi: Giá phải là số nguyên từ 0 đến 200000000`, `Lỗi: Mã sản phẩm phải có dạng NK và 4 chữ số`, `Lỗi: Mã sản phẩm đã có: <MÃ>`, `Lỗi: Tên sản phẩm phải có từ 1 đến 40 ký tự` |
| Menu chính | `choice` (`"1"`..`"5"`) | Điều hướng chức năng 1-4; chọn `5` in `Danh mục có <n> sản phẩm. Tạm biệt!` và thoát | `Lựa chọn không hợp lệ, vui lòng nhập số từ 1 đến 5.` |

## 2. Luồng chương trình và menu phụ

1. Khởi tạo danh mục mẫu 8 sản phẩm bằng `make_catalog()` và tập mã `codes = {item[1] for item in catalog}`.
2. Lặp vô hạn (bọc trong `try/except ValueError` để in `Lỗi: <thông báo>`):
   - In menu chính (`show_menu()`), đọc lựa chọn `choice`.
   - `1`: in danh mục bằng `show_rows(catalog)`.
   - `2`: gọi `filter_menu(catalog)` in menu phụ 4 mục (`1` trong khoảng `[low, high]`, `2` dưới `price`, `3` từ `price` trở lên, `4` quay lại; mục khác báo `ValueError`).
   - `3`: đọc ngân sách qua `check_price`, gọi `suggest(catalog, budget)` in hai dòng gợi ý (không có thì `không có`).
   - `4`: đọc giá, mã, tên; gọi `add_product(catalog, codes, price_text, code, name)` chèn đúng chỗ theo `(giá, mã)` và cập nhật `codes`.
   - `5`: in `Danh mục có {len(catalog)} sản phẩm. Tạm biệt!` và `break`.
   - Khác: in thông báo lựa chọn menu chính không hợp lệ.

## 3. Mốc tìm cho bisect; bảng vị trí trên dữ liệu mẫu

- **Vì sao bộ `(giá,)` đứng trước mọi sản phẩm cùng giá?**
  Trong Python, khi so sánh hai tuple khác độ dài mà phần đầu bằng nhau (`(3990000,)` và `(3990000, "NK1002", "...")`), **tuple ngắn hơn luôn nhỏ hơn** (`(3990000,) < (3990000, "NK1002", ...)`). Do đó `bisect_left(catalog, (p,))` luôn trả về **chỉ số của sản phẩm đầu tiên có giá `>= p`**!
- **Mốc tìm của mỗi truy vấn:**
  - `in_range(catalog, low, high)`: `left = bisect_left(catalog, (low,))`, `right = bisect_left(catalog, (high + 1,))`, trả `catalog[left:right]`.
  - `below(catalog, price)`: `right = bisect_left(catalog, (price,))`, trả `catalog[:right]`.
  - `at_least(catalog, price)`: `left = bisect_left(catalog, (price,))`, trả `catalog[left:]`.
  - `suggest(catalog, budget)`: `idx = bisect_left(catalog, (budget + 1,))` → vừa túi tiền nhất là `catalog[idx - 1]` (nếu `idx > 0`), rẻ nhất vượt ngân sách là `catalog[idx]` (nếu `idx < len(catalog)`).

**Bảng vị trí trên 8 sản phẩm mẫu** (`0: 2.49M, 1: 3.99M NK1002, 2: 3.99M NK1005, 3: 6.49M, 4: 8.99M NK1004, 5: 8.99M NK1008, 6: 12.99M, 7: 24.99M`):

| Mốc `p` | `bisect_left(catalog, (p,))` | `bisect_left(catalog, (p + 1,))` | Ý nghĩa |
|---|---|---|---|
| `3.990.000` | `1` (đầu nhóm `3.99M` — `NK1002`) | `3` (sau nhóm `3.99M` — `NK1001`) | Nhóm đúng 3,99 triệu nằm ở `catalog[1:3]` |
| `4.000.000` | `3` (`NK1001` 6,49M) | `3` (`NK1001` 6,49M) | Không có sản phẩm đúng 4 triệu |
| `8.990.000` | `4` (đầu nhóm `8.99M` — `NK1004`) | `6` (sau nhóm `8.99M` — `NK1003`) | Nhóm đúng 8,99 triệu nằm ở `catalog[4:6]` |
| `9.000.000` | `6` (`NK1003` 12,99M) | `6` (`NK1003` 12,99M) | Sản phẩm đầu tiên `> 9 triệu` ở chỉ số 6 |

## 4. Mốc "giá đến + 1"

- Vì mọi giá đều là số nguyên, điều kiện `giá <= high` tương đương chặt với `giá < high + 1`. Do đó mốc `bisect_left(catalog, (high + 1,))` đứng ngay **sau toàn bộ** các sản phẩm có `giá == high` và đúng bằng chỉ số đầu tiên có `giá > high`.
- **Vì sao `bisect_right(catalog, (high,))` bị sai?**
  Vì `(high,) < (high, "NK1004", "...")` (tuple 1 phần tử luôn **nhỏ hơn chặt** tuple 3 phần tử cùng giá), nên `bisect_right(catalog, (high,))` vẫn chèn **trước** tất cả sản phẩm có giá bằng `high` (cho kết quả y hệt `bisect_left(catalog, (high,))`, ví dụ trả `4` thay vì `6` với `high = 8.990.000`) → làm **mất hết các sản phẩm có giá đúng bằng `high`**!

## 5. Big-O

Gọi $n$ là số sản phẩm trong danh mục và $k$ là số sản phẩm khớp kết quả lọc:
- **`suggest(catalog, budget)`**: **O(log n)** thời gian, **O(1)** bộ nhớ phụ (chỉ 1 lần `bisect_left` và truy cập trực tiếp `idx - 1`, `idx`).
- **`in_range`, `below`, `at_least`**: tìm 1 hoặc 2 mốc bằng `bisect_left` tốn **O(log n)**, cắt lát sao chép $k$ phần tử trả list mới tốn **O(k)** → tổng **O(log n + k)** (khi $k$ nhỏ rất nhanh, kể cả với $n = 100{,}000$).
- **`add_product(catalog, codes, ...)`**: kiểm tra trùng trong `set codes` tốn **O(1)**, tìm vị trí chèn bằng `bisect_left` tốn **O(log n)**, nhưng `catalog.insert(pos, item)` dồn các phần tử phía sau trên Python `list` tốn **O(n)** → tổng **O(n)**.
