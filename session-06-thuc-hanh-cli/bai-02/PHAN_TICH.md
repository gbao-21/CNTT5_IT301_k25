# Phân tích và thiết kế: sơ đồ ghế CGV

## 1. Input / Output

| Chức năng | Dữ liệu nhập (kiểu) | Kết quả in ra khi hợp lệ | Thông báo trong các bẫy |
|---|---|---|---|
| 1 | Không có | Sơ đồ ghế nhiều dòng (`render(hall)`) và `Còn trống <a>/<n> ghế` | Không có |
| 2 | `seat_text` (str, ví dụ `"a5"`, `"C5"`) | `Đã đặt ghế <GHẾ>.` | `Lỗi: Ghế không hợp lệ`, `Lỗi: Ghế ngoài phòng chiếu`, `Lỗi: Ghế <GHẾ> đã có người đặt` |
| 3 | `seat_text` (str) | `Đã hủy ghế <GHẾ>.` | `Lỗi: Ghế không hợp lệ`, `Lỗi: Ghế ngoài phòng chiếu`, `Lỗi: Ghế <GHẾ> chưa được đặt` |
| 4 | `k_text` (str -> int từ 1 đến 10) | `Gợi ý: <ghế đầu> đến <ghế cuối>` hoặc `Không còn đủ ghế liền nhau.` | `Lỗi: Số người phải là số nguyên từ 1 đến 10` |
| Menu | `choice` (str, `"1"`..`"5"`) | Gọi chức năng 1-4; chọn `5` in `Chúc quý khách xem phim vui vẻ!` và thoát | `Lựa chọn không hợp lệ, vui lòng nhập số từ 1 đến 5.` |

## 2. Luồng chương trình

1. Khởi tạo phòng mẫu 5×10 bằng `make_sample_hall()`.
2. Lặp vô hạn:
   - In menu chính (`show_menu()`), đọc lựa chọn `choice`.
   - `1`: in `render(hall)` và số ghế trống từ `free_count(hall)`.
   - `2`: đọc tên ghế, gọi `book(hall, seat_text)` trong `try/except ValueError` (phân tích tên ghế qua `parse_seat`, kiểm tra trùng rồi đánh dấu `"X"`).
   - `3`: đọc tên ghế, gọi `cancel(hall, seat_text)` trong `try/except ValueError` (kiểm tra đang đặt rồi đổi lại `"."`).
   - `4`: đọc số người `k`, kiểm tra nguyên trong `1..10`, gọi `find_block(hall, k)` duyệt một lượt mỗi hàng từ A trở đi để tìm khối `k` ghế trống liền nhau đầu tiên.
   - `5`: in `Chúc quý khách xem phim vui vẻ!` và `break`.
   - Khác: in `Lựa chọn không hợp lệ, vui lòng nhập số từ 1 đến 5.`

## 3. Sơ đồ tham chiếu; kiểm chứng bằng is

**Cách sai: `bad = [["."] * 3] * 2`**

```plaintext
bad ──► [ ref0, ref1 ]
            │     │
            ▼     ▼
          [".", ".", "."]   (CẢ HAI HÀNG TRỎ CÙNG 1 LIST)
```

Khi đặt `bad[0][1] = "X"`, cả `bad[0]` và `bad[1]` cùng đổi thành `[".", "X", "."]`.
Kiểm chứng: `bad[0] is bad[1]` trả về **`True`**.

**Cách đúng (list comprehension): `good = [["."] * 3 for _ in range(2)]`**

```plaintext
good ──► [ ref0,            ref1 ]
            │                 │
            ▼                 ▼
       [".", ".", "."]   [".", ".", "."]   (MỖI HÀNG LÀ 1 LIST RIÊNG)
```

Khi đặt `good[0][1] = "X"`, chỉ `good[0]` đổi, còn `good[1]` vẫn nguyên `[".", ".", "."]`.
Kiểm chứng: `good[0] is good[1]` trả về **`False`**.

## 4. Công thức chỉ số và Big-O

**Công thức đổi tên ghế (ví dụ `C5`) sang chỉ số mảng 0-based:**
- Chỉ số hàng: `row = ord(ký_tự_đầu) - ord("A")` -> với `'C'`: `ord('C') - ord('A') = 67 - 65 = 2`.
- Chỉ số cột: `col = int(phần_số) - 1` -> với `'5'`: `5 - 1 = 4`.
- Vậy `C5` tương ứng `hall[2][4]`.

| Thao tác | Big-O theo R, C | Lý do |
|---|---|---|
| Đặt ghế (`book`) / Hủy ghế (`cancel`) | **O(1)** | Đổi tên ghế sang `(row, col)` mất O(1) rồi truy cập trực tiếp `hall[row][col]` theo chỉ số mảng mất O(1). |
| Đếm ghế trống (`free_count`) | **O(R × C)** | Phải duyệt qua toàn bộ `R` hàng, mỗi hàng `C` ghế để đếm số ô `"."`. |
| Tìm khối `k` ghế liền nhau (`find_block`) | **O(R × C)** | Duyệt từng hàng một lượt duy nhất (dùng biến đếm chuỗi trống liên tiếp `streak`, không xét lại từng cửa sổ con), xấu nhất thăm hết `R × C` ghế. |
