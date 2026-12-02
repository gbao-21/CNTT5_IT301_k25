# Phân tích và thiết kế: kho sách Fahasa

## 1. Input / Output

| Chức năng | Dữ liệu nhập (kiểu) | Kết quả in ra khi hợp lệ | Thông báo trong các bẫy |
|---|---|---|---|
| 1 | Không có | Từng dòng `<stt>. <mã> \| <tên> \| tồn <sl> \| <giá>` và `Tổng: <a> đầu sách, <b> cuốn, trị giá <c>` | Kho rỗng: `Kho sách đang trống.` |
| 2 | `code` (str); nếu mã đã có: `qty_text` (str -> int > 0); nếu mã mới: `title` (str), `price_text` (str -> int > 0), `qty_text` (str -> int > 0) | Mã đã có: `Mã đã có: <tên> (tồn <sl>).` -> `Đã cộng thêm sách. Tồn mới: <mới>.`; Mã mới: `Đã thêm sách mới <MÃ>. Kho có <n> đầu sách.` | `Lỗi: Mã sách không được để trống`, `Lỗi: Mã sách <MÃ> đã có trong kho`, `Lỗi: Tên sách không được để trống`, `Lỗi: Giá bán phải là số nguyên dương`, `Lỗi: Số lượng phải là số nguyên dương` |
| 3 | `code` (str), `qty_text` (str -> int > 0) | `Đã bán. <tên sách> còn <n> cuốn.` | `Lỗi: Mã sách <MÃ> không có trong kho`, `Lỗi: Số lượng phải là số nguyên dương`, `Lỗi: Không đủ sách: còn <n> cuốn` |
| 4 | Không có | `Top 3 sách tồn nhiều nhất:` và tối đa 3 đầu sách nhiều tồn nhất | Kho rỗng: `Kho sách đang trống.` |
| Menu | `choice` (str, `"1"`..`"5"`) | Gọi chức năng 1-4; chọn `5` in `Đã đóng sổ kho. Hẹn gặp lại!` và thoát | `Lựa chọn không hợp lệ, vui lòng nhập số từ 1 đến 5.` |

## 2. Luồng chương trình

1. Khởi tạo danh sách kho bằng `make_books()`.
2. Lặp vô hạn:
   - In menu chính (`show_menu()`).
   - Đọc `choice = input(...).strip()`.
   - Nếu `choice == "1"`: gọi `show_books(books)` in từng đầu sách và tổng hợp từ `stock_summary`.
   - Nếu `choice == "2"`: đọc mã sách, tìm bằng `find_book`; nếu đã có thì hỏi số lượng nhập thêm và gọi `add_stock`; nếu chưa có thì hỏi tên, giá, số lượng và gọi `add_book`. Bắt `ValueError` để in `Lỗi: <thông báo>`.
   - Nếu `choice == "3"`: đọc mã sách và số lượng bán, gọi `sell_book`; bắt `ValueError` để in `Lỗi: <thông báo>`.
   - Nếu `choice == "4"`: gọi `top_stock(books, 3)` để lấy top 3 mà không đổi thứ tự kho, rồi in ra.
   - Nếu `choice == "5"`: in `Đã đóng sổ kho. Hẹn gặp lại!` và `break`.
   - Trường hợp khác: in thông báo lựa chọn không hợp lệ và lặp lại.

## 3. Top 3 và thứ tự của kho; bộ nhớ phụ

- **Vì sao không được sắp xếp thẳng trên danh sách kho (`books.sort()`)**: danh sách `books` lưu thứ tự gốc của sổ kho (thứ tự nhập đầu sách). Việc xem Top 3 chỉ là truy vấn đọc; nếu sắp xếp tại chỗ sẽ làm xáo trộn thứ tự kho cho các thao tác xem sau đó.
- **Cách làm và bộ nhớ phụ**: dùng `sorted(books, key=lambda book: -book[2])[:k]`. Hàm `sorted()` tạo ra một danh sách mới chứa tham chiếu tới n phần tử (không làm thay đổi `books`) và thuật toán Timsort có tính ổn định nên các đầu sách có cùng số cuốn tồn vẫn giữ nguyên thứ tự trong kho. Bộ nhớ phụ cần dùng là **O(n)** (lưu danh sách bản sao n tham chiếu và danh sách kết quả tối đa k phần tử).

## 4. Big-O

| Chức năng | Big-O thời gian | Lý do |
|---|---|---|
| 1. Xem kho sách | O(n) | Duyệt qua toàn bộ n đầu sách để in và tính tổng số cuốn, tổng giá trị tồn. |
| 2. Nhập sách | O(n) | Phải tìm mã sách tuyến tính qua tối đa n đầu sách (`find_book`), sau đó cộng dồn hoặc `append` tốn O(1). |
| 3. Bán sách | O(n) | Tìm sách theo mã tốn O(n), kiểm tra và trừ tồn tốn O(1). |
| 4. Top 3 sách tồn nhiều nhất | O(n log n) | Sắp xếp bản sao danh sách n đầu sách bằng `sorted()` (Timsort), rồi cắt lấy k phần tử đầu tốn O(k). |
