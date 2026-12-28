# Phân tích lỗi: máy gom đơn đứng yên khi tra mã tuyến

## 1. Chạy tay find_route(routes, "TD-11"), giới hạn 5 vòng

`routes = ["BT-02", "Q1-01", "Q1-07", "Q3-02", "TD-05", "TD-11"]` (chỉ số `0..5`):

| Vòng | `lo` | `hi` | `mid` | `routes[mid]` | Quyết định | Độ dài đoạn (`hi - lo + 1`) sau vòng |
|---|---|---|---|---|---|---|
| 1 | `0` | `5` | `2` | `"Q1-07"` | `"Q1-07" < "TD-11"` → `lo = 2` | `4` (`[2..5]`) |
| 2 | `2` | `5` | `3` | `"Q3-02"` | `"Q3-02" < "TD-11"` → `lo = 3` | `3` (`[3..5]`) |
| 3 | `3` | `5` | `4` | `"TD-05"` | `"TD-05" < "TD-11"` → `lo = 4` | `2` (`[4..5]`) |
| 4 | `4` | `5` | `4` | `"TD-05"` | `"TD-05" < "TD-11"` → `lo = 4` | **`2` (không đổi!)** |
| 5 | `4` | `5` | `4` | `"TD-05"` | `"TD-05" < "TD-11"` → `lo = 4` | **`2` (lặp vô hạn!)** |

## 2. Câu hỏi soát lỗi trả lời "không"

- **Câu hỏi 3**: *"Đoạn tìm kiếm có ngắn đi ít nhất một phần tử sau mỗi vòng chưa tìm thấy không?"* → trả lời **"Không"**.
- **Bắt đầu từ vòng 4** (khi đoạn chỉ còn 2 phần tử `lo = 4, hi = 5`): vì chia nguyên làm tròn xuống nên `mid = (4 + 5) // 2 = 4 == lo`.
- **Dòng lệnh gây ra**: dòng 10 viết **`lo = mid`** (gán lại `lo = 4`), khiến `lo` và `hi` giữ nguyên mãi mãi và không bao giờ xét tới `routes[5] = "TD-11"`. Phải sửa thành **`lo = mid + 1`**.

## 3. Lỗi thứ hai (tra AA-00)

Nếu **chỉ sửa** dòng 10 thành `lo = mid + 1` và giữ nguyên dòng 12 (`hi = mid`), chạy tay `find_route(routes, "AA-00")`:

| Vòng | `lo` | `hi` | `mid` | `routes[mid]` | Quyết định | Độ dài đoạn sau vòng |
|---|---|---|---|---|---|---|
| 1 | `0` | `5` | `2` | `"Q1-07"` | `"Q1-07" > "AA-00"` → `hi = 2` | `3` (`[0..2]`) |
| 2 | `0` | `2` | `1` | `"Q1-01"` | `"Q1-01" > "AA-00"` → `hi = 1` | `2` (`[0..1]`) |
| 3 | `0` | `1` | `0` | `"BT-02"` | `"BT-02" > "AA-00"` → `hi = 0` | `1` (`[0..0]`) |
| 4 | `0` | `0` | `0` | `"BT-02"` | `"BT-02" > "AA-00"` → `hi = 0` | **`1` (lặp vô hạn!)** |

- **Hàm vẫn không dừng!** Khi đoạn chỉ còn 1 phần tử (`lo = hi = 0`), `mid = 0 == hi`, dòng 12 (**`hi = mid`**) giữ nguyên `hi = 0`, khiến `lo <= hi` luôn đúng.
- **Dòng lỗi thứ hai**: dòng 12 (`hi = mid`), phải sửa thành **`hi = mid - 1`**.

## 4. Vì sao Q1-07, BT-02, Q1-01 không bị treo

- **`Q1-07`** (chỉ số `2`): trúng ngay ở **vòng 1** (`lo=0, hi=5, mid=2`) → trả về `2` ngay lập tức.
- **`BT-02`** (chỉ số `0`): vòng 1 `hi=2`, vòng 2 `hi=1`, vòng 3 `mid=0` **trúng `BT-02`** và `return 0` trước khi rơi vào trạng thái kẹt ở `lo=hi=0`.
- **`Q1-01`** (chỉ số `1`): vòng 1 `hi=2`, vòng 2 `mid=(0+2)//2=1` **trúng `Q1-01`** và `return 1` trước khi đoạn co về 2 phần tử cuối hay 1 phần tử không khớp.

## 5. Vì sao hàm sau khi sửa luôn dừng

Gọi độ dài đoạn tìm kiếm ở đầu mỗi vòng là $L = hi - lo + 1 \ge 1$ (vì điều kiện lặp là `lo <= hi`). Vì $lo \le mid \le hi$:
- Nếu `routes[mid] == route`: hàm `return mid` và **dừng ngay**.
- Nếu `routes[mid] < route`: đặt `lo_mới = mid + 1`. Vì `mid >= lo` nên `lo_mới >= lo + 1`, độ dài đoạn mới $hi - lo_{mới} + 1 \le L - 1$ (**giảm ít nhất 1**, thực tế giảm ít nhất một nửa).
- Nếu `routes[mid] > route`: đặt `hi_mới = mid - 1`. Vì `mid <= hi` nên `hi_mới <= hi - 1`, độ dài đoạn mới $hi_{mới} - lo + 1 \le L - 1$ (**giảm ít nhất 1**).

Vì $L$ là số nguyên dương giảm chặt sau mỗi vòng không tìm thấy, sau hữu hạn bước $L$ chắc chắn trở thành $\le 0$ (tức `lo > hi`), vòng `while` thoát và trả về `None`.

## 6. Số vòng nhiều nhất với 500 tuyến

- Mỗi vòng chưa tìm thấy chia đôi kích thước đoạn tìm kiếm (làm tròn xuống `L // 2`):
  `500 → 250 → 125 → 62 → 31 → 15 → 7 → 3 → 1 → 0`.
- Số vòng tối đa là $\lfloor \log_2(500) \rfloor + 1 = 8 + 1 =$ **`9` vòng** (vì $2^8 = 256 \le 500 < 512 = 2^9$).

## 7. Độ phức tạp

- **Thời gian**: **O(log n)** trong trường hợp xấu nhất và trung bình (tốt nhất O(1) khi trúng ngay giữa).
- **Bộ nhớ phụ**: **O(1)** — chỉ dùng ba biến số nguyên `lo`, `hi`, `mid`, không tạo lát cắt list hay gọi đệ quy.

## 8. Bộ dữ liệu thử

| Dữ liệu | Kết quả mong đợi | Kết quả sau khi sửa |
|---|---|---|
| List rỗng: `find_route([], "Q1-01")` | `None` | `None` |
| Một tuyến: `find_route(["Q1-01"], "AA-00")` / `"ZZ-99"` | `None` / `None` | `None` / `None` |
| Hai tuyến `["Q1-01", "Q1-07"]`: tìm `"Q1-01"` / `"Q1-07"` | `0` / `1` | `0` / `1` |
| Tuyến đầu trên 6 tuyến mẫu: `find_route(routes, "BT-02")` | `0` | `0` |
| Tuyến cuối trên 6 tuyến mẫu: `find_route(routes, "TD-11")` | `5` | `5` |
| Mã không có: `find_route(routes, "Q2-04")` / `"AA-00"` | `None` / `None` | `None` / `None` |
