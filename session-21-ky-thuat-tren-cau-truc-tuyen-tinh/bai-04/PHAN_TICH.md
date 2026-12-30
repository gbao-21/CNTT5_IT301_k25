# Phân tích lỗi: báo giá kỳ lưu trú theo giá từng đêm

## 1. Mảng cộng dồn hiện tại và mảng đúng

Với `nightly = [800, 800, 950, 1200, 1200, 800, 750]`:
- **Hiện tại** (`len = 7`): `[800, 1600, 2550, 3750, 4950, 5750, 6500]`
- **Đúng** (`len = 8`): `[0, 800, 1600, 2550, 3750, 4950, 5750, 6500]`

Nguyên nhân: `prefix = []` thiếu phần tử `0` ở đầu (`prefix[0] = 0`), nên mọi chỉ số bị lệch trái 1 bậc (`prefix[k]` lại thành tổng `k + 1` đêm đầu).

## 2. stay_total(prefix, 2, 5) đang cộng những đêm nào

Với mảng lỗi: `prefix[5] - prefix[2] = 5750 - 2550 = 3200`.
- Thực tế đang cộng **đêm 3, 4, 5**: `1200 + 1200 + 800 = 3200`.
- Đúng phải cộng **đêm 2, 3, 4**: `950 + 1200 + 1200 = 3350`.

## 3. IndexError khi đặt cả tuần; ví dụ đúng do may mắn

- **IndexError ở `(0, 7)`**: mảng lỗi chỉ có 7 phần tử (chỉ số `0..6`), nên truy cập `prefix[7]` vượt quá độ dài mảng.
- **Đúng do may mắn ở `(0, 1)`**: `prefix[1] - prefix[0] = 1600 - 800 = 800` thực chất lấy giá **đêm 1**, vô tình trùng với giá đêm 0 (`800`). Nếu đêm 1 có giá `950`, hàm sẽ báo sai thành `950` thay vì `800`.

## 4. Lỗi số đêm

Sai ở dòng 19 trong `report`: `nights = checkout - checkin + 1` (tính luôn cả đêm trả phòng).
- Nhận `2`, trả `5` chỉ ở 3 đêm (`2, 3, 4`), nên công thức đúng là `nights = checkout - checkin`.

## 5. Chạy tay sau khi sửa

Với `prefix = [0, 800, 1600, 2550, 3750, 4950, 5750, 6500]`:
- `stay_total(prefix, 5, 6) = prefix[6] - prefix[5] = 5750 - 4950 = 800` (đêm 5).
- `stay_total(prefix, 0, 7) = prefix[7] - prefix[0] = 6500 - 0 = 6500` (cả 7 đêm).

## 6. 10.000 lượt báo giá trên 365 đêm

- **Cộng lại từ đầu mỗi lần**: trường hợp xấu nhất mất khoảng `10.000 × 364 = 3.640.000` phép cộng (`O(q · n)`).
- **Dùng mảng cộng dồn**: dựng mảng 1 lần tốn `365` phép cộng, mỗi lần báo giá tốn `1` phép trừ → tổng `365 + 10.000 = 10.365` phép tính (`O(n + q)`).

## 7. Độ phức tạp

- `build_prefix(nightly)`: thời gian `O(n)`, bộ nhớ phụ `O(n)` (mảng `prefix` dài `n + 1`).
- `stay_total(prefix, checkin, checkout)`: thời gian `O(1)`, bộ nhớ phụ `O(1)`.

## 8. Bộ dữ liệu thử

| Nhận, trả | Kết quả mong đợi (cộng tay) | Kết quả sau khi sửa |
|---|---|---|
| `(0, 1)` (1 đêm thường) | 1 đêm, 800 | 1 đêm, 800 |
| `(3, 4)` (1 đêm cuối tuần) | 1 đêm, 1200 | 1 đêm, 1200 |
| `(0, 7)` (cả tuần) | 7 đêm, 6500 | 7 đêm, 6500 |
| `(6, 7)` (đêm cuối cùng) | 1 đêm, 750 | 1 đêm, 750 |
| `(1, 3)` (2 đêm khác giá) | 2 đêm, 1750 | 2 đêm, 1750 |
