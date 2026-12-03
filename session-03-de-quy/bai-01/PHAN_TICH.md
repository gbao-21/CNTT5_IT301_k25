# Phân tích lỗi: điểm thưởng chuỗi ngày điểm danh

## 1. Ba câu hỏi kiểm tra cho streak_points (mã hiện tại)

| Câu hỏi | Trả lời | Đúng / Sai | Dòng lệnh |
|---|---|---|---|
| 1. Cơ sở trả đúng chưa? | Khi `n == 1` hàm trả về `0` (đúng phải là `100` điểm), đồng thời bỏ sót đầu vào hợp lệ nhỏ nhất là `n = 0`. | Sai | Dòng 7–8 (`if n == 1: return 0`) |
| 2. Phần ghép đúng chưa? | Hàm cộng thêm `n` thay vì cộng `100 * n` (ngày thứ `k` được `100 × k` điểm). | Sai | Dòng 9 (`return streak_points(n - 1) + n`) |
| 3. Có tiến về cơ sở không? | Với `n >= 1`, `n - 1` giảm dần về `1`; nhưng với đầu vào hợp lệ `n = 0`, `n - 1` giảm thành `-1, -2, -3, ...` đi ra xa `1` và không bao giờ gặp cơ sở `n == 1`. | Sai (với `n = 0`) | Dòng 7, dòng 9 (`if n == 1`, `streak_points(n - 1)`) |

## 2. Chạy tay streak_points(3)

| Lời gọi | Gọi tiếp | Giá trị trả về |
|---|---|---|
| `streak_points(3)` | `streak_points(2) + 3` | `2 + 3 = 5` |
| `streak_points(2)` | `streak_points(1) + 2` | `0 + 2 = 2` |
| `streak_points(1)` | *(gặp trường hợp cơ sở `n == 1`)* | `0` |

**Vì sao ra 5?**
Vì `streak_points(1)` trả về `0` (mất điểm ngày 1) và mỗi bước chỉ cộng `+ n` (thiếu hệ số `100`), nên `streak_points(3)` tính thành `0 + 2 + 3 = 5` thay vì `100 + 200 + 300 = 600`. (Tương tự, `streak_points(7)` tính thành `0 + 2 + 3 + 4 + 5 + 6 + 7 = 27` thay vì `2800`.)

## 3. streak_points(0) và cách sửa trường hợp cơ sở

- Khi gọi `streak_points(0)`, điều kiện `n == 1` sai nên hàm gọi tiếp `streak_points(-1)`, rồi `streak_points(-2)`, `streak_points(-3)`, ...
- **Vì sao không bao giờ gặp trường hợp cơ sở?** Vì trường hợp cơ sở hiện tại chỉ kiểm tra `n == 1`, bỏ sót đầu vào hợp lệ nhỏ nhất `n = 0`. Khi `n = 0`, mỗi lần gọi `n - 1` càng âm dần nên không bao giờ bằng `1`, dẫn tới đệ quy vô hạn và Python ném `RecursionError`.
- **Cách sửa trường hợp cơ sở**: đổi thành `if n <= 0: return 0` (bao phủ đầu vào hợp lệ nhỏ nhất `n = 0` trả về `0`, đồng thời `n = 1` sẽ đi qua phần ghép thành `streak_points(0) + 100 * 1 = 100`).

## 4. Phần ghép đúng

- Phần ghép hiện tại `+ n` sai với quy định điểm ở chỗ ngày thứ `k` được thưởng `100 × k` điểm, không phải `k` điểm (thiếu hệ số nhân `100`).
- **Viết lại phần ghép**:

```python
return streak_points(n - 1) + 100 * n
```

## 5. Ba câu hỏi kiểm tra cho count_digits

1. **Cơ sở trả đúng chưa?** **Sai** (dòng 14–15: `if n < 10: return 0`). Một số nguyên dương nhỏ hơn 10 (từ `1` đến `9`) có **1 chữ số**, không phải `0` chữ số. Do trả về `0` ở trường hợp cơ sở nên mọi kết quả đều bị thiếu 1.
2. **Phần ghép đúng chưa?** **Đúng** (dòng 16: `return 1 + count_digits(n // 10)`). Bỏ chữ số cuối bằng `n // 10` rồi cộng thêm `1` cho chữ số vừa bỏ.
3. **Có tiến về cơ sở không?** **Đúng**. Với mọi số nguyên dương `n >= 10`, phép chia nguyên `n // 10` giảm chặt `n` ít nhất 10 lần sau mỗi bước và chắc chắn đạt `n < 10` sau hữu hạn bước.

-> Số có một chữ số phải trả về **`1`** (`if n < 10: return 1`).

## 6. Số lần gọi đệ quy và Big-O

- Với chuỗi `n` ngày, `streak_points(n)` thực hiện **`n` lần gọi đệ quy** (gọi từ `n - 1` giảm dần về `0`; tổng cộng `n + 1` lời gọi hàm tính cả lời gọi ban đầu `streak_points(n)`).
- Mỗi lời gọi chỉ thực hiện phép so sánh, nhân và cộng trong thời gian O(1).
- **Big-O thời gian**: **O(n)** (tuyến tính theo số ngày `n`).

## 7. Bộ dữ liệu thử

| Hàm | Đầu vào | Kết quả mong đợi | Kết quả sau khi sửa |
|---|---|---|---|
| `streak_points` | `0` (đầu vào nhỏ nhất) | `0` | `0` |
| `streak_points` | `1` | `100` | `100` |
| `streak_points` | `7` | `2800` | `2800` |
| `count_digits` | `1` (đầu vào nhỏ nhất) | `1` | `1` |
| `count_digits` | `7` | `1` | `1` |
| `count_digits` | `1250000` | `7` | `7` |
