# Phân tích lỗi: nút "Bài trước" và "Bài tiếp theo"

## 1. current ở đâu sau play_first() và next_song()? prev_song() hiện tại dời theo liên kết nào?

- Sau `play_first()`, `current` trỏ tới node **`ZM001`** (bài đầu).
- Sau `next_song()`, `current` tiến theo `next` tới node **`ZM002`** (bài thứ hai).
- Khi gọi `prev_song()` của mã hiện tại, hàm lại viết nhầm `self.current = self.current.next`, tức là dời `current` theo liên kết **`next`** (chiều tiến) nên nhảy tới node **`ZM003`** thay vì lùi về `ZM001`.

## 2. Dòng lệnh cần sửa trong prev_song

Đổi dòng 40 trong `prev_song` từ:

```python
self.current = self.current.next
```

thành:

```python
self.current = self.current.prev
```

(kèm kiểm tra `self.current is None` và `self.current.prev is None` trước khi dời).

## 3. Lần bấm "Bài trước" thứ hai: current thành gì? Vì sao AttributeError?

- Trước lần bấm `prev_song()` thứ hai của mã hiện tại, `current` đang ở node cuối **`ZM003`** (có `ZM003.next` là `None`).
- Lệnh gán `self.current = self.current.next` đặt **`self.current = None`**.
- Ngay dòng kế tiếp `return "Đang phát: " + self.current.value` truy cập thuộc tính `.value` trên đối tượng `None`, nên Python báo `AttributeError: 'NoneType' object has no attribute 'value'`.

## 4. Vì sao phải kiểm tra biên trước khi dời current?

- Sau khi xảy ra lỗi ở trên, `self.current` đã bị ghi đè thành **`None`** nên trình phát **không còn biết** bài đang phát trước đó (`ZM003`) là bài nào nữa (mất dấu hoàn toàn).
- Phải kiểm tra biên **trước khi dời `current`**: nếu `current.next is None` (hoặc `current.prev is None`) thì trả thông báo ngay và **không thực hiện phép gán**, nhờ đó `current` vẫn giữ nguyên ở bài hiện tại (`ZM003` hoặc `ZM001`) để người nghe có thể tiếp tục bấm nút khác mà không bị mất trạng thái.

## 5. Điều kiện "đang ở bài cuối", "đang ở bài đầu" chỉ dùng current

(Giả sử đã kiểm tra `self.current is not None` trước đó):
- **Đang ở bài cuối**: `self.current.next is None`
- **Đang ở bài đầu**: `self.current.prev is None`

## 6. Trình phát mới mở: current là gì? next_song() báo lỗi gì?

- Với trình phát mới mở (`new_player = Player()`), `self.current` là **`None`**.
- Khi gọi `new_player.next_song()` ở mã hiện tại, dòng 35 (`self.current = self.current.next`) cố đọc `.next` trên `None`, nên báo **`AttributeError: 'NoneType' object has no attribute 'next'`**.

## 7. play_first() khi danh sách chưa có bài: hiện tại làm gì, sửa thế nào?

- **Hiện tại**: `self.current = self.head` gán `self.current = None`, rồi dòng 31 (`return "Đang phát: " + self.current.value`) báo `AttributeError: 'NoneType' object has no attribute 'value'`.
- **Cách sửa**: kiểm tra danh sách rỗng trước:
  ```python
  def play_first(self):
      if self.head is None:
          return "Danh sách phát đang trống."
      self.current = self.head
      return "Đang phát: " + self.current.value
  ```

## 8. Số bước mỗi lần bấm nút; nếu là danh sách liên kết đơn thì nút "Bài trước" tốn bao nhiêu?

- **Với danh sách liên kết đôi**: mỗi lần bấm "Bài tiếp theo" (`current = current.next`) hoặc "Bài trước" (`current = current.prev`) chỉ cần đúng **1 bước** di chuyển con trỏ — độ phức tạp thời gian **O(1)**, bất kể danh sách có 3 bài hay 3.000 bài.
- **Nếu là danh sách liên kết đơn**: mỗi node không có liên kết ngược `prev`, nên để tìm bài đứng ngay trước `current` (node có `node.next is current`), chương trình buộc phải duyệt lại từ `head` cho tới ngay trước `current`, tốn tối đa **`n - 1` bước** — độ phức tạp thời gian **O(n)** (với 3.000 bài có thể phải đi gần 3.000 bước mỗi lần bấm lùi).

## Bảng trạng thái (nên điền)

| Thao tác | current trước | current sau | Thông báo trả về |
|---|---|---|---|
| `play_first()` | `None` | `ZM001` | `Đang phát: ZM001` |
| `next_song()` | `ZM001` | `ZM002` | `Đang phát: ZM002` |
| `prev_song()` | `ZM002` | `ZM001` | `Đang phát: ZM001` |
| `prev_song()` | `ZM001` | `ZM001` | `Đã ở bài đầu, không thể lùi.` |
| `next_song()` ở `ZM003` | `ZM003` | `ZM003` | `Đã ở bài cuối, không thể chuyển tiếp.` |
