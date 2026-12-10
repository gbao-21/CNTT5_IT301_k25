# Phân tích và thiết kế: hàng chờ Viettel Post

## 1. Input / Output

| Chức năng | Dữ liệu nhập (kiểu) | Kết quả in ra khi hợp lệ | Thông báo trong các bẫy |
|---|---|---|---|
| 1 | Không có | `<to_text()>` và `Đang chờ: <n> khách` | Hàng trống: `None` và `Đang chờ: 0 khách` |
| 2 | Không có | `Đã cấp số <VPxxx>. Phía trước có <k> khách.` | Khi hàng rỗng: `Phía trước có 0 khách.` |
| 3 | Không có | `Mời khách số <VPxxx> đến quầy.` | Hàng trống (`IndexError`): `Không còn khách trong hàng chờ.` |
| 4 | `code_text` (str, `VP` + 3 chữ số) | `<VPxxx> đang ở vị trí <p>, còn <p-1> khách phía trước.` | `Lỗi: Số thứ tự phải có dạng VP và 3 chữ số`, `Lỗi: Không có số <VPxxx> trong hàng chờ` |
| 5 | `code_text` (str, `VP` + 3 chữ số) | `Khách số <VPxxx> đã rời hàng chờ.` | `Lỗi: Số thứ tự phải có dạng VP và 3 chữ số`, `Lỗi: Không có số <VPxxx> trong hàng chờ` |
| Menu | `choice` (str, `"1"`..`"6"`) | Gọi chức năng 1-5; chọn `6` in `Bưu cục đóng cửa. Hẹn gặp lại!` và thoát | `Lựa chọn không hợp lệ, vui lòng nhập số từ 1 đến 6.` |

## 2. Luồng chương trình

1. Khởi tạo hàng chờ mẫu gồm `VP001`..`VP004` (`issued = 4`) bằng `make_line()`.
2. Lặp vô hạn:
   - In menu chính (`show_menu()`), đọc lựa chọn `choice`.
   - `1`: in `line.to_text()` và `Đang chờ: {line.count()} khách`.
   - `2`: lưu số khách hiện có `ahead = line.count()`, gọi `take_ticket(line)` tăng `issued` và `add_last`, in số vừa cấp.
   - `3`: gọi `call_next(line)` (`remove_first`); bắt `IndexError` in `Không còn khách trong hàng chờ.`.
   - `4`: đọc số thứ tự, gọi `position(line, code_text)` (chuẩn hóa bằng `normalize` và tìm bằng `find`); bắt `ValueError` in `Lỗi: <thông báo>`.
   - `5`: đọc số thứ tự, gọi `leave(line, code_text)` (chuẩn hóa và xóa bằng `remove`, cập nhật `head`/`tail` khi cần); bắt `ValueError` in `Lỗi: <thông báo>`.
   - `6`: in `Bưu cục đóng cửa. Hẹn gặp lại!` và `break`.
   - Khác: in thông báo lựa chọn không hợp lệ.

## 3. Sơ đồ head, tail sau từng thao tác

1. **Ban đầu (`make_line()`):**
   ```plaintext
   head                                  tail
    |                                     |
   VP001 -> VP002 -> VP003 -> VP004 -> None   (issued = 4)
   ```

2. **Gọi khách (`call_next()` -> `VP001`):** `head` dịch sang `VP002`.
   ```plaintext
   head                        tail
    |                           |
   VP002 -> VP003 -> VP004 -> None            (issued = 4)
   ```

3. **Lấy số (`take_ticket()` -> `VP005`):** nối sau `tail` (`VP004.next = VP005`) rồi dời `tail = VP005`.
   ```plaintext
   head                                  tail
    |                                     |
   VP002 -> VP003 -> VP004 -> VP005 -> None   (issued = 5)
   ```

4. **Khách cuối bỏ về (`leave("VP005")`):** `VP004.next = None` và lùi `tail = VP004`.
   ```plaintext
   head                        tail
    |                           |
   VP002 -> VP003 -> VP004 -> None            (issued = 5)
   ```

5. **Lấy số tiếp (`take_ticket()` -> `VP006`):** nối sau `VP004` (nhờ `tail` đã lùi đúng về `VP004`).
   ```plaintext
   head                                  tail
    |                                     |
   VP002 -> VP003 -> VP004 -> VP006 -> None   (issued = 6)
   ```

## 4. Trường hợp biên

| Phương thức | Trường hợp | Trước | Sau / kết quả |
|---|---|---|---|
| `remove_first` | Danh sách rỗng | `head = None, tail = None` | Báo `IndexError("danh sách rỗng, không có phần tử để lấy")` |
| `remove_first` | Một node (`A`) | `head = tail = A` | Trả `"A"`, `head = None, tail = None` |
| `remove_first` | Nhiều node (`A -> B`) | `head = A, tail = B` | Trả `"A"`, `head = tail = B` |
| `remove` | Danh sách rỗng | `head = None, tail = None` | Trả `False`, không đổi |
| `remove` | Một node trúng (`A`) | `head = tail = A` | Trả `True`, `head = None, tail = None` |
| `remove` | Trúng `head` (`A -> B`) | `head = A, tail = B` | Trả `True`, `head = tail = B` |
| `remove` | Trúng `tail` (`A -> B`) | `head = A, tail = B` | Trả `True`, `head = tail = A`, `A.next = None` |
| `remove` | Không có (`"X"`) | `A -> B` | Trả `False`, danh sách giữ nguyên |

## 5. Big-O

| Phương thức | Big-O | Lý do |
|---|---|---|
| `add_last` | **O(1)** | Có sẵn con trỏ `tail`, chỉ nối `tail.next = node` và cập nhật `tail`. |
| `remove_first` | **O(1)** | Lấy trực tiếp tại `head` và dời `head = head.next`, không phải dời các phần tử sau như `list.pop(0)`. |
| `count` | **O(n)** | Duyệt qua toàn bộ `n` node từ `head` đến `None`. |
| `find` | **O(n)** | Tìm tuyến tính từ `head`, xấu nhất duyệt hết `n` node. |
| `remove` | **O(n)** | Phải tìm node cần xóa cùng node đứng trước (`previous`) từ `head`, xấu nhất đi qua hết `n` node; riêng thao tác nối lại con trỏ tốn O(1). |
