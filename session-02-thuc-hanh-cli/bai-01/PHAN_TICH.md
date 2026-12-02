# Phân tích và thiết kế: đơn giao trong ngày GHTK

## 1. Input / Output

| Chức năng | Dữ liệu nhập (kiểu) | Kết quả in ra khi hợp lệ | Thông báo trong các bẫy |
|---|---|---|---|
| 1 | Không có | Từng dòng `<stt>. <mã> \| <người nhận> \| <quận> \| <tiền>` và `Tổng: <số đơn> đơn, thu hộ <tổng tiền>` | Danh sách rỗng: `Danh sách đơn đang trống.` |
| 2 | `code` (str), `name` (str), `district` (str), `cod_text` (str -> int >= 0) | `Đã thêm đơn <MÃ>. Hiện có <n> đơn.` | `Lỗi: Mã đơn không được để trống`, `Lỗi: Mã đơn <MÃ> đã tồn tại`, `Lỗi: Người nhận không được để trống`, `Lỗi: Quận không được để trống`, `Lỗi: Tiền thu hộ phải là số nguyên không âm` |
| 3 | `code` (str) | `Tìm thấy: <đơn> (đã so sánh <k> mã).` | Mã trống: `Lỗi: Mã đơn không được để trống`; không thấy: `Không tìm thấy đơn <MÃ> (đã so sánh <n> mã).` |
| 4 | `district` (str) | `Quận <tên> có <k> đơn.` | Tên quận trống: `Lỗi: Quận không được để trống` |
| Menu | `choice` (str, `"1"`..`"5"`) | Gọi chức năng 1-4; chọn `5` in `Đã lưu ca làm việc. Tạm biệt!` và thoát | `Lựa chọn không hợp lệ, vui lòng nhập số từ 1 đến 5.` |

## 2. Luồng chương trình

1. Khởi tạo danh sách đơn bằng `make_orders()`.
2. Lặp vô hạn:
   - In menu 5 chức năng (`show_menu()`).
   - Đọc lựa chọn `choice` (cắt khoảng trắng hai đầu).
   - Nếu `choice == "1"`: duyệt danh sách in từng đơn, tính và in tổng số đơn cùng tổng tiền thu hộ (`total_cod`).
   - Nếu `choice == "2"`: đọc 4 thông tin, gọi `add_order` trong khối `try/except ValueError`; chuẩn hóa mã, kiểm tra rỗng/trùng/số nguyên không âm rồi thêm vào cuối danh sách; nếu lỗi thì in `Lỗi: <thông báo>` và giữ nguyên danh sách.
   - Nếu `choice == "3"`: đọc mã đơn, chuẩn hóa, gọi `find_order` duyệt từ đầu đến khi gặp mã trùng (dừng ngay) và đếm số lần so sánh; in kết quả.
   - Nếu `choice == "4"`: đọc tên quận, nếu rỗng thì báo lỗi; ngược lại gọi `count_by_district` so sánh không phân biệt hoa thường và in số lượng.
   - Nếu `choice == "5"`: in thông báo tạm biệt và `break`.
   - Trường hợp khác: in thông báo lựa chọn không hợp lệ và lặp lại.

## 3. Số lần so sánh của tra cứu

| Trường hợp | 5 đơn mẫu | n đơn |
|---|---|---|
| Mã ở đầu | 1 lần (`GH1001`) | 1 bước (tốt nhất) |
| Mã ở cuối | 5 lần (`GH1005`) | n bước (xấu nhất) |
| Mã không có | 5 lần (`GH9999`) | n bước (xấu nhất) |

## 4. Big-O

| Chức năng | Big-O thời gian | Lý do |
|---|---|---|
| 1. Xem danh sách và tổng tiền thu hộ | O(n) | Phải duyệt qua toàn bộ n đơn để in và cộng dồn tiền thu hộ. |
| 2. Thêm đơn mới | O(n) | Phải duyệt danh sách để kiểm tra mã đơn trùng trước khi `append` O(1) vào cuối. |
| 3. Tra cứu đơn theo mã | O(n) | Tìm kiếm tuyến tính từ đầu danh sách; tốt nhất O(1), xấu nhất duyệt hết n đơn. |
| 4. Đếm đơn theo quận | O(n) | Phải duyệt qua toàn bộ n đơn để so sánh tên quận và đếm. |
