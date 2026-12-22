# Phân tích lỗi: bảng Flash Sale

## 1. Chạy tay thêm 89

Ban đầu `board = [49, 79, 99, 99, 149]`. Sau `board.append(89)`: `[49, 79, 99, 99, 149, 89]`, `j = 4`:

| `j` | So sánh (`j > 0 and board[j] >= 89`) | Dịch? | `board` sau bước |
|---|---|---|---|
| `4` | `4 > 0` và `149 >= 89` (`True`) | Có (`board[5] = 149`, `j -> 3`) | `[49, 79, 99, 99, 149, 149]` |
| `3` | `3 > 0` và `99 >= 89` (`True`) | Có (`board[4] = 99`, `j -> 2`) | `[49, 79, 99, 99, 99, 149]` |
| `2` | `2 > 0` và `99 >= 89` (`True`) | Có (`board[3] = 99`, `j -> 1`) | `[49, 79, 99, 99, 99, 149]` |
| `1` | `1 > 0` và `79 >= 89` (`False`) | Dừng vòng lặp | `[49, 79, 99, 99, 99, 149]` |

- Đặt giá mới vào `board[j + 1] = board[2] = 89` → `[49, 79, 89, 99, 99, 149]`.
- Dòng `return j` trả về **`1`** (ô ngay trước `89`, bị lệch 1 ô so với vị trí đúng là **`2`**).

## 2. Thêm 29

Khi thêm `29` vào `[49, 79, 89, 99, 99, 99, 149]`:
- Vòng dịch lần lượt dịch `149`, `99`, `99`, `99`, `89`, `79` sang phải khi `j = 6, 5, 4, 3, 2, 1`.
- Khi `j` giảm về **`0`**, điều kiện **`while j > 0`** trở thành `0 > 0` (**`False`**) nên vòng lặp **dừng ngay tại `j = 0`** mà **không hề xét `board[0]` (`49`)**.
- Do đó `49` không được dịch sang `board[1]`, và `29` bị đặt vào `board[0 + 1] = board[1]`, bị kẹt sau `49` (`[49, 29, 79, ...]`) làm bảng sai thứ tự.

## 3. Thêm 99 khi đã có hai món 99

Trên `[49, 79, 89, 99, 99, 149]` (hai món `99` cũ ở vị trí `3` và `4`):
- **Mã hiện tại**: điều kiện `board[j] >= price` (`>=`) dịch cả `149` (ô 5), `99` (ô 4) và `99` (ô 3) sang phải, rồi dừng ở `j = 2` (`89`). Món `99` mới bị đặt vào **vị trí `3`** (đứng **trước** cả hai món `99` cũ), và trả sai thành `2`.
- **Theo quy tắc của đề**: món mới phải đứng **sau** mọi món cùng giá đã có, tức là phải đặt vào **vị trí `5`** (sau hai món `99` ở ô 3 và ô 4).
- **Dòng gây khác biệt**: dòng 6 viết `board[j] >= price` thay vì **`board[j] > price`**.

## 4. Lỗi vị trí trả về

- **Dòng gây sai**: dòng 10 viết `return j` trong khi giá trị mới thực tế được đặt ở **`board[j + 1]`** (dòng 9), nên giá trị trả về luôn nhỏ hơn vị trí thật đúng 1 đơn vị. Cần sửa thành **`return j + 1`**.
- **Vì sao bảng trống trả về `-1`**: với `board = []`, sau `board.append(59)` thì `len(board) == 1` → `j = len(board) - 2 = -1`. Vòng `while` không chạy, `board[-1 + 1] = board[0] = 59`, nhưng `return j` lại trả về **`-1`** thay vì `j + 1 = 0`.

## 5. Danh sách lỗi và dữ liệu làm lộ

Có tất cả **3 lỗi**:

| Lỗi | Dòng | Dữ liệu nhỏ nhất làm lộ |
|---|---|---|
| Điều kiện biên `j > 0` (bỏ sót ô `0`, phải là `j >= 0`) | Dòng 6 | `board = [49]`, `price = 29` → ra `[49, 29]` thay vì `[29, 49]` |
| Điều kiện so sánh `board[j] >= price` (dịch cả phần tử bằng nhau, phải là `>`) | Dòng 6 | `board = [99]`, `price = 99` → chèn vào vị trí `0` thay vì vị trí `1` |
| Trả về `return j` thay vì `return j + 1` | Dòng 10 | `board = []`, `price = 59` → trả về `-1` thay vì `0` |

## 6. Số phép so sánh khi thêm một món

Với bảng đang có $n$ món ($n \ge 1$) đã xếp tăng dần:
- **Ít nhất**: **1 phép so sánh** — xảy ra khi món mới có giá **lớn hơn hoặc bằng món đắt nhất hiện có** (`price >= board[n - 1]`), kiểm tra `board[n - 1] > price` là `False` và dừng ngay (**O(1)**). *(Bảng rỗng $n = 0$: 0 phép so sánh.)*
- **Nhiều nhất**: **$n$ phép so sánh** — xảy ra khi món mới có giá **nhỏ hơn hẳn mọi món trong bảng** (`price < board[0]`), phải so sánh và dịch cả $n$ phần tử sang phải cho tới `j = -1` (**O(n)**).

## 7. So với xếp lại cả bảng

- **Chèn một lượt (`insert_sorted`)**: chỉ xử lý đúng phần tử mới ở cuối → tốn từ **1 đến $n$ phép so sánh** (tốt nhất O(1) khi thêm món đắt nhất, xấu nhất O(n) khi thêm món rẻ nhất).
- **Thêm vào cuối rồi chạy lại Insertion sort cho cả bảng** ($n + 1$ phần tử):
  - $n - 1$ lượt đầu trên phần đã xếp vẫn phải thực hiện thêm **`n - 1` phép so sánh** thừa (chỉ để xác nhận phần cũ đã xếp), cộng với `1..n` phép so sánh của lượt cuối cho phần tử mới → tổng **`n` đến `2n - 1` phép so sánh** (luôn ít nhất $n$ phép so sánh ngay cả trong trường hợp tốt nhất!).
  - Do đó `insert_sorted` tiết kiệm toàn bộ $n - 1$ phép so sánh thừa ở phần bảng đã xếp sẵn; đặc biệt khi món mới ở gần cuối bảng thì giảm từ O(n) xuống chỉ còn O(1).

## 8. Bộ dữ liệu thử

| Dữ liệu | `board` và vị trí mong đợi | Kết quả sau khi sửa |
|---|---|---|
| Bảng trống: `insert_sorted([], 59)` | `[59]`, vị trí `0` | `[59]`, vị trí `0` |
| Giá rẻ nhất: `insert_sorted([49, 79], 29)` | `[29, 49, 79]`, vị trí `0` | `[29, 49, 79]`, vị trí `0` |
| Giá đắt nhất: `insert_sorted([29, 49, 79], 199)` | `[29, 49, 79, 199]`, vị trí `3` | `[29, 49, 79, 199]`, vị trí `3` |
| Giá trùng: `insert_sorted([49, 99, 99, 149], 99)` | `[49, 99, 99, 99, 149]`, vị trí `3` | `[49, 99, 99, 99, 149]`, vị trí `3` |
| Giá ở giữa: `insert_sorted([49, 79, 99, 149], 89)` | `[49, 79, 89, 99, 149]`, vị trí `2` | `[49, 79, 89, 99, 149]`, vị trí `2` |
