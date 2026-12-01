# Phân tích và thiết kế: ước lượng thời gian chạy báo cáo đêm

## 1. Input / Output

| Hàm | Đầu vào (kiểu dữ liệu) | Trả về khi hợp lệ | Trả về trong các bẫy |
|---|---|---|---|
| `normalize(complexity)` | Chuỗi | Một trong 5 độ phức tạp chuẩn | `None` nếu không hỗ trợ |
| `estimate_steps(complexity, n)` | Chuỗi độ phức tạp, n nguyên | Số bước nguyên ít nhất 1 | `None` nếu độ phức tạp sai hoặc n <= 0 |
| `growth_ratio(complexity, n1, n2)` | Chuỗi, n1, n2 | Tỉ lệ làm tròn 1 chữ số | `None` nếu một ước lượng không hợp lệ |
| `fits_window(complexity, n, steps_per_second, seconds)` | Chuỗi, n, tốc độ, thời gian | Thông báo kịp hoặc không kịp | Thông báo dữ liệu <= 0 hoặc độ phức tạp không hỗ trợ |

## 2. Các bước chuẩn hóa

| Cách viết | Sau bước chuẩn hóa | Kết quả |
|---|---|---|
| `" o(log N) "` | Bỏ khoảng trắng; đổi o->O, N->n | `O(log n)` |
| `"O( n log n )"` | Bỏ khoảng trắng; nhận dạng `nlogn` | `O(n log n)` |
| `"O(n²)"` | Đổi `²` thành `^2` | `O(n^2)` |

## 3. Mã giả của estimate_steps

```text
nếu n <= 0: trả None
chuẩn hóa complexity
O(1): bước = 1
O(log n): bước = halvings(n)
O(n): bước = n
O(n log n): bước = n * halvings(n)
O(n^2): bước = n * n
khác: trả None
trả max(1, bước)
```
Tái dùng `halvings` để cùng cách tính số lần chia đôi cho cả log và n log n, thay vì dùng số thực hay `math.log`.

## 4. growth_ratio của O(n) và O(log n)

Với O(n), bước tỷ lệ đúng bằng n2/n1. Với O(log n), n2/n1 là 10 nhưng số lần chia đôi chỉ tăng thêm khoảng log2(10), vì vậy tỉ lệ gần 1, cụ thể từ 1000 đến 10000 xấp xỉ 1.4.

## 5. Độ phức tạp

| Hàm | Thời gian | Lý do |
|---|---|---|
| `halvings` | O(log n) | Chia n cho 2 ở mỗi lượt |
| `estimate_steps` | O(log n) | O(n²) và các trường hợp còn lại tính hằng hoặc n; chỉ O(log n) bị lặp khi gọi `halvings` |

Ước lượng O(n²) với n = 2.000.000 chỉ nhân hai số nguyên, nên chạy tức thì; kết quả là 4.000.000.000.000 bước.
