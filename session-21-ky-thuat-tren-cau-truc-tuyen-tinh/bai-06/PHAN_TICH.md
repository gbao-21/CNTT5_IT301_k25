# Phân tích lỗi: trung bình trượt lượt tìm kiếm

## 1. Chạy tay mã hiện tại (k = 3)

Với `counts = [40, 55, 70, 120, 90, 60, 30, 85]`, tổng cửa sổ đầu `total = 40 + 55 + 70 = 165`.

| i | counts[i] | total sau vòng | Tổng đúng của cửa sổ |
|---|---|---|---|
| 3 | 120 | 285 | 245 |
| 4 | 90 | 375 | 280 |
| 5 | 60 | 435 | 270 |
| 6 | 30 | 465 | 180 |
| 7 | 85 | 550 | 175 |

## 2. Lỗi làm tổng chỉ tăng

Sai ở dòng 6 (`total += counts[i]`): chỉ cộng phần tử mới đi vào mà **quên trừ phần tử cũ rời cửa sổ** `counts[i - k]` (thiếu bước trượt cửa sổ).
- Ví dụ ở `i = 3`: phải trừ `counts[0] = 40` (giờ 0 đã ra khỏi cửa sổ `[1, 2, 3]`).

## 3. Vì sao k = 8 vẫn đúng

Khi `k = 8 = len(counts)`, vòng `for i in range(8, 8)` không chạy lần nào nên dòng lỗi không được thực thi, hàm chỉ trả `[sum(counts[:8])]`. Điều này cho thấy cần kiểm thử cả trường hợp `k < n` để phát hiện lỗi trượt cửa sổ.

## 4. k lớn hơn số giờ

Với `k = 9 > 8`, `counts[:9]` vẫn lấy cả 8 phần tử nên mã cũ trả `[550]` rồi chia 9 ra `61.1`.
- Cần trả về `[]` (hiển thị `(không đủ dữ liệu)`) thay vì ném lỗi, vì dữ liệu ngắn hơn cửa sổ là tình huống hợp lệ bình thường.

## 5. k = 0

`ZeroDivisionError` xảy ra trong `moving_average` khi tính `total / k`.
- Nên kiểm tra `if k <= 0: raise ValueError("k phải lớn hơn 0")` ngay trong `window_sums` để chặn đầu vào sai từ gốc, kể cả khi có nơi khác gọi trực tiếp `window_sums`.

## 6. Chạy tay sau khi sửa (k = 3)

- Tổng 6 cửa sổ: `[165, 245, 280, 270, 180, 175]`
- Trung bình: `[55.0, 81.7, 93.3, 90.0, 60.0, 58.3]`
- Cửa sổ cao nhất là `93.3` (`280 / 3`), tương ứng 3 giờ có chỉ số `2, 3, 4` (`[70, 120, 90]`).

## 7. Số phép tính và độ phức tạp

Với `n = 200.000`, `k = 50.000` (có `150.001` cửa sổ):
- **Cộng lại từng cửa sổ**: khoảng `150.001 × 50.000 ≈ 7,5 tỷ` phép cộng → thời gian `O(n · k)`.
- **Cửa sổ trượt**: `50.000` phép cộng ban đầu + `150.000 × 2` (1 cộng, 1 trừ mỗi bước) ≈ `350.000` phép tính → thời gian `O(n)`, bộ nhớ phụ `O(n)` cho mảng kết quả.

## 8. Bộ dữ liệu thử

| Dữ liệu | Kết quả mong đợi | Kết quả sau khi sửa |
|---|---|---|
| `counts`, `k = 1` | `[40, 55, 70, 120, 90, 60, 30, 85]` | `[40, 55, 70, 120, 90, 60, 30, 85]` |
| `counts`, `k = 8` (`k = n`) | `[550]` | `[550]` |
| `counts`, `k = 9` (`k > n`) | `[]` | `[]` |
| `[]`, `k = 3` (rỗng) | `[]` | `[]` |
| `counts`, `k = 0` | `ValueError` | `ValueError` |
