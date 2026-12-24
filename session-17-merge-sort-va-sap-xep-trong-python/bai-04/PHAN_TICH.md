# Phân tích lỗi: hai nút sắp xếp chuyến

## 1. by_price hiện tại: khóa và kết quả

Danh sách mở bán ban đầu: `FT105`, `FT103`, `FT102`, `FT108`, `FT101`, `FT110`.
`by_price` hiện tại chỉ lấy khóa `t[2]` (giá):

| Chuyến | Khóa (`t[2]`) | Vị trí trong kết quả (mã cũ) |
|---|---|---|
| `FT105` (13:00, 290) | `290` | 4 |
| `FT103` (09:15, 250) | `250` | 1 |
| `FT102` (07:00, 310) | `310` | 6 |
| `FT108` (06:30, 290) | `290` | 5 |
| `FT101` (05:30, 250) | `250` | 2 |
| `FT110` (10:00, 275) | `275` | 3 |

Kết quả mã cũ: `FT103, FT101, FT110, FT105, FT108, FT102`.
- **Vì sao `FT103` (09:15) đứng trước `FT101` (05:30)?** Vì cả hai có cùng khóa `250`, và thuật toán sắp xếp của Python (Timsort) có **tính ổn định**: khi hai phần tử có khóa bằng nhau, nó giữ nguyên thứ tự xuất hiện trong list đầu vào. Do list đầu vào xếp theo **thứ tự mở bán** (`FT103` mở bán trước `FT101`, tương tự `FT105` trước `FT108`), nên `FT103` bị giữ trước `FT101` thay vì xếp theo giờ khởi hành.

## 2. Lỗi làm mất thứ tự mở bán

- Dòng 3 viết **`trips.sort(key=lambda t: t[2])`** — phương thức `.sort()` sắp xếp **tại chỗ** (in-place), thay đổi trực tiếp list `trips` truyền vào.
- Sau đó dòng 4 `return trips` trả về chính tham chiếu tới list `trips` vừa bị sửa đó, nên dòng in đầu vẫn thấy list đã xếp, nhưng khi dòng cuối in lại `codes(trips)` thì thứ tự mở bán gốc đã bị ghi đè mất hoàn toàn.

## 3. Nếu viết return trips.sort(...)

- Phương thức `list.sort()` luôn trả về **`None`** (không trả về list).
- Do đó `by_price(trips)` sẽ trả về `None`, và dòng in đầu `codes(by_price(trips))` chạy `for t in None` sẽ lập tức báo lỗi **`TypeError: 'NoneType' object is not iterable`**.

## 4. by_rating hiện tại: khóa và kết quả

`by_rating` hiện tại dùng `key=lambda t: (t[3], t[2]), reverse=True`:

| Chuyến | Khóa `(điểm, giá)` | Vị trí sau khi xếp đảo `reverse=True` |
|---|---|---|
| `FT108` | `(4.9, 290)` | 1 |
| `FT102` | `(4.8, 310)` | 2 *(sai — đắt hơn FT101)* |
| `FT101` | `(4.8, 250)` | 3 |
| `FT105` | `(4.6, 290)` | 4 *(sai — đắt nhất nhóm 4.6)* |
| `FT110` | `(4.6, 275)` | 5 |
| `FT103` | `(4.6, 250)` | 6 *(sai — rẻ nhất nhóm 4.6 lại xuống cuối)* |

Kết quả mã cũ: `FT108, FT102, FT101, FT105, FT110, FT103`.
- **Các nhóm bằng điểm bị sai**: cả nhóm **4.8 điểm** (`FT102` 310k đứng trước `FT101` 250k) và nhóm **4.6 điểm** (`FT105` 290k → `FT110` 275k → `FT103` 250k) đều bị xếp **giá giảm dần** thay vì giá tăng dần, vì `reverse=True` đảo ngược **cả hai phần tử của tuple**.

## 5. Khóa đúng cho hai hàm

- **`by_price(trips)`**: `return sorted(trips, key=lambda t: (t[2], t[1]))`
  - Giá `t[2]` tăng dần, cùng giá thì giờ khởi hành `t[1]` (`"HH:MM"`) tăng dần (sớm trước). Dùng `sorted()` để trả về list mới, giữ nguyên `trips`.
- **`by_rating(trips)`**: `return sorted(trips, key=lambda t: (-t[3], t[2]))`
  - Điểm đánh giá cần giảm dần nên **đổi dấu thành `-t[3]`** (`-4.9 < -4.8 < -4.6`), còn giá `t[2]` giữ nguyên để tăng dần (`250 < 275 < 290`). Nhờ đổi dấu cột cần giảm, toàn bộ tuple được so sánh tăng dần nên **không cần `reverse=True`**.

## 6. by_rating bằng hai lượt

Nhờ tính ổn định của `sorted()`, có thể xếp **tiêu chí phụ trước (giá tăng dần), tiêu chí chính sau (điểm giảm dần)**:

```python
def by_rating_two_pass(trips):
    step1 = sorted(trips, key=lambda t: t[2])               # tiêu chí phụ: giá tăng dần
    return sorted(step1, key=lambda t: t[3], reverse=True)  # tiêu chí chính: điểm giảm dần (giữ nguyên thứ tự giá khi cùng điểm)
```

Chạy thử trên 6 chuyến mẫu:
- Sau `step1` (giá tăng): `FT103(250,4.6), FT101(250,4.8), FT110(275,4.6), FT105(290,4.6), FT108(290,4.9), FT102(310,4.8)`.
- Sau lượt 2 (điểm giảm, ổn định): `FT108, FT101, FT102, FT103, FT110, FT105` — **khớp 100%** với cách dùng khóa tuple `(-t[3], t[2])`, nhưng tốn 2 lần gọi `sorted` thay vì 1 lần.

## 7. Độ phức tạp

`sorted()` trong Python dùng thuật toán **Timsort**:
- **Thời gian**: xấu nhất và trung bình **O(n log n)** (tốt nhất **O(n)** khi dữ liệu đã hoặc gần xếp sẵn).
- **Bộ nhớ phụ**: **O(n)** (lưu danh sách kết quả mới dài $n$ và mảng tạm tối đa $n/2$ phần tử trong quá trình trộn).

## 8. Bộ dữ liệu thử

| Dữ liệu | Kết quả mong đợi | Kết quả sau khi sửa |
|---|---|---|
| List rỗng `[]` (`by_price`, `by_rating`) | `[]`, `[]` | `[]`, `[]` |
| Một chuyến `[("FT105", "13:00", 290, 4.6)]` | `[("FT105", "13:00", 290, 4.6)]` | `[("FT105", "13:00", 290, 4.6)]` |
| Ba chuyến cùng giá khác giờ: `("A","10:00",250,4.5)`, `("B","06:00",250,4.5)`, `("C","08:30",250,4.5)` (`by_price`) | `["B", "C", "A"]` | `["B", "C", "A"]` |
| Ba chuyến cùng điểm khác giá: `("A","10:00",290,4.6)`, `("B","06:00",250,4.6)`, `("C","08:30",275,4.6)` (`by_rating`) | `["B", "C", "A"]` | `["B", "C", "A"]` |
