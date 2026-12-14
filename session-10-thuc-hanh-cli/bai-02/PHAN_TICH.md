# Phân tích và thiết kế: tổng đài Mobifone

## 1. Input / Output

| Chức năng | Dữ liệu nhập (kiểu) | Kết quả in ra khi hợp lệ | Thông báo trong các bẫy |
|---|---|---|---|
| 1 | Không có | Từng dòng `<stt>. <mã> \| <số điện thoại>` và `Đang chờ: <n> cuộc gọi` | Hàng trống: chỉ in `Đang chờ: 0 cuộc gọi` |
| 2 | `phone_text` (str: 10 chữ số, bắt đầu bằng `0`) | `Đã xếp <CGxxx> (<số>), vị trí <n>.` | `Lỗi: Số điện thoại phải gồm 10 chữ số, bắt đầu bằng 0`, `Lỗi: Số <số> đang trong hàng chờ` |
| 3 | Không có | `Đang nghe <CGxxx> (<số>).` | Hàng trống: `Lỗi: Không có cuộc gọi đang chờ` |
| 4 | Không có | `Tiếp theo: <CGxxx> (<số>)` | Hàng trống: `Không có cuộc gọi đang chờ.` |
| Menu | `choice` (str, `"1"`..`"5"`) | Gọi chức năng 1-4; chọn `5` in `Tổng đài kết thúc ca trực. Tạm biệt!` và thoát | `Lựa chọn không hợp lệ, vui lòng nhập số từ 1 đến 5.` |

## 2. Luồng chương trình

1. Khởi tạo hàng chờ mẫu gồm 3 cuộc gọi (`CG001`..`CG003`) bằng `make_queue()`.
2. Lặp vô hạn:
   - In menu chính (`show_menu()`), đọc lựa chọn `choice`.
   - `1`: lấy danh sách qua `waiting(queue)` để in từng cuộc gọi và tổng `queue.size()`.
   - `2`: đọc số điện thoại, gọi `incoming(queue, phone_text)` (kiểm tra định dạng 10 chữ số bắt đầu bằng `0`, kiểm tra số chưa đang chờ, tăng `issued`, `enqueue` vào cuối). Bắt `ValueError` in `Lỗi: <thông báo>`.
   - `3`: gọi `answer(queue)` (`dequeue` ở đầu hàng); bắt `ValueError` khi rỗng.
   - `4`: gọi `queue.peek()` xem đầu hàng không lấy ra; bắt `IndexError` in `Không có cuộc gọi đang chờ.`.
   - `5`: in `Tổng đài kết thúc ca trực. Tạm biệt!` và `break`.
   - Khác: in thông báo lựa chọn không hợp lệ.

## 3. Sơ đồ head, tail

1. **Ban đầu (`make_queue()` — 3 cuộc gọi):**
   ```plaintext
   head                      tail
    |                         |
   CG001 -> CG002 -> CG003 -> None     (_size = 3, issued = 3)
   ```

2. **Nhận `CG001`, rồi `CG002` (`dequeue` 2 lần):**
   ```plaintext
   head/tail
       |
     CG003 -> None                     (_size = 1)
   ```

3. **Nhận `CG003` (phần tử cuối cùng):** `head` thành `None`, đồng thời phải đặt **`tail = None`**.
   ```plaintext
   head = None, tail = None            (_size = 0)
   ```

4. **Có cuộc gọi mới `CG004` (`enqueue` khi hàng rỗng):** node mới vừa là `head`, vừa là `tail`.
   ```plaintext
   head/tail
       |
     CG004 -> None                     (_size = 1, issued = 4)
   ```
   *(Nếu bước 3 quên đặt `tail = None`, bước 4 sẽ nối vào node cũ `CG003` đã bị xóa và `head` vẫn là `None`, làm hỏng hàng chờ!)*

## 4. Big-O và so với list

- **Vì sao hàng đợi liên kết cần cả `head` và `tail`?**
  Hàng đợi thao tác ở **hai đầu đối diện**: lấy ra (`dequeue`) và xem trước (`peek`) ở `head`, thêm vào (`enqueue`) ở `tail`. Nếu chỉ có `head` mà không có `tail`, mỗi lần `enqueue` phải duyệt qua toàn bộ `n` node để tìm cuối hàng (O(n)) thay vì nối trực tiếp sau `tail` trong O(1).

| Phương thức của `LinkedQueue` | Big-O | Lý do |
|---|---|---|
| `enqueue(value)` | **O(1)** | Nối trực tiếp sau `tail` và tăng `_size`. |
| `dequeue()` | **O(1)** | Lấy trực tiếp tại `head`, dời `head = head.next` và giảm `_size`. |
| `peek()` | **O(1)** | Đọc trực tiếp `head.value`, không lấy ra. |
| `is_empty()` | **O(1)** | So sánh `_size == 0`. |
| `size()` | **O(1)** | Trả trực tiếp `_size`, không cần duyệt. |

- **Vì sao `list.pop(0)` không phù hợp khi hàng chờ dài?**
  Python `list` là mảng động liên tiếp trong bộ nhớ; mỗi lần `pop(0)` phải dồn toàn bộ `n - 1` tham chiếu phía sau sang trái 1 ô (**O(n)**). Khi giờ cao điểm tổng đài có hàng chục nghìn cuộc gọi chờ, phục vụ lần lượt sẽ tốn **O(n²)** phép dịch, làm hệ thống chậm dần; còn `LinkedQueue.dequeue()` luôn giữ ổn định **O(1)**.
