# Phân tích và thiết kế: lịch suất chiếu CGV

## 1. Input / Output

| Chức năng | Dữ liệu nhập (kiểu) | Kết quả in ra khi hợp lệ | Thông báo trong các bẫy |
|---|---|---|---|
| 1 (menu phụ) | `criterion` (`"1"`, `"2"`, `"3"`) | Từng dòng `<stt>. <mã> \| <giờ> \| P<phòng> \| <phim> \| <ghế> ghế` xếp đúng tiêu chí | `Lỗi: Tiêu chí phải là 1, 2 hoặc 3` |
| 2 | `code` (str), `seats_text` (str -> int 1..ghế trống) | `Đã đặt vé suất <MÃ>, còn <n> ghế` | `Lỗi: Không có suất <MÃ>`, `Lỗi: Suất <MÃ> đã hết vé`, `Lỗi: Số vé phải từ 1 đến <ghế trống>` |
| 3 | Không có | Các suất còn ghế (`seats > 0`) xếp theo tiêu chí 1 | Không còn suất nào: `Không còn suất nào còn vé.` |
| 4 | Không có | `Tạm biệt!` và thoát | Không có |
| Menu chính | `choice` (`"1"`..`"4"`) | Điều hướng chức năng 1-4 | `Lựa chọn không hợp lệ, vui lòng nhập số từ 1 đến 4.` |

## 2. Luồng chương trình

1. Khởi tạo lịch mẫu 6 suất chiếu bằng `make_shows()`.
2. Lặp vô hạn:
   - In menu chính (`show_menu()`), đọc lựa chọn `choice`.
   - `1`: in menu phụ 3 tiêu chí, đọc `criterion`, gọi `sort_shows(shows, criterion)` dùng 1 lần `sorted(..., key=...)` với khóa tuple, in bằng `show_rows()`.
   - `2`: đọc mã suất và số vé, gọi `book(shows, code, seats_text)` kiểm tra mã tồn tại, còn vé và số vé hợp lệ rồi trừ số ghế trống.
   - `3`: gọi `still_open(shows)` lọc các suất có `show[4] > 0` và xếp theo tiêu chí `"1"`, in bằng `show_rows()`.
   - `4`: in `Tạm biệt!` và `break`.
   - Khác: in `Lựa chọn không hợp lệ, vui lòng nhập số từ 1 đến 4.`.

## 3. Khóa tuple của ba tiêu chí, chạy tay tiêu chí 2

Với mỗi suất `s = [mã, phim, giờ, phòng, ghế trống]`:
- **Tiêu chí 1 (giờ chiếu)**: `(s[2], s[3])` → `(giờ, phòng)`.
- **Tiêu chí 2 (nhiều ghế trống nhất)**: `(-s[4], s[2], s[3])` → `(-ghế trống, giờ, phòng)`.
- **Tiêu chí 3 (tên phim)**: `(s[1], s[2])` → `(phim, giờ)`.

**Cách Python so sánh hai tuple**: so sánh **theo thứ tự từ điển (từ trái sang phải)** — so phần tử đầu tiên trước; chỉ khi phần tử đầu bằng nhau mới so tiếp phần tử thứ hai, bằng nhau nữa mới so phần tử thứ ba.

**Chạy tay tiêu chí 2 trên 6 suất mẫu:**

| Suất | Dữ liệu | Khóa `(-ghế trống, giờ, phòng)` | Thứ tự sau khi xếp tăng dần theo khóa |
|---|---|---|---|
| `S01` | Lật Mặt 8, 19:30, P3, 42 | `(-42, "19:30", 3)` | 5 |
| `S02` | Doraemon, 09:15, P1, 120 | `(-120, "09:15", 1)` | 1 |
| `S03` | Lật Mặt 8, 09:15, P2, 42 | `(-42, "09:15", 2)` | 3 |
| `S04` | Mai, 21:50, P1, 0 | `(0, "21:50", 1)` | 6 |
| `S05` | Doraemon, 14:00, P2, 80 | `(-80, "14:00", 2)` | 2 |
| `S06` | Mai, 19:30, P1, 42 | `(-42, "19:30", 1)` | 4 |

-> Kết quả tiêu chí 2: **`S02, S05, S03, S06, S01, S04`**.

## 4. Vì sao reverse=True sai

Nếu viết `sorted(shows, key=lambda s: (s[4], s[2], s[3]), reverse=True)`:
- `reverse=True` đảo ngược chiều so sánh của **toàn bộ tuple**, tức là xếp **ghế trống giảm, giờ giảm (muộn trước!), và phòng giảm (phòng lớn trước!)**.
- Ở nhóm 3 suất cùng 42 ghế:
  - Khóa: `S01 = (42, "19:30", 3)`, `S06 = (42, "19:30", 1)`, `S03 = (42, "09:15", 2)`.
  - Với `reverse=True`, thứ tự sai thu được là: **`S01 (19:30, P3) → S06 (19:30, P1) → S03 (09:15, P2)`** — ngược hoàn toàn cả giờ lẫn phòng so với yêu cầu đúng **`S03 (09:15, P2) → S06 (19:30, P1) → S01 (19:30, P3)`**.

## 5. Big-O, sorted và list.sort()

- **Big-O của `sort_shows`**:
  - **Thời gian**: **O(n log n)** (một lần `sorted` dùng Timsort; 20.000 suất chạy chỉ mất vài chục mili-giây).
  - **Bộ nhớ phụ**: **O(n)** (lưu danh sách mới và mảng tạm của Timsort).
- **Vì sao `sorted()` trả list mới còn `list.sort()` trả `None`?**
  - `sorted(iterable, ...)` là hàm dựng sẵn hoạt động trên mọi iterable và **không làm thay đổi** dữ liệu gốc, nên tạo và **trả về một list mới**.
  - `list.sort()` là phương thức của `list` dùng để sắp xếp **tại chỗ** (in-place, sửa trực tiếp chính list đó). Theo quy ước thiết kế của Python, các phương thức biến đổi tại chỗ (như `sort`, `append`, `reverse`) trả về **`None`** để nhắc lập trình viên rằng đối tượng gốc vừa bị thay đổi trực tiếp chứ không tạo bản sao mới.
