# Phản biện mã do AI viết: báo cáo khách hàng thân thiết

## 1. Các bộ dữ liệu thử

| Bộ | Dữ liệu (buyers, min_orders) | Kết quả đúng | Kết quả của mã AI | Đúng / Sai | Sau khi sửa (hàm 1 / hàm 2) |
|---|---|---|---|---|---|
| 1 | `["KH01","KH01","KH02"], 2` | `["KH01"]` | `[]` | Sai | Đúng / Đúng |
| 2 | `["kh03 ","KH03","KH01"], 2` | `["KH03"]` | `[]` | Sai | Đúng / Đúng |
| 3 | `["KH09","KH02","KH09"], 2` | `["KH09"]` | `["KH09"]` | Sai thứ tự nếu thêm KH02 đủ | Đúng / Đúng |
| 4 | `[" KH09 ","kh02","KH09","KH02"], 2` | `["KH02","KH09"]` | `[]` | Sai | Đúng / Đúng |
| 5 | `[], 2` | `[]` | `[]` | Đúng | Đúng / Đúng |
| 6 | `["KH01","KH02","KH01"], 1` | `["KH01","KH02"]` | `[]` | Sai ngưỡng | Đúng / Đúng |

## 2. Các lỗi tìm được

| Lỗi | Dòng lệnh gây lỗi | Nguyên nhân |
|---|---|---|
| Không nhận đúng ngưỡng | `buyers.count(b) > min_orders` | Phải dùng `>=`; đúng min_orders cũng đủ điều kiện |
| Không chuẩn hóa mã | `buyers.count(b)` và thêm `b` | Khoảng trắng và chữ thường không được gộp |
| Không xếp kết quả | `append` theo thứ tự xuất hiện | Kết quả không đảm bảo tăng dần |

Lỗi 1/2/3 đều có thể thấy ngay trên bộ dữ liệu nhỏ: `["KH01","KH01","KH02"]`, 2; `["kh03 ","KH03"]`, 2; và `["KH09","KH02","KH09","KH02"]`, 2.

## 3. Độ phức tạp thật của mã AI

Với n khách khác nhau, `count()` quét khoảng n phần tử cho mỗi lần gọi, tổng thời gian đếm là O(n²). `b not in result` cũng quét tới n phần tử, thêm một O(n²) trong trường hợp n khách. Mã AI có thời gian O(n²) và bộ nhớ phụ O(n) do `result`, dù mỗi đơn không lưu trong mã ngoài `result`.

## 4. Nhật ký giữ – sửa – loại bỏ

| Phần trong mã của AI | Quyết định | Lý do |
|---|---|---|
| Vòng lặp từng đơn | Giữ ở hàm gốc | Dễ duyệt và đếm bằng `count()` |
| `buyers.count(b) > min_orders` | Sửa thành `>=` và đếm mã đã chuẩn hóa | Khách đúng ngưỡng phải được tính |
| `b not in result` | Giữ | Tránh thêm trùng trong hàm gốc |
| Giá trị trả về `result` | Giữ, thêm `sort()` | Đáp ứng thứ tự tăng dần |
| Lời giải thích O(n) | Loại bỏ | Sai: có count và in, là O(n²) |

## 5. Giải pháp thứ hai

Giải pháp thứ hai chuẩn hóa từng mã, dùng `sort()` rồi duyệt từng cụm mã giống nhau để đếm. Không dùng `set`, `dict` hay `collections`.

| Tiêu chí | Mã AI đã sửa | Giải pháp thứ hai |
|---|---|---|
| Thời gian | O(n²) | O(n log n) |
| Bộ nhớ phụ | O(n) | O(n) |
| Độ dễ đọc | Cao | Cao |
| 100 đơn | Đủ nhanh | Đủ nhanh |
| 50.000 đơn | Chậm ở trường hợp nhiều khách | Nhanh hơn rõ rệt |

Chọn `loyal_customers_fast` cho báo cáo quý vì n có thể tới 50.000 và giải pháp thứ hai vừa nhanh vừa không dùng cấu trúc dữ liệu chưa học.
