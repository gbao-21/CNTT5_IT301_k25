# Phân tích lỗi: ô "Chuyến rẻ nhất"

## 1. Cây chia và các lần trộn của mã hiện tại

Danh sách đầu vào (theo giờ): `[FT101(250), FT108(290), FT102(310), FT103(250), FT110(275), FT105(290)]`.

```plaintext
Chia:
                 [FT101(250), FT108(290), FT102(310), FT103(250), FT110(275), FT105(290)]
                                    /                                \
              [FT101(250), FT108(290), FT102(310)]        [FT103(250), FT110(275), FT105(290)]
                     /                    \                      /                    \
             [FT101(250)]        [FT108(290), FT102(310)]  [FT103(250)]      [FT110(275), FT105(290)]
                                     /          \                                /          \
                               [FT108(290)] [FT102(310)]                   [FT110(275)] [FT105(290)]
```

Các lần trộn của **mã hiện tại** (dùng `<`):
1. Trộn `[FT108(290)]` và `[FT102(310)]` → `[FT108(290), FT102(310)]`.
2. Trộn `[FT101(250)]` và `[FT108(290), FT102(310)]` → **`left = [FT101(250), FT108(290), FT102(310)]`**.
3. Trộn `[FT110(275)]` và `[FT105(290)]` → `[FT110(275), FT105(290)]`.
4. Trộn `[FT103(250)]` và `[FT110(275), FT105(290)]` → **`right = [FT103(250), FT110(275), FT105(290)]`**.
5. **Trộn cuối cùng** giữa `left` và `right`:
   - So `FT101(250)` với `FT103(250)`: `250 < 250` là **`False`** → lấy bên phải `FT103` trước!
   - Tiếp theo lấy `FT101(250)`, `FT110(275)`.
   - So `FT108(290)` với `FT105(290)`: `290 < 290` là **`False`** → lấy bên phải `FT105` trước `FT108`!
   - Cuối cùng nối `FT102(310)`.
   - Kết quả trộn sai: `[FT103(250), FT101(250), FT110(275), FT105(290), FT108(290), FT102(310)]`.

## 2. Lần trộn đưa FT103 lên trước

- Xảy ra ở **lần trộn cuối cùng** (trộn nửa trái `left` với nửa phải `right`) ngay bước đầu tiên (`i = 0, j = 0`).
- Phép so sánh quyết định là **`if key(left[i]) < key(right[j]):`** tức `250 < 250` cho kết quả `False`, khiến hàm rẽ sang nhánh `else` và lấy `right[0]` (`FT103`, 09:15) đưa vào `result` trước `left[0]` (`FT101`, 05:30).

## 3. Tính ổn định và dấu so sánh

- **Tính ổn định (stability)**: một thuật toán sắp xếp được gọi là ổn định nếu hai phần tử có cùng khóa luôn **giữ nguyên thứ tự tương đối ban đầu** sau khi sắp xếp.
- Trong Merge sort, mọi phần tử ở mảng `left` đều đứng **trước** mọi phần tử ở mảng `right` trong mảng ban đầu. Do đó, tại bước so sánh hai đầu mảng trong vòng trộn (`while i < len(left) and j < len(right)`), khi `key(left[i]) == key(right[j])` ta **bắt buộc phải lấy phần tử bên `left` trước**.
- Dùng `<` khiến trường hợp bằng nhau rơi vào `else` (lấy `right` trước) làm **đảo ngược** thứ tự ban đầu. Đổi thành **`<=`** (`if key(left[i]) <= key(right[j]):`) sẽ khôi phục hoàn toàn tính ổn định.

## 4. Vì sao lỗi không lộ khi giá khác nhau

Khi mọi chuyến đều có giá khác nhau đôi một, phép so sánh `key(left[i]) == key(right[j])` **không bao giờ xảy ra**. Khi hai giá khác nhau, `<` và `<=` cho kết quả hoàn toàn giống hệt nhau nên lỗi mất tính ổn định bị che giấu.

## 5. Lát cắt với k âm và cách sửa

- Với `k = -1`: trong Python, lát cắt `ranked[:-1]` lấy **mọi phần tử từ đầu đến sát phần tử cuối cùng** (trên 6 chuyến sẽ lấy 5 chuyến: `['FT103', 'FT101', 'FT110', 'FT105', 'FT108']`), không phải list rỗng!
- Với `k = 0`: `ranked[:0]` trả về `[]` (đúng).
- **Cách sửa**: thêm kiểm tra ngay đầu hàm `cheapest(trips, k)`:
  ```python
  if k <= 0:
      return []
  ```
  (vừa trả ngay `[]` cho mọi `k <= 0`, vừa tránh gọi `merge_sort_by` tốn công vô ích).

## 6. Dùng sorted thay thế

- Nếu dùng `sorted(trips, key=lambda t: t[1])` thay cho `merge_sort_by`, kết quả **vẫn giữ đúng quy định** cùng giá thì chuyến sớm đứng trước.
- **Vì sao**: `sorted()` của Python dùng thuật toán **Timsort**, vốn được đảm bảo **ổn định**; mà `trips` đầu vào đã được xếp sẵn theo thứ tự giờ tăng dần, nên mọi chuyến cùng giá đều giữ nguyên thứ tự giờ sớm trước.

## 7. Độ phức tạp và ý tưởng khi k nhỏ

- **Độ phức tạp của `cheapest(trips, k)`**:
  - **Thời gian**: **O(n log n)** (do gọi `merge_sort_by` trên toàn bộ `n` chuyến; cắt `[:k]` chỉ tốn O(k)).
  - **Bộ nhớ phụ**: **O(n)** (các mảng con và mảng `result` trong Merge sort).
- **Ý tưởng khi $k$ rất nhỏ (ví dụ $k = 3$) và $n$ rất lớn**:
  - Không cần sắp xếp toàn bộ $n$ chuyến (O(n log n)). Có thể duyệt 1 lượt qua $n$ chuyến và duy trì một danh sách nhỏ (hoặc **max-heap**) chứa đúng $k$ chuyến rẻ nhất đã gặp — độ phức tạp giảm xuống **O(n log k)** (với $k = 3$ là **O(n)** và bộ nhớ phụ chỉ **O(k)**), tương tự `heapq.nsmallest(k, trips, key=...)`.

## 8. Bộ dữ liệu thử

| Dữ liệu | Kết quả mong đợi | Kết quả sau khi sửa |
|---|---|---|
| `k = 0`: `cheapest(TRIPS, 0)` | `[]` | `[]` |
| `k` lớn hơn số chuyến: `cheapest(TRIPS, 10)` | `['FT101', 'FT103', 'FT110', 'FT108', 'FT105', 'FT102']` (6 chuyến) | `['FT101', 'FT103', 'FT110', 'FT108', 'FT105', 'FT102']` |
| List rỗng: `cheapest([], 3)` | `[]` | `[]` |
| Ba chuyến cùng giá: `[("05:00", 200, "A"), ("07:00", 200, "B"), ("09:00", 200, "C")]`, `k = 3` | `['A', 'B', 'C']` | `['A', 'B', 'C']` |
