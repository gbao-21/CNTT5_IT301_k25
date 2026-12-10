# Phân tích và thiết kế: đặt cọc CellphoneS

## 1. Input / Output

| Chức năng | Dữ liệu nhập (kiểu) | Kết quả in ra khi hợp lệ | Thông báo trong các bẫy |
|---|---|---|---|
| 1 (2 cách xem) | `sub_choice` (`"1"`, `"2"`); mục `2` nhập thêm `start_text` (str -> int trong 1..n) | `1`: `<to_text()>` và `Tổng: <n> khách`; `2`: tối đa 3 dòng `<vị trí>. <mã>` | Menu phụ sai: `Lựa chọn không hợp lệ.`; danh sách rỗng: `Lỗi: Danh sách đặt cọc đang trống`; vị trí sai: `Lỗi: Vị trí phải là số nguyên` hoặc `Lỗi: Vị trí phải từ 1 đến <n>` |
| 2 | `code_text` (str, `KH` + 3 chữ số) | `Đã nhận cọc của <MÃ>, vị trí <n>.` | `Lỗi: Mã khách phải có dạng KH và 3 chữ số`, `Lỗi: Khách <MÃ> đã có trong danh sách` |
| 3 | `code_text` (str), `pos_text` (str -> int trong 1..n+1) | `Đã chèn <MÃ> vào vị trí <p>.` | Kiểm tra mã trước, vị trí sau: lỗi của `check_code` hoặc `Lỗi: Vị trí phải là số nguyên`, `Lỗi: Vị trí phải từ 1 đến <n+1>` |
| 4 | `pos_text` (str -> int trong 1..n) | `Đã hủy suất của <MÃ> (vị trí <p>).` | `Lỗi: Danh sách đặt cọc đang trống`, `Lỗi: Vị trí phải là số nguyên`, `Lỗi: Vị trí phải từ 1 đến <n>` |
| Menu chính | `choice` (`"1"`..`"5"`) | Gọi chức năng 1-4; chọn `5` in `Đã lưu danh sách đặt cọc. Tạm biệt!` và thoát | `Lựa chọn không hợp lệ, vui lòng nhập số từ 1 đến 5.` |

## 2. Luồng chương trình

1. Khởi tạo danh sách mẫu `KH101`..`KH105` bằng `make_list()`.
2. Lặp vô hạn:
   - In menu chính (`show_menu()`), đọc lựa chọn `choice`.
   - `1`: in menu phụ; `1` in toàn bộ (`to_text()`) và tổng số khách; `2` đọc vị trí bắt đầu, gọi `page(customers, start_text)` in tối đa 3 khách.
   - `2`: đọc mã khách, gọi `deposit(customers, code_text)` (kiểm tra dạng và trùng mã rồi `add_last`).
   - `3`: đọc mã khách và vị trí, gọi `prioritize(customers, code_text, pos_text)` (kiểm tra mã trước, vị trí trong `1..n+1` sau, rồi `insert_at(pos - 1, code)`).
   - `4`: đọc vị trí hủy, gọi `cancel_at(customers, pos_text)` (kiểm tra rỗng, kiểm tra vị trí `1..n`, rồi `remove_at(pos - 1)`).
   - `5`: in `Đã lưu danh sách đặt cọc. Tạm biệt!` và `break`.
   - Khác: in `Lựa chọn không hợp lệ, vui lòng nhập số từ 1 đến 5.`.

## 3. Sơ đồ con trỏ khi chèn, hủy

1. **Chèn vào vị trí 1 (`index = 0`, ví dụ chèn `X` trước `A -> B`):**
   - `X.next = head` (`A`); đổi **`head = X`** (nếu danh sách rỗng trước đó thì đổi cả **`tail = X`**).
   ```plaintext
   head (mới)          tail
    |                   |
    X -> A -> B -> None
   ```

2. **Chèn vào giữa (ví dụ chèn `C` vào `index = 2` của `A -> B -> D`):**
   - Duyệt tới `previous = B` (`index - 1 = 1`); đặt `C.next = B.next` (`D`), đổi **`B.next = C`**. Không đổi `head`, `tail`.
   ```plaintext
   head                 tail
    |                    |
    A -> B -> C -> D -> None
   ```

3. **Chèn vào cuối vị trí `n + 1` (`index = n`, ví dụ chèn `E` sau `D`):**
   - Duyệt tới `previous = D` (`tail`); đặt `E.next = None`, đổi **`D.next = E`** và đổi **`tail = E`** (vì `E.next is None`).
   ```plaintext
   head                      tail (mới)
    |                         |
    A -> B -> C -> D -> E -> None
   ```

4. **Hủy ở vị trí cuối `n` (`index = n - 1`, ví dụ hủy `E`):**
   - Duyệt tới `previous = D` (`index - 1`); đổi **`D.next = None`** và lùi **`tail = D`** (vì node bị xóa chính là `tail`). Nếu hủy node duy nhất (`index = 0` và `head` thành `None`) thì cả `head` và `tail` cùng về `None`.
   ```plaintext
   head                 tail (lùi về D)
    |                    |
    A -> B -> C -> D -> None
   ```

## 4. Số node đi qua và Big-O

Gọi $k$ là chỉ số 0-based ($0 \le k \le n$), $n$ là số khách hiện có:

| Phương thức | Số node đi qua (vị trí k) | Big-O |
|---|---|---|
| `get(k)` | Đi qua $k$ bước (từ `head` tới node thứ $k$) | **O(n)** (tốt nhất O(1) khi $k = 0$) |
| `insert_at(k, value)` | Với $k = 0$: 0 bước (đổi `head` trực tiếp); với $k > 0$: đi qua $k - 1$ bước tới node đứng trước rồi nối con trỏ | **O(n)** (tốt nhất O(1) khi $k = 0$) |
| `remove_at(k)` | Với $k = 0$: 0 bước; với $k > 0$: đi qua $k - 1$ bước tới node đứng trước rồi bỏ qua node thứ $k$ | **O(n)** (tốt nhất O(1) khi $k = 0$) |
| `page(customers, start)` | Đếm `count()` qua $n$ node + đi tới `start` ($k$ bước) + đọc tối đa `PAGE_SIZE = 3` node | **O(n)** |

## 5. So với list Python

- **Chèn ở vị trí 1 (`index = 0`)**:
  - **Danh sách liên kết đơn (`PreorderList.insert_at(0, x)`)**: chỉ tạo 1 node mới và gán `node.next = head`, `head = node` — tốn **O(1)** (không dịch chuyển bất kỳ phần tử nào).
  - **List Python (`list.insert(0, x)`)**: phải dồn toàn bộ $n$ tham chiếu hiện có sang phải 1 ô — tốn **O(n)**.
- **Ngược lại, truy cập trực tiếp phần tử thứ `k` (`get(k)`)**:
  - **List Python (`a[k]`)**: truy cập ngẫu nhiên theo chỉ số chỉ tốn **O(1)**.
  - **Danh sách liên kết đơn**: phải đi tuần tự từ `head` qua $k$ liên kết — tốn **O(k)** (xấu nhất **O(n)**).
