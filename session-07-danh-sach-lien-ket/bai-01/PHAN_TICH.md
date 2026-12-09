# Phân tích lỗi: đếm và tìm bài hát trong danh sách phát

## 1. Chạy tay count() trên danh sách bốn bài

Danh sách: `ZM001 -> ZM002 -> ZM003 -> ZM004 -> None`

| Vòng lặp | current trước vòng | total sau vòng | current sau vòng |
|---|---|---|---|
| 1 | `ZM001` | 1 | `ZM002` |
| 2 | `ZM002` | 2 | `ZM003` |
| 3 | `ZM003` | 3 | `ZM004` |

- **Vòng lặp dừng khi `current` ở node nào?** Ở node cuối cùng **`ZM004`** (vì `ZM004.next` là `None` nên điều kiện `while current.next is not None` sai).
- **Node đó đã được đếm chưa?** **Chưa** — vì vòng lặp dừng trước khi cộng `total += 1` cho `ZM004`, nên `count()` chỉ trả về `3` thay vì `4` (luôn thiếu đúng 1 bài).

## 2. Điều kiện đúng của vòng while trong count

Đổi `while current.next is not None:` thành:

```python
while current is not None:
```

Khi đó node cuối `ZM004` vẫn khác `None`, được cộng `total += 1` rồi mới nhảy sang `current = current.next` (`None`) để kết thúc vòng lặp.

## 3. Vì sao empty.count() báo AttributeError? Sau khi sửa còn lỗi không?

- Với danh sách rỗng `empty`, `self.head` là `None`, nên `current = self.head` cũng mang giá trị `None`.
- Ở dòng `while current.next is not None:`, Python cố truy cập thuộc tính `.next` trên `None`, dẫn đến lỗi `AttributeError: 'NoneType' object has no attribute 'next'`.
- **Sau khi sửa thành `while current is not None:`**: lỗi **không còn nữa**. Khi `current` là `None`, điều kiện vòng lặp sai ngay lập tức, không truy cập `.next` và hàm trả về `0`.

## 4. Trong find, biến nào bị dời đi? Sau find("ZM003"), head trỏ tới node nào?

- Trong `find`, thuộc tính **`self.head`** (lối vào đầu danh sách) đang bị dời trực tiếp bằng lệnh `self.head = self.head.next` sau mỗi vòng lặp thay vì dùng biến tạm `current`.
- Sau lệnh `find("ZM003")`, vòng lặp dừng khi `self.head.value == "ZM003"`, nên **`self.head` đang trỏ tới node `ZM003`** (khiến danh sách chỉ còn `ZM003 -> ZM004 -> None`).

## 5. Các node ZM001, ZM002 còn trong bộ nhớ không? Còn đi tới được không?

- Vì `Playlist` là danh sách liên kết đơn và chỉ lưu tham chiếu đầu (`self.head`) và cuối (`self.tail`), không có liên kết ngược (`prev`), nên khi `self.head` bị dời sang `ZM003`, **không còn bất kỳ tham chiếu nào** từ `Playlist` dẫn tới `ZM001` và `ZM002` — tức là **không còn cách nào đi tới chúng**.
- Do không còn tham chiếu nào trỏ tới `ZM001` (và sau đó là `ZM002`), bộ thu gom rác (garbage collector / reference counting) của Python sẽ tự động giải phóng hai node đó khỏi bộ nhớ.

## 6. Vì sao find("ZM999") trả về 2? Khi không tìm thấy phải trả về gì?

- Trước khi gọi `find("ZM999")`, lệnh `find("ZM003")` trước đó đã làm mất `ZM001`, `ZM002` nên danh sách chỉ còn 2 node (`ZM003 -> ZM004 -> None`).
- Khi gọi `find("ZM999")`, vòng lặp duyệt qua 2 node này (`position` tăng từ `0` -> `1` -> `2`, `self.head` bị dời thành `None`), rồi thoát vòng lặp và thực thi dòng cuối `return position` nên trả về **`2`** (đồng thời làm danh sách trống trơn!).
- Khi không tìm thấy, `find` phải trả về **`None`**.

## 7. Vòng lặp của find viết lại với biến current

```python
def find(self, code):
    position = 0
    current = self.head
    while current is not None:
        if current.value == code:
            return position
        current = current.next
        position += 1
    return None
```

## 8. Big-O thời gian của count và find, kèm lý do

- **`count()`**: **O(n)** — vì lớp `Playlist` không lưu sẵn biến đếm kích thước, hàm phải duyệt lần lượt qua toàn bộ `n` node từ `head` tới `None`, mỗi node tốn O(1).
- **`find(code)`**: **O(n)** — danh sách liên kết không hỗ trợ truy cập ngẫu nhiên theo chỉ số, nên phải tìm kiếm tuyến tính từ `head`; trường hợp tốt nhất (ở ngay đầu) là O(1), nhưng trường hợp xấu nhất (ở cuối hoặc không có trong danh sách) phải duyệt hết tất cả `n` node.
