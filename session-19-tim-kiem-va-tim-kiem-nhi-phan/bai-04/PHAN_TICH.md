# Phân tích lỗi: cước giao theo khối lượng

## 1. Bảng tra chín kiện

`LIMITS = [500, 1000, 2000, 5000]`, `FEES = [22000, 27000, 33000, 45000, 60000]`:

| Khối lượng (g) | `bisect_right` | `bisect_left` | Cước mã hiện tại | Cước đúng |
|---|---|---|---|---|
| `350` | `0` | `0` | `22000` | `22000` |
| `500` | `1` | `0` | `27000` *(sai)* | `22000` |
| `501` | `1` | `1` | `27000` | `27000` |
| `1000` | `2` | `1` | `33000` *(sai)* | `27000` |
| `2000` | `3` | `2` | `45000` *(sai)* | `33000` |
| `5000` | `4` | `3` | `60000` *(sai)* | `45000` |
| `7200` | `4` | `4` | `60000` | `60000` |
| `0` | `0` | `0` | `22000` *(sai)* | `Khối lượng không hợp lệ: 0` |
| `-50` | `0` | `0` | `22000` *(sai)* | `Khối lượng không hợp lệ: -50` |

## 2. Vì sao kiện 500 g lên mức trên

- Theo định nghĩa, `bisect_right(LIMITS, x)` trả về vị trí chèn **sau** mọi phần tử bằng `x`.
- Vì `500` có mặt tại `LIMITS[0]`, `bisect_right(LIMITS, 500)` chèn **sau** `LIMITS[0]`, tức trả về chỉ số **`1`**.
- Do đó `FEES[1]` lấy mức cước **`27.000` đồng** (mức trên `500 g`) thay vì `FEES[0] = 22.000` đồng.

## 3. Vì sao kiểm thử trước không lộ lỗi

- Hai hàm `bisect_left(a, x)` và `bisect_right(a, x)` **chỉ trả về kết quả khác nhau khi `x` có mặt trong `a`** (tức `weight` đúng bằng một giá trị ngưỡng trong `LIMITS`).
- Với các khối lượng "lẻ" không trùng ngưỡng như `350`, `501`, `7200`, cả hai hàm đều trả cùng chỉ số (`0`, `1`, `4`) nên cho kết quả hoàn toàn giống nhau. Đợt kiểm thử trước chỉ thử các giá trị nằm giữa mức, bỏ qua các điểm biên đúng bằng ngưỡng nên không phát hiện lỗi.

## 4. Chọn bisect_left hay bisect_right

- **Bảng xếp loại điểm (Lesson 04)**: quy tắc là **"từ ngưỡng trở lên"** (ví dụ điểm đúng bằng `8.0` thuộc mức Giỏi — mức cao hơn) → giá trị bằng ngưỡng thuộc **mức cao hơn** → dùng **`bisect_right`**.
- **Bảng cước GHN**: quy tắc là **"đến ngưỡng"** (ví dụ kiện đúng bằng `500 g` vẫn thuộc mức `22.000đ` — mức thấp hơn) → giá trị bằng ngưỡng thuộc **mức thấp hơn** → dùng **`bisect_left`**.
- **Quy tắc chung**:
  - Bằng ngưỡng thuộc **mức thấp hơn** (`<= ngưỡng`): dùng **`bisect_left`**.
  - Bằng ngưỡng thuộc **mức cao hơn** (`>= ngưỡng`): dùng **`bisect_right`**.

## 5. Chặn khối lượng không dương

- **Đoạn lệnh cần thêm**:
  ```python
  if weight <= 0:
      return f"Khối lượng không hợp lệ: {weight}"
  ```
- **Vị trí**: đặt **ngay đầu hàm `shipping_fee`**, trước lệnh gọi `bisect_left(LIMITS, weight)`.
- **Vì sao phải đặt trước**: vì `bisect_left(LIMITS, 0)` và `bisect_left(LIMITS, -50)` đều trả về chỉ số hợp lệ `0` rồi trả ra `FEES[0] = 22000` mà không hề báo lỗi. Phải kiểm tra `weight <= 0` trước để chặn ngay cân lỗi / đầu vào sai trước khi tra bảng.

## 6. Nếu đổi quy tắc

- Nếu công ty đổi quy tắc thành **"từ 500 g trở lên tính 27.000 đồng"** (giá trị bằng ngưỡng nhảy sang mức cao hơn), thì hàm phù hợp là **`bisect_right`**.
- Khi đó kiện đúng `500 g` cho `bisect_right(LIMITS, 500) = 1` → tính **`27.000` đồng**.

## 7. Độ phức tạp

- **`shipping_fee` dùng `bisect_left`**: tìm kiếm nhị phân trên `k - 1` ngưỡng nên tốn **O(log k)** (bộ nhớ phụ O(1)).
- **Chuỗi `if … elif` `k` nhánh**: kiểm tra tuần tự từ đầu tới cuối, trường hợp xấu nhất tốn **O(k)**. Ngoài ra khi cần thêm/sửa mức cước (ví dụ lên hàng chục hoặc hàng trăm bậc), bảng `LIMITS`/`FEES` + `bisect` chỉ cần cập nhật dữ liệu, không cần viết lại hàng chục nhánh `if … elif`.

## 8. Bộ dữ liệu thử

| Dữ liệu (`weight`) | Kết quả mong đợi | Kết quả sau khi sửa |
|---|---|---|
| `1` g | `22000` | `22000` |
| `500` g / `501` g | `22000` / `27000` | `22000` / `27000` |
| `1000` g / `1001` g | `27000` / `33000` | `27000` / `33000` |
| `2000` g / `2001` g | `33000` / `45000` | `33000` / `45000` |
| `5000` g / `5001` g | `45000` / `60000` | `45000` / `60000` |
| `0` g | `Khối lượng không hợp lệ: 0` | `Khối lượng không hợp lệ: 0` |
| `-50` g | `Khối lượng không hợp lệ: -50` | `Khối lượng không hợp lệ: -50` |
