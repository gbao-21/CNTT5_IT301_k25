# Phân tích và thiết kế: bảng giá Bách Hóa Xanh

## 1. Input / Output

| Chức năng | Dữ liệu nhập (kiểu) | Kết quả in ra khi hợp lệ | Thông báo trong các bẫy |
|---|---|---|---|
| 1 | Không có | Từng dòng `<stt>. <tên> - <giá> đ/kg` xếp giá tăng dần (cùng giá theo tên) | Bảng gốc vẫn giữ nguyên thứ tự nhập hàng |
| 2 | `name` (str), `price_text` (str -> int 1000..500000) | `Đã thêm <tên>` | `Lỗi: Tên mặt hàng không được để trống`, `Lỗi: Mặt hàng đã có: <tên>`, `Lỗi: Giá phải là số nguyên từ 1000 đến 500000` |
| 3 | `name` (str), `price_text` (str -> int 1000..500000) | `Đã đổi giá <tên>: <giá cũ> -> <giá mới>` | `Lỗi: Không có mặt hàng <tên>`, `Lỗi: Giá phải là số nguyên từ 1000 đến 500000` |
| 4 | `k_text` (str -> int 1..n) | `k` dòng rẻ nhất theo thứ tự tăng dần | `Lỗi: Số mặt hàng phải từ 1 đến <n>` |
| Menu | `choice` (str, `"1"`..`"5"`) | Điều hướng chức năng 1-4; chọn `5` in `Đang có <n> mặt hàng. Tạm biệt!` và thoát | `Lựa chọn không hợp lệ, vui lòng nhập số từ 1 đến 5.` |

## 2. Luồng chương trình

1. Khởi tạo danh sách 5 mặt hàng mẫu bằng `make_items()`.
2. Lặp vô hạn:
   - In menu chính (`show_menu()`), đọc lựa chọn `choice`.
   - `1`: gọi `sort_by_price(items)` xếp Selection sort trên bản chép sâu, in qua `show_rows()`.
   - `2`: đọc tên và giá, gọi `add_item(items, name, price_text)` trong `try/except ValueError`.
   - `3`: đọc tên và giá mới, gọi `update_price(items, name, price_text)` trong `try/except ValueError`.
   - `4`: đọc `k`, gọi `cheapest(items, k_text)` lấy `k` phần tử đầu của bảng đã xếp, in qua `show_rows()`.
   - `5`: in `Đang có {len(items)} mặt hàng. Tạm biệt!` và `break`.
   - Khác: in thông báo lựa chọn không hợp lệ.

## 3. Selection sort trên bản chép: giải thuật, lưu đồ, chạy tay

**Giải thuật từng bước:**
- **B1**: Chép sâu từng cặp `[tên, giá]` sang list mới `copied = [pair[:] for pair in items]`, đặt `n = len(copied)`.
- **B2**: Với `i` chạy từ `0` đến `n - 2`:
  - Đặt `min_idx = i`.
  - Với `j` chạy từ `i + 1` đến `n - 1`: nếu `(copied[j][1], copied[j][0]) < (copied[min_idx][1], copied[min_idx][0])` thì cập nhật `min_idx = j`.
  - Nếu `min_idx != i`, hoán đổi `copied[i]` và `copied[min_idx]`.
- **B3**: Trả về `copied`.

**Lưu đồ:**

```mermaid
flowchart TD
    A["Bắt đầu: copied = [pair[:] for pair in items], i = 0"] --> B{"i < n - 1?"}
    B -- Không --> Z["Trả về copied"]
    B -- Có --> C["min_idx = i, j = i + 1"]
    C --> D{"j < n?"}
    D -- Có --> E{"(giá_j, tên_j) < (giá_min, tên_min)?"}
    E -- Có --> F["min_idx = j"]
    E -- Không --> G["j = j + 1"]
    F --> G
    G --> D
    D -- Không --> H["Hoán đổi copied[i] và copied[min_idx]; i = i + 1"]
    H --> B
```

**Chạy tay trên 5 mặt hàng mẫu:**
Ban đầu: `[("Cải ngọt", 18000), ("Cà chua", 25000), ("Hành lá", 8000), ("Khoai tây", 32000), ("Cà rốt", 22000)]`

| Lượt `i` | Nhỏ nhất tìm được (`min_idx`) | Danh sách sau khi đổi chỗ |
|---|---|---|
| `i = 0` | `Hành lá (8000)` tại `2` | `[Hành lá 8000, Cà chua 25000, Cải ngọt 18000, Khoai tây 32000, Cà rốt 22000]` |
| `i = 1` | `Cải ngọt (18000)` tại `2` | `[Hành lá 8000, Cải ngọt 18000, Cà chua 25000, Khoai tây 32000, Cà rốt 22000]` |
| `i = 2` | `Cà rốt (22000)` tại `4` | `[Hành lá 8000, Cải ngọt 18000, Cà rốt 22000, Khoai tây 32000, Cà chua 25000]` |
| `i = 3` | `Cà chua (25000)` tại `4` | `[Hành lá 8000, Cải ngọt 18000, Cà rốt 22000, Cà chua 25000, Khoai tây 32000]` |

## 4. Số phép so sánh

- Với $n$ mặt hàng, vòng trong luôn chạy $(n - 1) + (n - 2) + \dots + 1 = \frac{n(n - 1)}{2}$ lần (**O(n²)**). Với 5 mặt hàng mẫu là `10` phép so sánh; với 2.000 mặt hàng là `1.999.000` phép so sánh.
- **Vì sao Selection sort tốn như nhau dù bảng đã gần xếp xong?** Vì ở mỗi lượt `i`, để chắc chắn tìm được phần tử nhỏ nhất trong đoạn `[i..n-1]`, thuật toán luôn phải quét hết toàn bộ phần chưa xếp mà không có cơ chế dừng sớm như Bubble sort có cờ hay Insertion sort.

## 5. Chép từng cặp

- Nếu chỉ chép nông list ngoài (`copied = items[:]`), thì `copied` và `items` vẫn trỏ tới **cùng các list con `[tên, giá]`** bên trong.
- Khi sau đó người dùng gọi `update_price(items, "Cà chua", "7000")` làm thay đổi `items[1][1] = 7000`, giá của `"Cà chua"` trong bảng `copied` đã lấy ra trước đó cũng bị biến đổi theo (khiến bản chụp bảng giá cũ bị sai lệch và không còn tăng dần).
- Chép sâu từng cặp `[pair[:] for pair in items]` tách biệt hoàn toàn dữ liệu giữa bảng gốc và bảng đã xếp.
