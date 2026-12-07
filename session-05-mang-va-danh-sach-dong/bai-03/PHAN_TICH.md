# Phân tích lỗi: hàng chờ đặt xe tại sân bay

## 1. Chạy tay kịch bản với mã hiện tại

| Thao tác | Nội dung hàng sau thao tác | Kết quả trả về |
|---|---|---|
| `join` `YC01..YC04` | `["YC01", "YC02", "YC03", "YC04"]` | `None` |
| `serve()` lần 1 | `["YC01", "YC02", "YC03"]` | `"YC04"` |
| `serve()` lần 2 | `["YC01", "YC02"]` | `"YC03"` |
| `position("YC04")` | `["YC01", "YC02"]` | Lỗi `ValueError: 'YC04' is not in list` (chương trình dừng) |

**Thao tác làm sai thứ tự:**
`self._items.pop()` trong `serve()` lấy phần tử ở **cuối** list thay vì phần tử ở **đầu** list, biến hàng chờ (FIFO — vào trước ra trước) thành ngăn xếp (LIFO — vào sau ra trước).

## 2. serve đúng; Big-O; hàng 300 và 200.000 người

- **Viết lại `serve`:**
  ```python
  def serve(self):
      if not self._items:
          return None
      return self._items.pop(0)
  ```
- **Big-O của `pop(0)`**: **O(n)** vì sau khi lấy phần tử ở chỉ số `0`, Python phải dồn `n - 1` tham chiếu còn lại sang trái một ô.
- **Với hàng 300 người**: mỗi lần `serve()` chỉ dịch tối đa 299 tham chiếu (tốn vài micro-giây), hoàn toàn đủ nhanh và không gây ảnh hưởng thực tế cho màn hình ở quầy.
- **Với hàng 200.000 người**: mỗi lần `serve()` dịch gần 200.000 tham chiếu; nếu phục vụ lần lượt hết 200.000 người sẽ phải dịch $\frac{200000 \times 199999}{2} \approx 2 \times 10^{10}$ tham chiếu (O(n²)), gây nghẽn nghiêm trọng. Với quy mô lớn như vậy cần dùng `collections.deque` (`popleft()` tốn O(1)) hoặc mảng vòng (circular buffer).

## 3. position: vì sao nhỏ hơn một; mã không có

- **Vì sao nhỏ hơn thực tế một đơn vị**: chỉ số của `list` trong Python đếm từ **`0`** (`0, 1, ..., n - 1`), trong khi số thứ tự thông báo cho hành khách đếm từ **`1`** (`1, 2, ..., n`). Mã cũ trả thẳng `self._items.index(code)` mà không cộng thêm `1`.
- **Khi mã không có trong hàng**: `self._items.index(code)` ném ngoại lệ `ValueError` làm dừng chương trình. Cần bắt `ValueError` (hoặc kiểm tra `code in self._items` trước) để trả về `None`.

## 4. cancel

- **Báo lỗi khi nào**: khi `code` không tồn tại trong hàng (chưa từng vào hàng, đã được phục vụ, hoặc đã hủy trước đó), `self._items.remove(code)` sẽ báo `ValueError`.
- **Cách sửa để trả `False`**: bọc `self._items.remove(code)` trong khối `try ... except ValueError: return False` (hoặc kiểm tra `if code not in self._items: return False` trước khi gọi `remove`).

## 5. Số phần tử phải xét trong trường hợp xấu nhất

- **`position(code)`**: duyệt tuần tự từ đầu đến cuối list, trường hợp xấu nhất (mã nằm ở cuối hàng hoặc không có trong hàng) phải xét tất cả **`n` phần tử** -> **O(n)**.
- **`cancel(code)`**: tìm mã tốn tối đa **`n` phần tử** (khi mã ở cuối hoặc không có trong hàng); nếu mã nằm ở đầu hàng (xét 1 phần tử) thì sau khi xóa còn phải dịch **`n - 1` tham chiếu** sang trái -> cả hai trường hợp đều tốn **O(n)**.

## 6. Bộ dữ liệu thử

| Dữ liệu | Kết quả mong đợi | Sau khi sửa |
|---|---|---|
| Hàng rỗng: `q.serve()`, `q.size()` | `None`, `0` | `None`, `0` |
| Hủy mã không có trên `["YC01", "YC02", "YC03"]`: `q.cancel("YC09")` | `False` (hàng giữ nguyên 3 phần tử) | `False` |
| Mã đứng đầu trên `["YC01", "YC02", "YC03"]`: `q.position("YC01")`, `q.serve()` | `1`, `"YC01"` | `1`, `"YC01"` |
| Mã đứng cuối trên `["YC01", "YC02", "YC03"]`: `q.position("YC03")` | `3` | `3` |
