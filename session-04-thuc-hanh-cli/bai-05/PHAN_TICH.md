# Phân tích và thiết kế: lịch sử ví ZaloPay

## 1. Input / Output

| Chức năng | Dữ liệu nhập (kiểu) | Kết quả in ra khi hợp lệ | Thông báo trong các bẫy |
|---|---|---|---|
| 1 | Không có | `Số dư: <tiền> (tính bằng <đệ quy/vòng lặp>, <n> giao dịch)`; khi `n <= 500` in thêm `Khoản chi lớn nhất: <mã> <tiền>` (hoặc `Chưa có khoản chi nào.`) | Lịch sử dài (> 500 giao dịch): tự động chuyển sang vòng lặp, không gặp `RecursionError` |
| 2 | `kind_text` (str: `"NAP"`/`"CHI"`), `amount_text` (str -> int > 0) | `Đã ghi <MÃ>. Số dư: <tiền>` | `Lỗi: Loại phải là NAP hoặc CHI`, `Lỗi: Số tiền phải là số nguyên dương`, `Lỗi: Số dư không đủ: còn <tiền>` |
| 3 | Không có | `Đã nạp lịch sử <n> giao dịch.` | Nạp thêm 20.000 giao dịch giả lập vào dữ liệu mẫu |
| 4 | Không có | Bảng `n \| đệ quy (ms) \| vòng lặp (ms)` với `n = 200, 400, 800` và `Đệ quy với 5000 giao dịch: gặp RecursionError` | Bắt `RecursionError` trong `recursion_fails`, chương trình không dừng |
| Menu | `choice` (str, `"1"`..`"5"`) | Gọi chức năng 1-4; chọn `5` in `Đã đăng xuất ví. Tạm biệt!` và thoát | `Lựa chọn không hợp lệ, vui lòng nhập số từ 1 đến 5.` |

## 2. Luồng chương trình

1. Khởi tạo lịch sử mẫu bằng `make_txs()`.
2. Lặp vô hạn:
   - In menu chính (`show_menu()`), đọc lựa chọn `choice`.
   - Nếu `choice == "1"`: gọi `summary(txs)` -> dùng `balance(txs)` (tự chọn `net_rec` nếu `len(txs) <= 500`, ngược lại `net_loop`) và nếu dùng đệ quy thì tìm thêm `largest_spend(txs)`.
   - Nếu `choice == "2"`: đọc loại và số tiền, gọi `add_tx` trong `try/except ValueError`; kiểm tra loại, số tiền dương, số dư đủ khi `CHI`, sinh mã `ZPxxx` và thêm vào cuối lịch sử.
   - Nếu `choice == "3"`: nạp lịch sử giả lập dài `txs = make_txs() + make_big_txs(20000)` và in số giao dịch.
   - Nếu `choice == "4"`: gọi `benchmark_menu()` đo thời gian bằng `timeit` trên `200, 400, 800` và thử `recursion_fails(5000)`.
   - Nếu `choice == "5"`: in `Đã đăng xuất ví. Tạm biệt!` và `break`.
   - Ngược lại: in `Lựa chọn không hợp lệ, vui lòng nhập số từ 1 đến 5.` và hỏi lại.

## 3. Call stack của net_rec

Hình call stack với 3 giao dịch (tại thời điểm sâu nhất khi chạm cơ sở `i = 3`):

```plaintext
┌────────────────────────────────────────────────────────┐
│ net_rec(txs, i=3)  -> gặp cơ sở i >= 3, trả về 0      │  (đỉnh stack)
├────────────────────────────────────────────────────────┤
│ net_rec(txs, i=2)  -> chờ delta(txs[2]) + kết quả i=3 │
├────────────────────────────────────────────────────────┤
│ net_rec(txs, i=1)  -> chờ delta(txs[1]) + kết quả i=2 │
├────────────────────────────────────────────────────────┤
│ net_rec(txs, i=0)  -> chờ delta(txs[0]) + kết quả i=1 │  (đáy stack)
└────────────────────────────────────────────────────────┘
```

Số khung cùng lúc với n giao dịch, bộ nhớ phụ:
- Tại thời điểm chạm trường hợp cơ sở (`i = n`), trên call stack có đồng thời **`n + 1` khung ngăn xếp** (từ `i = 0` đến `i = n`).
- Dù không cắt list, mỗi khung vẫn lưu biến cục bộ, tham chiếu và địa chỉ trả về nên **bộ nhớ phụ là O(n)**.

`sys.getrecursionlimit()` trên máy của bạn: **`1000`**
- Vì giới hạn độ sâu call stack mặc định của Python là `1000` khung, khi lịch sử có `5.000` giao dịch cần tới `5.001` khung đồng thời nên Python dừng ngay và ném lỗi `RecursionError: maximum recursion depth exceeded`.

## 4. Đệ quy và vòng lặp

Phiên bản Python, máy đo: Python 3.13.9, macOS 15.7.1 (Apple Silicon arm64).

| n | Đệ quy (ms) | Vòng lặp (ms) |
|---|---|---|
| 200 | 0.025 | 0.008 |
| 400 | 0.053 | 0.017 |
| 800 | 0.113 | 0.036 |

| Tiêu chí | Đệ quy | Vòng lặp |
|---|---|---|
| Thời gian | O(n), nhưng chậm hơn khoảng 3 lần do chi phí tạo/hủy khung gọi hàm ở mỗi bước. | O(n), nhanh hơn đáng kể vì chỉ cộng dồn trực tiếp trong một khung hàm duy nhất. |
| Bộ nhớ phụ | O(n) trên call stack (giữ `n + 1` khung đồng thời). | O(1) (chỉ cần đúng 1 biến tổng `total`). |
| An toàn với lịch sử dài | Không an toàn: vượt ~1.000 giao dịch sẽ báo `RecursionError` (ví dụ 5.000 giao dịch gặp lỗi). | Hoàn toàn an toàn: chạy mượt với 20.000 hay 100.000+ giao dịch mà không tràn stack. |

**Vì sao không tăng giới hạn đệ quy (`sys.setrecursionlimit`)**:
1. Giới hạn của Python tồn tại để bảo vệ **ngăn xếp C (C stack)** của hệ điều hành; đặt quá cao có thể khiến tiến trình bị tràn bộ nhớ stack thật và sập đột ngột (segmentation fault) mà Python không kịp bắt lỗi.
2. Không có một ngưỡng cố định nào đủ cho tương lai: hôm nay cửa hàng có 20.000 giao dịch, sang năm có thể lên 500.000 hoặc hàng triệu giao dịch; việc chạy vòng lặp O(1) bộ nhớ giải quyết triệt để vấn đề mà còn nhanh hơn ~3 lần.
