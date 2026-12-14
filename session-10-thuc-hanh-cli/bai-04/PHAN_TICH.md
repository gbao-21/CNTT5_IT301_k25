# Phân tích và thiết kế: Quay lại, Tiến tới VnExpress

## 1. Input / Output

| Chức năng | Dữ liệu nhập (kiểu) | Kết quả in ra khi hợp lệ | Thông báo trong các bẫy |
|---|---|---|---|
| 1 | Không có | `Đang đọc: <MÃ>` | Mặc định ban đầu: `Đang đọc: A100` |
| 2 | `code_text` (str, `A` + 3 chữ số) | `Đang đọc: <MÃ>` | `Lỗi: Mã bài phải có dạng A và 3 chữ số`, `Lỗi: Bạn đang đọc bài <MÃ>` |
| 3 | Không có | `Đang đọc: <MÃ>` | Không có bài quay lại: `Lỗi: Không có bài để quay lại` |
| 4 | Không có | `Đang đọc: <MÃ>` | Không có bài tiến tới: `Lỗi: Không có bài để tiến tới` |
| 5 (menu phụ) | `sub_choice` (`"1"`, `"2"`) | `Quay lại: <mã1>, ...` hoặc `Tiến tới: <mã1>, ...` (bài tới trước đứng trước) | Lịch sử rỗng in `(trống)`; menu phụ sai: `Lựa chọn không hợp lệ.` |
| Menu chính | `choice` (`"1"`..`"6"`) | Điều hướng chức năng 1-5; chọn `6` in `Cảm ơn bạn đã đọc VnExpress!` và thoát | `Lựa chọn không hợp lệ, vui lòng nhập số từ 1 đến 6.` |

## 2. Luồng chương trình

1. Khởi tạo `reader = Reader()` (`current = "A100"`, `back = deque(maxlen=5)`, `forward = []`).
2. Lặp vô hạn:
   - In menu chính (`show_menu()`), đọc lựa chọn `choice`.
   - `1`: in `Đang đọc: {reader.current}`.
   - `2`: đọc mã bài, gọi `visit(reader, code_text)`: chuẩn hóa bằng `check_code`, từ chối nếu trùng `current`, đẩy `current` vào `back`, xóa sạch `forward`, cập nhật `current`.
   - `3`: gọi `go_back(reader)`: kiểm tra `back` rỗng, đẩy `current` vào `forward`, `pop` bài mới nhất từ cuối `back` làm `current`.
   - `4`: gọi `go_forward(reader)`: kiểm tra `forward` rỗng, đẩy `current` vào `back`, `pop` đỉnh `forward` làm `current`.
   - `5`: in menu phụ; `1` lấy `history(reader, "back")`, `2` lấy `history(reader, "forward")` (đảo chiều bản sao, không sửa `back`/`forward`), rỗng in `(trống)`.
   - `6`: in `Cảm ơn bạn đã đọc VnExpress!` và `break`.
   - Khác: in thông báo lựa chọn menu chính không hợp lệ.

## 3. Trạng thái sau từng thao tác

| Thao tác | current | back (cũ -> mới) | forward (đáy -> đỉnh) |
|---|---|---|---|
| Khởi tạo | `A100` | `[]` | `[]` |
| Quay lại (lỗi) | `A100` | `[]` | `[]` |
| Mở `a201` | `A201` | `['A100']` | `[]` |
| Mở `A202` | `A202` | `['A100', 'A201']` | `[]` |
| Mở `A202` (lỗi) | `A202` | `['A100', 'A201']` | `[]` |
| Quay lại | `A201` | `['A100']` | `['A202']` |
| Quay lại | `A100` | `[]` | `['A202', 'A201']` |
| Tiến tới | `A201` | `['A100']` | `['A202']` |
| Mở `A305` | `A305` | `['A100', 'A201']` | `[]` *(đã xóa sạch)* |
| Mở `A306`, `A307`, `A308`, `A309` | `A309` | `['A201', 'A305', 'A306', 'A307', 'A308']` *(`A100` tự rơi ra)* | `[]` |

## 4. deque(maxlen) và Big-O

- **Vì sao xóa phần tử đầu list (`pop(0)`) mỗi lần đầy là chậm và dễ sai?**
  1. Với `list`, mỗi lần `pop(0)` phải dồn toàn bộ các phần tử còn lại sang trái (**O(M)** với $M$ là sức chứa giới hạn).
  2. Phải tự viết điều kiện kiểm tra độ dài và gọi `pop(0)` ở mọi nơi thêm vào `back` (`visit`, `go_forward`); nếu quên kiểm tra hoặc nhầm giữa `pop()` và `pop(0)` sẽ xóa nhầm bài vừa đọc (ở cuối) thay vì bài cũ nhất (ở đầu).
- **`deque(maxlen=5)` làm gì khi `append` lúc đã đủ 5 phần tử?**
  Khi `back` đã có đủ 5 phần tử, một lệnh `back.append(x)` sẽ **tự động loại bỏ phần tử ở đầu trái** (bài cũ nhất) rồi thêm `x` vào đầu phải (bài mới nhất) trong **O(1)** mà không cần code kiểm tra thủ công và không bao giờ xóa nhầm bài mới nhất.

| Thao tác | Big-O thời gian | Lý do |
|---|---|---|
| `visit(reader, text)` | **O(1)** (hoặc O(f) khi xóa `forward` có $f$ phần tử) | `back.append` O(1); `forward.clear()` dọn tham chiếu của danh sách tiến tới (O(f)). |
| `go_back(reader)` | **O(1)** | `forward.append` và `back.pop` đều ở đầu phải trong O(1). |
| `go_forward(reader)` | **O(1)** | `back.append` và `forward.pop` đều ở đầu phải trong O(1). |
| `history(reader, which)` | **O(k)** | Tạo list mới theo thứ tự ngược của $k$ phần tử (`k <= 5` với `back` nên O(1); với `forward` là O(f)). |
