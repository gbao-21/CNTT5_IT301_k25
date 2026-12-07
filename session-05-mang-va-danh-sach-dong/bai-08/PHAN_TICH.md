# Phân tích lỗi: ước lượng chi phí thao tác

## 1. Các tham chiếu phải dịch

Xét list 6 phần tử `["A", "B", "C", "D", "E", "F"]` ($n = 6$):

| Thao tác | Tham chiếu phải dịch | Số lượng | Mã hiện tại |
|---|---|---|---|
| `pop(0)` | `B, C, D, E, F` dồn sang trái 1 ô (về chỉ số 0..4) | `5` ($n - 0 - 1$) | `6` (sai, dùng $n - i$) |
| `pop(5)` | Không có phần tử nào sau chỉ số 5 -> không dịch | `0` ($n - 5 - 1$) | `1` (sai, dùng $n - i$) |
| `insert(0, x)` | `A, B, C, D, E, F` dồn sang phải 1 ô (về chỉ số 1..6) | `6` ($n - 0$) | `5` (sai, dùng $n - i - 1$) |
| `insert(6, x)` | Chèn vào cuối, giữ nguyên 6 phần tử đầu -> không dịch | `0` ($n - 6$) | `-1` (sai, dùng $n - i - 1$) |

**So sánh với công thức trong mã hiện tại**: mã hiện tại bị **đảo nhầm hai công thức** giữa `pop` và `insert` (`pop` phải là `n - i - 1` nhưng lại viết `n - i`; `insert` phải là `n - i` nhưng lại viết `n - i - 1`).

## 2. pop(-1)

- **Mã hiện tại tính thế nào**: không đổi chỉ số âm `-1` sang chỉ số dương trước khi áp công thức, lại dùng công thức sai `n - i`, nên với $n = 6, i = -1$ nó tính `6 - (-1) = 7` (báo lấy phần tử cuối còn phải dịch nhiều hơn tổng số phần tử!).
- **Đổi chỉ số trước khi áp công thức**: chỉ số âm `i` phải đổi thành `i + n`. Với $n = 6$, `i = -1` đổi thành `i = -1 + 6 = 5` (phần tử cuối). Khi áp công thức đúng `n - i - 1 = 6 - 5 - 1 = 0` tham chiếu phải dịch.

## 3. insert(99, x)

- **Vì sao ra số âm**: sau khi kẹp `i = 99` về `i = n = 6`, mã hiện tại dùng công thức sai `n - i - 1 = 6 - 6 - 1 = -1` (thiếu 1 do nhầm công thức với `pop`). Ngoài ra mã hiện tại cũng quên xử lý chỉ số âm và quên kẹp cận dưới về `0` khi `i + n < 0` (ví dụ `insert(-99, x)`).
- **Kẹp chỉ số rồi áp công thức đúng**: đổi âm (`if i < 0: i += n`), kẹp vào đoạn `[0, n]` (`i = 6`), rồi áp công thức `n - i = 6 - 6 = 0` tham chiếu phải dịch.

## 4. queue_cost: vì sao gấp đôi; công thức đóng

- **Vì sao mã hiện tại lớn gần gấp đôi kết quả đúng**:
  1. Mã cũ viết `k * shift_cost("pop", n, 0)` — giả định độ dài hàng luôn giữ nguyên bằng `n` ở mọi lượt phục vụ, trong khi thực tế sau mỗi lần `pop(0)` hàng ngắn đi 1 người (lượt thứ $t$ chỉ dịch $n - t - 1$ tham chiếu, giảm dần về `0`).
  2. Cộng thêm lỗi `shift_cost("pop", n, 0)` trả về `n` thay vì `n - 1`, nên với $k = n$ mã cũ tính $n \times n = n^2$ (với $n = 200{,}000$ ra $40{,}000{,}000{,}000$), gấp hơn 2 lần tổng thực tế $\frac{n(n - 1)}{2} = 19{,}999{,}900{,}000$.
  3. Ngoài ra khi $k > n$, chỉ có thể phục vụ tối đa $n$ người (`served = min(n, k)`), nhưng mã cũ vẫn nhân với `k`.
- **Công thức đóng**:
  - Tổng quát cho $m = \min(n, k)$ người được phục vụ:
    $$\sum_{t=0}^{m-1} (n - t - 1) = \frac{m(2n - m - 1)}{2}$$
  - Khi $k = n$ (phục vụ hết hàng):
    $$(n - 1) + (n - 2) + \dots + 1 + 0 = \frac{n(n - 1)}{2}$$

## 5. Hàng 200.000 người: pop(0) và đảo một lần rồi pop()

| Cách phục vụ hết 200.000 người | Chi phí ước lượng | Big-O |
|---|---|---|
| Phục vụ liên tiếp bằng `pop(0)` | $\frac{200{,}000 \times 199{,}999}{2} = 19{,}999{,}900{,}000$ lần dịch tham chiếu (~20 tỷ) | **O(n²)** |
| Đảo list một lần (`reverse()`, hoán đổi $n/2 = 100{,}000$ cặp = $200{,}000$ lần ghi tham chiếu) rồi phục vụ bằng `pop()` (0 lần dịch mỗi lượt) | `0` lần dịch khi `pop()` + `200.000` lần ghi khi đảo (~100.000 lần hoán đổi) | **O(n)** |

-> Đảo hàng một lần rồi `pop()` ở cuối giảm tổng công việc từ ~20 tỷ thao tác xuống ~200 nghìn thao tác (nhanh hơn khoảng **100.000 lần** với $n = 200{,}000$).

## 6. Bộ dữ liệu thử

| Dữ liệu | Kết quả mong đợi | Sau khi sửa |
|---|---|---|
| List rỗng: `shift_cost("pop", 0, 0)`, `queue_cost(0, 3)` | `ValueError("chỉ số không hợp lệ")`, `0` | `ValueError("chỉ số không hợp lệ")`, `0` |
| Chỉ số `-n`: `shift_cost("pop", 6, -6)` | `5` | `5` |
| `insert` với chỉ số rất âm: `shift_cost("insert", 6, -99)` | `6` | `6` |
| `k` lớn hơn `n`: `queue_cost(5, 9)` | `10` (`4 + 3 + 2 + 1 + 0`) | `10` |
