# Phân tích và thiết kế: mã vận đơn J&T

## 1. Input / Output

| Chức năng | Dữ liệu nhập (kiểu) | Kết quả in ra khi hợp lệ | Thông báo trong các bẫy |
|---|---|---|---|
| 1 (2 mục phụ) | `sub_choice` (`"1"`, `"2"`); mục `1`: `raw_code` (str); mục `2`: `body` (str, 9 chữ số) | `1`: `Mã <MÃ> hợp lệ.` hoặc `Mã <MÃ> sai chữ số kiểm tra.`; `2`: `Mã đầy đủ: JT<10 chữ số>` | `Lỗi: Mã vận đơn phải gồm JT và 10 chữ số`; `Lỗi: Cần đúng 9 chữ số`; menu phụ sai: `Lựa chọn không hợp lệ.` |
| 2 | `code_text` (str), `name` (str) | `Đã nhận <MÃ> cho <người nhận>. Có <n> đơn.` | `Lỗi: Mã vận đơn phải gồm JT và 10 chữ số`, `Lỗi: Mã vận đơn sai chữ số kiểm tra`, `Lỗi: Mã <MÃ> đã được nhận`, `Lỗi: Người nhận không được để trống` |
| 3 | `batch_text` (str, các mã cách nhau bởi dấu phẩy) | `Hợp lệ <a>/<n> mã.` và (nếu có mã sai) `Mã sai: <mã1>, <mã2>, ...` | Lô rỗng: `Hợp lệ 0/0 mã.`; không có mã sai thì không in dòng `Mã sai` |
| 4 | Không có | Từng dòng `<stt>. <MÃ> \| <người nhận>` | Chưa có đơn: `Chưa có đơn nào.` |
| Menu chính | `choice` (`"1"`..`"5"`) | Điều hướng chức năng; chọn `5` in `Đã đóng ca nhận hàng. Tạm biệt!` và thoát | `Lựa chọn không hợp lệ, vui lòng nhập số từ 1 đến 5.` |

## 2. Luồng chương trình

1. Khởi tạo danh sách đơn đã nhận bằng `make_parcels()`.
2. Lặp vô hạn:
   - In menu chính (`show_menu()`), đọc lựa chọn `choice`.
   - Nếu `choice == "1"`: gọi `check_menu()`:
     - `1`: đọc mã, chuẩn hóa bằng `normalize` (dùng đệ quy `clean`), kiểm tra chữ số Luhn bằng `is_valid`.
     - `2`: đọc 9 chữ số đầu, gọi `check_digit` tính chữ số thứ 10 và in mã đầy đủ.
     - Khác: in `Lựa chọn không hợp lệ.`
   - Nếu `choice == "2"`: đọc mã và người nhận, gọi `receive` kiểm tra dạng mã, chữ số kiểm tra, trùng mã, tên trống rồi thêm vào cuối danh sách.
   - Nếu `choice == "3"`: đọc chuỗi lô mã, tách theo dấu phẩy, gọi `invalid_codes` (đệ quy) lọc các mã sai, in tỷ lệ hợp lệ và danh sách mã sai nếu có.
   - Nếu `choice == "4"`: in danh sách đơn đã nhận có số thứ tự.
   - Nếu `choice == "5"`: in `Đã đóng ca nhận hàng. Tạm biệt!` và `break`.
   - Ngược lại: in thông báo lựa chọn menu chính không hợp lệ.

## 3. Ba hàm đệ quy

| Hàm | Trường hợp cơ sở | Bước đệ quy | Vì sao dừng |
|---|---|---|---|
| `clean` | `text == ""` -> trả về `""` | Xét `text[0]`: nếu là dấu cách hoặc `"-"` thì bỏ qua, ngược lại đổi sang chữ hoa rồi ghép với `clean(text[1:])` | Mỗi lần gọi cắt bỏ 1 ký tự đầu nên độ dài chuỗi giảm đi 1, chắc chắn về `""` sau `n` bước. |
| `luhn_sum` | `digits == ""` -> trả về `0` | Lấy chữ số cuối `digits[-1]`, tính giá trị (gấp đôi và trừ 9 nếu `> 9` khi `double=True`) rồi cộng `luhn_sum(digits[:-1], not double)` | Mỗi lần gọi cắt bỏ 1 chữ số cuối (`digits[:-1]`), độ dài giảm đi 1 nên chắc chắn chạm `""` sau `n` bước. |
| `invalid_codes` | `codes == []` -> trả về `[]` | Kiểm tra `codes[0].strip()` (dạng và Luhn); nếu sai thì ghép `[raw_code]` vào trước `invalid_codes(codes[1:])`, nếu đúng thì giữ nguyên `invalid_codes(codes[1:])` | Mỗi lần gọi giảm độ dài list `codes` đi 1 phần tử nên chắc chắn về `[]` sau `n` bước. |

Chạy tay `luhn_sum("8402193752", False)`:

| Tầng | Chữ số | Gấp đôi? | Giá trị cộng |
|---|---|---|---|
| 1 | `2` | Không (`False`) | `2` |
| 2 | `5` | Có (`True`) | `5 × 2 = 10 -> 10 - 9 = 1` |
| 3 | `7` | Không (`False`) | `7` |
| 4 | `3` | Có (`True`) | `3 × 2 = 6` |
| 5 | `9` | Không (`False`) | `9` |
| 6 | `1` | Có (`True`) | `1 × 2 = 2` |
| 7 | `2` | Không (`False`) | `2` |
| 8 | `0` | Có (`True`) | `0 × 2 = 0` |
| 9 | `4` | Không (`False`) | `4` |
| 10 | `8` | Có (`True`) | `8 × 2 = 16 -> 16 - 9 = 7` |
| 11 (cơ sở) | `""` | Không (`False`) | `0` |

-> Tổng cộng: `2 + 1 + 7 + 6 + 9 + 2 + 2 + 0 + 4 + 7 + 0 = 40` (chia hết cho 10 -> mã hợp lệ).

## 4. Chi phí chép chuỗi khi cắt `text[1:]`

- Trong Python, chuỗi là kiểu bất biến (`immutable`), nên mỗi lần cắt `text[1:]` đều tạo ra một chuỗi mới và chép toàn bộ các ký tự còn lại.
- Với chuỗi dài $n$ ký tự: tầng 1 chép $n - 1$ ký tự, tầng 2 chép $n - 2$ ký tự, ..., tầng $n - 1$ chép $1$ ký tự.
- Tổng số ký tự phải chép:
  $$(n - 1) + (n - 2) + \dots + 1 = \frac{n(n - 1)}{2}$$
- Chưa kể mỗi bước ghép `first_char.upper() + rest_clean` khi quay lên cũng tạo chuỗi mới và chép thêm tối đa $\frac{n(n + 1)}{2}$ ký tự nữa.
- **Big-O thời gian**: **O(n²)** (với mã vận đơn ngắn khoảng 12–20 ký tự thì rất nhỏ và chạy tức thì, nhưng với chuỗi dài hàng chục nghìn ký tự thì vừa chậm vừa chạm giới hạn đệ quy).
