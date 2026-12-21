# Phân tích lỗi: bảng tài xế tự mở rộng

## 1. Chạy tay kịch bản (mã hiện tại)

| Lệnh put | `_size` | `_capacity` | `load_factor()` | Gọi `_resize`? |
|---|---|---|---|---|
| 1 (`TX1001`) | 1 | 8 | 0 | Không |
| 2 (`TX1002`) | 2 | 8 | 0 | Không |
| 3 (`TX1003`) | 3 | 8 | 0 | Không |
| 4 (`TX1004`) | 4 | 8 | 0 | Không |
| 5 (`TX1005`) | 5 | 8 | 0 | Không |
| 6 (`TX1006`) | 6 | 8 | 0 | Không |
| 7 (`TX1007`) | 7 | 8 | 0 | Không |
| 8 (`TX1008`) | 24 | 32 | 0 | **Có (2 lần lồng nhau: 8 → 16 → 32)** |
| 9 (`TX1009`) | 25 | 32 | 0 | Không |
| 10 (`TX1010`) | 26 | 32 | 0 | Không |
| 11 (`TX1011`) | 27 | 32 | 0 | Không |
| 12 (`TX1012`) | 28 | 32 | 0 | Không |
| 13 (`TX1013`) | 29 | 32 | 0 | Không |

## 2. Phép chia trong load_factor và lần mở rộng đầu

- Trong mã hiện tại, `load_factor()` dùng phép chia lấy phần nguyên `self._size // self._capacity`.
- Khi `_size < _capacity` (từ tài xế 1 đến 7 trên bảng 8 ô), `_size // _capacity` luôn bằng **`0`**; chỉ khi `_size == _capacity` thì mới đạt **`1`**. Vì vậy `load_factor()` chỉ trả `0` hoặc `1` (không bao giờ trả các số thập phân như `0.75` hay `0.875`).
- Với điều kiện `>= 0.75`, bảng chỉ mở rộng lần đầu khi `load_factor()` nhảy từ `0` lên `1`, tức là ở **tài xế thứ 8** (`8 // 8 == 1 >= 0.75`) thay vì tài xế thứ 7.

## 3. put bên trong _resize

- Mỗi lệnh `self.put(pair[0], pair[1])` trong `_resize` thêm cặp vào bảng mới và tiếp tục tăng `self._size += 1` (dù không hề có tài xế mới nào được thêm vào!), đồng thời kiểm tra lại `if self.load_factor() >= 0.75: self._resize()`.
- Ở tài xế thứ 8, trước khi mở rộng `_size = 8`. Khi `_resize()` lần 1 chạy (`_capacity: 8 -> 16`), nó gọi `self.put` cho 8 cặp cũ, làm `_size` tăng dần từ `8` lên **`16`**.
- Đúng lúc chèn lại cặp thứ 8, `_size == 16` và `_capacity == 16` nên `16 // 16 == 1 >= 0.75`, khiến `put` lại **gọi lồng `_resize()` lần 2** (`_capacity: 16 -> 32`), và `_resize()` lần 2 tiếp tục gọi `self.put` cho 8 cặp đó làm `_size` tăng từ `16` lên **`24`**:

```plaintext
put("TX1008")  [_size: 7 -> 8, 8 // 8 == 1]
  └── _resize() #1  [_capacity: 8 -> 16]
        ├── put(cặp 1..7)  [_size: 8 -> 15]
        └── put(cặp 8)     [_size: 15 -> 16, 16 // 16 == 1]
              └── _resize() #2  [_capacity: 16 -> 32]
                    └── put(cặp 1..8)  [_size: 16 -> 24]
```

## 4. Chỉ sửa phép chia thì còn lỗi gì

Nếu chỉ sửa `//` thành `/` (giữ nguyên `_resize` gọi `self.put` và điều kiện `>= 0.75`), chạy lại kịch bản 13 tài xế cho kết quả:

```plaintext
Sau  6 tài xế: 32 ô, size 18, hệ số tải 0.5625
Sau  7 tài xế: 32 ô, size 19, hệ số tải 0.59375
Sau 13 tài xế: 64 ô, size 37, hệ số tải 0.578125
Tra đúng: 13/13
```

**Hai lỗi vẫn còn lại:**
1. `_resize` gọi `self.put` vẫn làm `_size` bị nhân lên sai lệch (6 tài xế nhưng `size = 18`, 13 tài xế nhưng `size = 37`) và kích hoạt mở rộng lồng nhau gây thừa ô (`64 ô` thay vì `32 ô`).
2. Điều kiện `>= 0.75` làm bảng 8 ô mở rộng sớm ngay ở tài xế thứ 6 (`6 / 8 = 0.75`) thay vì đợi vượt ngưỡng ở tài xế thứ 7.

## 5. > 0.75 hay >= 0.75

- Với `>= 0.75`: bảng 8 ô mở rộng ngay ở **tài xế thứ 6** (`6 / 8 = 0.75`), trái với đặc tả "lớn hơn 0,75" (phải mở rộng ở tài xế thứ 7).
- Với `1.000` tài xế (sau khi đã sửa `_resize` và `/`):
  - Dùng `> 0.75`: các mốc mở rộng là `7, 13, 25, 49, 97, 193, 385, 769` → số ô cuối cùng là **`2048`**.
  - Dùng `>= 0.75`: các mốc mở rộng là `6, 12, 24, 48, 96, 192, 384, 768` → số ô cuối cùng vẫn là **`2048`** (vì `768 < 1000` và `769 < 1000`, đều nằm giữa 769 và 1536).
  - Tuy cùng ra 2048 ô ở `n = 1000`, nhưng tại đúng biên như `n = 6, 12, 24, ..., 768`, hai điều kiện cho số ô khác nhau gấp đôi (`8` vs `16`, `768` cho `1024` vs `2048`).

## 6. Số lần mở rộng và số cặp băm lại với 100 tài xế

Sau khi sửa (`> 0.75`), với 100 tài xế bảng mở rộng **5 lần** (8 → 16 → 32 → 64 → 128 → 256 ô):
- Lần 1: ở tài xế thứ **7** (`7 / 8 = 0.875`), băm lại **7** cặp.
- Lần 2: ở tài xế thứ **13** (`13 / 16 = 0.8125`), băm lại **13** cặp.
- Lần 3: ở tài xế thứ **25** (`25 / 32 = 0.78125`), băm lại **25** cặp.
- Lần 4: ở tài xế thứ **49** (`49 / 64 = 0.765625`), băm lại **49** cặp.
- Lần 5: ở tài xế thứ **97** (`97 / 128 = 0.7578125`), băm lại **97** cặp.

-> Tổng số cặp được băm lại: `7 + 13 + 25 + 49 + 97 = 191` cặp (chưa tới `2n`).

## 7. Gấp đôi hay cộng thêm 8 ô

- **Gấp đôi số ô (`capacity *= 2`)**: để đạt tới 1.000 tài xế (cần 2.048 ô, mở rộng qua các mốc 8 → 16 → 32 → 64 → 128 → 256 → 512 → 1024 → 2048), chỉ phải mở rộng **8 lần**; tổng số cặp phải băm lại là cấp số nhân nhỏ hơn $2n$, nên chi phí trung bình (amortized) mỗi lần `put` vẫn là **O(1)**.
- **Cộng thêm cố định 8 ô (`capacity += 8`)**: để giữ hệ số tải `<= 0.75` cho 1.000 tài xế cần tối thiểu `1336` ô (từ 8 ô tăng bước 8), phải mở rộng tới **`(1336 - 8) / 8 = 166` lần** (mỗi lần sau `6` tài xế mới lại phải băm lại toàn bộ bảng!). Tổng số cặp băm lại cỡ $6 \times (1 + 2 + \dots + 166) \approx 83{,}000$ lượt (tăng theo **O(n²)**, trung bình mỗi lần `put` tụt xuống **O(n)**).

## 8. Bộ dữ liệu thử

| Dữ liệu | Kết quả mong đợi | Sau khi sửa |
|---|---|---|
| 6 tài xế (`TX1001..TX1006`) | `8 ô`, `size = 6`, `load_factor = 0.75` | `8 ô`, `size = 6`, `0.75` |
| 7 tài xế (`TX1001..TX1007`) | `16 ô`, `size = 7`, `load_factor = 0.4375` | `16 ô`, `size = 7`, `0.4375` |
| Cập nhật tên `"TX1001"` 20 lần trên bảng 6 tài xế | `8 ô`, `size = 6`, tên mới được cập nhật | `8 ô`, `size = 6`, tên mới đúng |
| 100 tài xế (`TX1001..TX1100`) | `256 ô`, `size = 100`, mọi cặp ở đúng ô `_index(key)` | `256 ô`, `size = 100`, 100/100 đúng ô |
| Tra mã không có `get("TX9999")` | `None` (hoặc giá trị `default` truyền vào) | `None` |
