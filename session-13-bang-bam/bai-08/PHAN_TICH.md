# Phân tích lỗi: bộ nhớ đệm báo giá

## 1. Chạy tay kịch bản (mã hiện tại)

| Lần hỏi | Khóa | Gọi dịch vụ? | `_cache` sau lần hỏi |
|---|---|---|---|
| `quote(5.2, "Bike")` | `5` (`int(5.2)`) | Có (tính `35400`) | `{5: 35400}` |
| `quote(5.2, "Car")` | `5` (`int(5.2)`) | Không (trùng khóa `5`) | `{5: 35400}` |
| `quote(5.8, "Bike")` | `5` (`int(5.8)`) | Không (trùng khóa `5`) | `{5: 35400}` |
| `quote(5.24, "Bike")` | `5` (`int(5.24)`) | Không (trùng khóa `5`) | `{5: 35400}` |

## 2. Khóa thiếu loại xe; vì sao không dùng list

- **Vì sao `Car` 5,2 km trả giá của `Bike`?**
  Khóa trong mã hiện tại chỉ là `int(distance_km)` (`5`), **thiếu thông tin loại xe (`vehicle`)** dù loại xe quyết định trực tiếp giá mở cửa (`BASE`) và đơn giá mỗi km (`PER_KM`). Vì `Bike` 5,2 km được hỏi trước và lưu giá `35400` vào khóa `5`, nên khi hỏi `Car` 5,2 km (cũng ra khóa `5`), bộ nhớ đệm trả luôn `35400`.
- **Vì sao không dùng list `[quãng đường, loại xe]` làm khóa?**
  `list` là kiểu khả biến (mutable) nên **không băm được** (unhashable). Dùng list làm khóa của `dict` sẽ lập tức báo lỗi `TypeError: unhashable type: 'list'`. Phải dùng **`tuple`** (bất biến, hashable): `(round(distance_km, 1), vehicle)`.

## 3. int hay round

So sánh `int(distance_km)` và `round(distance_km, 1)`:

| Quãng đường | `int(distance_km)` | `round(distance_km, 1)` |
|---|---|---|
| `5.2` | `5` | `5.2` |
| `5.24` | `5` | `5.2` |
| `5.8` | `5` | `5.8` |
| `5.25` | `5` | `5.2` *(Python làm tròn chẵn — half-to-even)* |

- Với `int()`: cả 4 giá trị (`5.2`, `5.24`, `5.8`, `5.25`) đều bị cắt phần thập phân thành cùng một khóa **`5`** (5,8 km bị tính sai bằng 5,2 km).
- Với `round(..., 1)`: `5.2`, `5.24` (và `5.25`) gộp chung về khóa **`5.2`**, còn `5.8` tách riêng thành khóa **`5.8`** đúng đặc tả làm tròn tới 0,1 km.

## 4. Gọi dịch vụ với quãng đường nào

- Theo đặc tả, phải gọi dịch vụ với **quãng đường đã làm tròn** (`self._service.price(rounded, vehicle)`).
- Nếu gọi với quãng đường gốc `distance_km`, giá lưu cho khóa `(5.2, "Car")` sẽ **phụ thuộc vào khách nào hỏi trước tiên**:
  - **Thứ tự 1**: hỏi `quote(5.2, "Car")` trước → gọi `price(5.2, "Car")` = **`90700`**, lưu `{ (5.2, "Car"): 90700 }` → sau đó `quote(5.24, "Car")` cũng nhận **`90700`**.
  - **Thứ tự 2**: hỏi `quote(5.24, "Car")` trước → gọi `price(5.24, "Car")` = **`91300`**, lưu `{ (5.2, "Car"): 91300 }` → sau đó `quote(5.2, "Car")` cũng nhận **`91300`**!
  -> Cùng một khóa nhưng ra hai giá khác nhau tùy thứ tự gọi, gây sai lệch cước.

## 5. clear và clear()

- `self._cache.clear` (thiếu dấu ngoặc `()`) chỉ **tham chiếu tới đối tượng phương thức** rồi bỏ qua giá trị đó, không hề thực thi lời gọi hàm. Vì biểu thức tham chiếu thuộc tính hoàn toàn hợp lệ về cú pháp trong Python nên không có lỗi nào được báo, nhưng `_cache` vẫn giữ nguyên toàn bộ giá giờ thường.
- **Cách sửa**: thêm cặp dấu ngoặc để gọi phương thức: `self._cache.clear()`.

## 6. Số lần gọi dịch vụ, thời gian tiết kiệm

- **Tổng số lần gọi `cache.quote(...)` trong kịch bản**: `4` lần đầu + `1.000` lần trong vòng lặp + `1` lần sau `reset()` = **`1.005` lần**.
- **Số lần gọi dịch vụ thực tế sau khi sửa**:
  - Trước `reset()`: **`3` lần** cho 3 khóa khác nhau `(5.2, "Bike")`, `(5.2, "Car")`, `(5.8, "Bike")`.
  - Sau `reset()`: **`1` lần** cho `(5.2, "Car")` ở hệ số `1.5`.
  - Tổng cộng: **`4` lần** (so với **`1.005` lần** nếu không có bộ nhớ đệm).
- **Thời gian tiết kiệm được** (mỗi lần gọi dịch vụ tốn `300 ms`):
  - Giảm được `1.005 - 4 = 1.001` lần gọi dịch vụ.
  - Thời gian tiết kiệm: `1.001 × 300 ms = 300.300 ms = 300,3 giây` (hơn 5 phút).

## 7. Kích thước bộ nhớ đệm

- Bộ nhớ đệm này **không lớn mãi** nếu quãng đường nằm trong phạm vi thực tế (ví dụ 0,1 đến 50,0 km):
  - Từ `0.1` đến `50.0` km làm tròn bước `0.1` có tối đa `500` mốc quãng đường.
  - Nhân với `2` loại xe (`Bike`, `Car`) → tối đa **`500 × 2 = 1.000` khóa** (chỉ tốn vài chục KB bộ nhớ).
- **Khi nào bộ nhớ đệm không đáng dùng?**
  1. Khi các truy vấn hầu như **không lặp lại** (tỷ lệ trúng cache rất thấp, ví dụ khóa chứa tọa độ GPS chính xác từng mét hay dấu thời gian từng giây) — vừa tốn bộ nhớ, vừa tốn công tra cache mà vẫn phải gọi dịch vụ.
  2. Khi dữ liệu thay đổi liên tục theo từng yêu cầu (như hệ số `surge` đổi mỗi vài giây khiến phải `reset()` liên tục) hoặc chi phí tính trực tiếp đã rất rẻ (ngang hoặc nhanh hơn tra cache).

## 8. Bộ dữ liệu thử

| Dữ liệu | Kết quả mong đợi | Sau khi sửa |
|---|---|---|
| Cùng quãng đường hai loại xe: `(5.2, "Bike")` và `(5.2, "Car")` | `35400` và `90700` (`calls = 2`) | `35400`, `90700` (`calls = 2`) |
| Hai quãng đường làm tròn cùng 0,1 km: `(5.2, "Bike")` rồi `(5.24, "Bike")` | Cả hai ra `35400`, chỉ gọi dịch vụ `1` lần | `35400`, `35400` (`calls = 1`) |
| Đổi `surge = 1.5`, gọi `reset()`, hỏi `(5.2, "Car")` | `size() == 0` sau reset; giá mới `136100` | `0`, `136100` |
| Đổi `surge = 1.5` nhưng **không** gọi `reset()`, hỏi lại `(5.2, "Car")` | Vẫn trả giá cũ `90700` từ cache (cho thấy bắt buộc phải `reset()`) | `90700` |
| Hỏi `(5.2, "Car")` `1.000` lần liên tiếp | `service.calls == 1`, `cache.size() == 1` | `1`, `1` |
