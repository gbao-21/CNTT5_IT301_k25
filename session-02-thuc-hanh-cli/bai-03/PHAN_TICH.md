# Phân tích và thiết kế: check-in Vietjet

## 1. Input / Output

| Chức năng | Dữ liệu nhập (kiểu) | Kết quả in ra khi hợp lệ | Thông báo trong các bẫy |
|---|---|---|---|
| 1 (3 cách xem) | `sub_choice` (`"1"`, `"2"`, `"3"`); với `"2"`, `"3"` nhập thêm `k` (str -> int > 0) | `1`: toàn bộ kèm `Tổng: <n> hành khách`; `2`: k người đầu; `3`: k người cuối (k > n in tất cả) | `Lỗi: Số hành khách phải là số nguyên dương`; menu phụ sai: `Lựa chọn không hợp lệ.` |
| 2 | `code_text` (str), `name` (str), `kg_text` (str -> int trong 0..40) | `Đã check-in <MÃ> ở vị trí <i>/<n>.` | `Lỗi: Mã đặt chỗ phải gồm 2 chữ cái và 3 chữ số`, `Lỗi: Mã đặt chỗ <MÃ> đã check-in`, `Lỗi: Họ tên không được để trống`, `Lỗi: Hành lý phải là số nguyên từ 0 đến 40 kg` |
| 3 (2 cách tìm) | `sub_choice` (`"1"`, `"2"`), `code_text` (str) | `<Cách tìm>: <thông tin> (so sánh <k> mã).` hoặc `<Cách tìm>: không có <MÃ> (so sánh <k> mã).` | Menu phụ sai: `Lựa chọn không hợp lệ.`; mã sai định dạng: `Lỗi: Mã đặt chỗ phải gồm 2 chữ cái và 3 chữ số` |
| 4 | Không có | `Tổng hành lý: <tổng> kg. Vượt 20 kg: <số người> hành khách.` | Danh sách rỗng in 0 kg và 0 hành khách |
| Menu chính, menu phụ | `choice` (`"1"`..`"5"`), `sub_choice` | Điều hướng chức năng; chọn `5` in `Đóng quầy check-in. Chúc chuyến bay tốt đẹp!` và thoát | Menu chính sai: `Lựa chọn không hợp lệ, vui lòng nhập số từ 1 đến 5.`; menu phụ sai: `Lựa chọn không hợp lệ.` |

## 2. Luồng chương trình

1. Khởi tạo danh sách hành khách đã sắp tăng dần bằng `make_passengers()`.
2. Lặp vô hạn:
   - In menu chính (`show_menu()`), đọc lựa chọn `choice`.
   - Nếu `choice == "1"`: in menu phụ 3 cách xem; nếu `1` in toàn bộ và tổng; nếu `2`/`3` đọc `k` (kiểm tra bằng `parse_count`), cắt lấy `first_k`/`last_k` và in.
   - Nếu `choice == "2"`: đọc mã, họ tên, số kg; gọi `check_in` để kiểm tra định dạng mã, trùng mã, tên rỗng, giới hạn hành lý 0..40 kg, tìm vị trí thích hợp và `insert` giữ danh sách tăng dần. Bắt `ValueError` in `Lỗi: <thông báo>`.
   - Nếu `choice == "3"`: in menu phụ 2 cách tìm; nếu hợp lệ thì đọc và chuẩn hóa mã (`normalize_code`), gọi `find_linear` hoặc `find_early_stop`, in kết quả và số lần so sánh.
   - Nếu `choice == "4"`: gọi `baggage_stats` duyệt một vòng với 2 biến đếm, in tổng kg và số hành khách vượt 20 kg.
   - Nếu `choice == "5"`: in thông báo tạm biệt và `break`.
   - Ngược lại: in thông báo lựa chọn menu chính không hợp lệ.

## 3. Số lần so sánh của hai cách tìm

Danh sách mẫu: `AB123`, `BK207`, `CK310`, `DN452`, `HV518`, `QT609` (n = 6).

| Mã | Tìm tuần tự | Tìm có dừng sớm |
|---|---|---|
| DN452 | 4 lần (tìm thấy) | 4 lần (tìm thấy) |
| CA000 | 6 lần (không có) | 3 lần (dừng tại `CK310 > CA000`) |
| AA000 | 6 lần (không có) | 1 lần (dừng ngay tại `AB123 > AA000`) |
| ZZ999 | 6 lần (không có) | 6 lần (mọi mã đều nhỏ hơn `ZZ999`) |

Nhận xét và Big-O:
- **Khi nào dừng sớm có lợi**: khi mã **không tồn tại** trong danh sách và nhỏ hơn một mã nào đó ở đầu hoặc giữa danh sách (ví dụ `AA000`, `CA000`). Trung bình chỉ cần duyệt khoảng một nửa danh sách thay vì duyệt hết n phần tử.
- **Khi nào dừng sớm không có lợi**: khi mã **có tồn tại** trong danh sách (cả hai đều dừng ngay khi thấy, ví dụ `DN452` đều 4 bước) hoặc khi mã **không có và lớn hơn mọi mã hiện có** (ví dụ `ZZ999` đều tốn n bước).
- **Big-O xấu nhất**: cả hai cách đều là **O(n)** (xảy ra khi mã ở cuối danh sách hoặc lớn hơn mọi mã trong danh sách).

## 4. Chi phí check-in giữ thứ tự; bộ nhớ phụ của thống kê

- **Chi phí check-in giữ thứ tự**:
  1. Kiểm tra trùng mã và tìm vị trí chèn `insert_index`: duyệt tuyến tính tối đa n phần tử -> **O(n)** bước.
  2. Thao tác `passengers.insert(insert_index, ...)`: trên mảng động (Python `list`), phải dịch chuyển tối đa n phần tử phía sau sang phải 1 ô (xấu nhất khi chèn vào đầu danh sách, ví dụ `AA001`) -> **O(n)** bước.
  -> Tổng chi phí thời gian của `check_in` là **O(n)**.
- **Bộ nhớ phụ của thống kê hành lý (chức năng 4)**:
  Hàm `baggage_stats` chỉ dùng đúng 2 biến số nguyên (`total_kg` và `over_limit_count`) để cộng dồn trực tiếp khi duyệt qua từng hành khách, không tạo bất kỳ list lọc hay bản sao nào. Số ô nhớ phụ là hằng số không phụ thuộc vào số lượng hành khách n, nên độ phức tạp không gian phụ là **O(1)**.
