# Phân tích và thiết kế: bảng doanh số TGDĐ

## 1. Input / Output

| Chức năng | Dữ liệu nhập (kiểu) | Kết quả in ra khi hợp lệ | Thông báo trong các bẫy |
|---|---|---|---|
| 1 (2 cách xem) | `sub_choice` (`"1"`, `"2"`) | `1`: in bảng theo thứ tự gốc; `2`: in bảng xếp hạng doanh số giảm dần (bằng nhau giữ thứ tự gốc) | Bảng rỗng: `Chưa có nhân viên nào.`; menu phụ sai: `Lựa chọn không hợp lệ.` |
| 2 (2 thao tác) | `sub_choice` (`"1"`, `"2"`); `1`: `code` (str), `amount_text` (str -> int > 0); `2`: `code` (str) | `1`: `Đã cập nhật: <thông tin>`; `2`: `Đã xóa <MÃ> - <tên>. Còn <n> nhân viên.` | `Lỗi: Không có nhân viên <MÃ>`, `Lỗi: Doanh số phải là số nguyên dương`; menu phụ sai: `Lựa chọn không hợp lệ.` |
| 3 | Không có | `Cao nhất: <thông tin>` và `Thấp nhất: <thông tin>` (bằng nhau lấy người đứng trước) | Bảng rỗng: `Chưa có nhân viên nào.` |
| 4 (2 thống kê) | `sub_choice` (`"1"`, `"2"`); `1`: `threshold_text` (str -> int > 0) | `1`: `Đạt KPI <ngưỡng> triệu: <k>/<n> nhân viên.`; `2`: `Doanh số trung bình: <x,y> triệu.` | Bảng rỗng: `Chưa có nhân viên nào.`; `Lỗi: Ngưỡng KPI phải là số nguyên dương`; menu phụ sai: `Lựa chọn không hợp lệ.` |
| Menu chính, menu phụ | `choice` (`"1"`..`"5"`), `sub_choice` | Điều hướng chức năng; chọn `5` in `Đã chốt bảng doanh số. Tạm biệt!` và thoát | Menu chính sai: `Lựa chọn không hợp lệ, vui lòng nhập số từ 1 đến 5.`; menu phụ sai: `Lựa chọn không hợp lệ.` |

## 2. Luồng chương trình

1. Khởi tạo danh sách nhân viên bằng `make_staff()`.
2. Lặp vô hạn:
   - In menu chính (`show_menu()`), đọc lựa chọn `choice`.
   - Nếu `choice == "1"`: nếu bảng rỗng in `Chưa có nhân viên nào.`; ngược lại in menu phụ (theo thứ tự bảng / xếp hạng bằng `ranking`) và in kết quả.
   - Nếu `choice == "2"`: in menu phụ; `1` đọc mã và doanh số đơn mới rồi gọi `add_sales`; `2` đọc mã rồi gọi `remove_staff`. Bắt `ValueError` in `Lỗi: <thông báo>`.
   - Nếu `choice == "3"`: gọi `best_and_worst(staff)`; nếu `(None, None)` in `Chưa có nhân viên nào.`, ngược lại in 2 dòng `Cao nhất:` và `Thấp nhất:`.
   - Nếu `choice == "4"`: nếu bảng rỗng in `Chưa có nhân viên nào.`; ngược lại in menu phụ: `1` đọc ngưỡng KPI, gọi `count_kpi` (bắt `ValueError`); `2` gọi `average_sales`, định dạng 1 chữ số thập phân dùng dấu phẩy.
   - Nếu `choice == "5"`: in `Đã chốt bảng doanh số. Tạm biệt!` và `break`.
   - Ngược lại: in thông báo lựa chọn menu chính không hợp lệ.

## 3. Xếp hạng: sort() hay sorted()

- `staff.sort(...)`: sắp xếp **tại chỗ** (in-place), làm thay đổi trực tiếp thứ tự các phần tử trong bảng gốc `staff`; bộ nhớ phụ tối đa O(n) (Timsort dùng mảng tạm tối đa n/2 phần tử).
- `sorted(staff, key=lambda member: -member[2])`: trả về một **danh sách mới** đã sắp xếp mà **giữ nguyên hoàn toàn thứ tự bảng gốc** `staff`; thuật toán Timsort có tính ổn định nên nhân viên cùng doanh số vẫn giữ đúng thứ tự trong bảng gốc (`NV02` trước `NV04`); bộ nhớ phụ O(n).
- **Lựa chọn**: dùng `sorted()` vì yêu cầu nghiệp vụ bắt buộc không được làm thay đổi thứ tự bảng gốc dùng để chấm công khi cửa hàng trưởng xem bảng xếp hạng.

## 4. Cao nhất và thấp nhất trong một lượt

| Cách | Big-O thời gian | Bộ nhớ phụ |
|---|---|---|
| Một lượt duyệt | O(n) | O(1) |
| Sắp xếp rồi lấy đầu, cuối | O(n log n) | O(n) (dùng `sorted()`) |

- Khi dữ liệu lớn (ví dụ 200.000 nhân viên), duyệt một lượt chỉ cần kiểm tra đúng 1 lần mỗi phần tử và giữ 2 biến tham chiếu `best`, `worst` (tốn thời gian tuyến tính O(n) và bộ nhớ phụ hằng số O(1)), nhanh hơn đáng kể so với sắp xếp O(n log n) và không tốn bộ nhớ tạo bản sao.
