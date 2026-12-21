# Phân tích và thiết kế: bán hàng Phúc Long

## 1. Input / Output

| Chức năng | Dữ liệu nhập (kiểu) | Kết quả in ra khi hợp lệ | Thông báo trong các bẫy |
|---|---|---|---|
| 1 | Không có | Từng dòng `<MÃ> \| <tên món> \| <giá>đ` theo thực đơn | Không có |
| 2 | `code_text` (str), `qty_text` (str -> int từ 1 đến 20) | `Đã bán <tên món>. Trong ca: <tổng ly> ly` | `Lỗi: Không có món <MÃ>`, `Lỗi: Số ly phải từ 1 đến 20` |
| 3 | Không có | Từng dòng `<tên món>: <sl> ly, <tiền>đ` (theo thứ tự thực đơn) và `Tổng doanh thu: <tổng>đ` | Ca chưa bán: chỉ in `Tổng doanh thu: 0đ` |
| 4 | Không có | `Bán chạy nhất: <món 1>, ... (<k> ly)` | Ca chưa bán: `Lỗi: Ca này chưa bán món nào` |
| Menu | `choice` (str, `"1"`..`"5"`) | Điều hướng chức năng 1-4; chọn `5` in `Đã chốt ca. Tạm biệt!` và thoát | `Lựa chọn không hợp lệ, vui lòng nhập số từ 1 đến 5.` |

## 2. Luồng chương trình

1. Khởi tạo `menu = make_menu()` và dict đếm rỗng `sales = {}`.
2. Lặp vô hạn:
   - In menu chính (`show_menu()`), đọc lựa chọn `choice`.
   - `1`: duyệt `menu.items()` in thực đơn có định dạng giá bằng `money()`.
   - `2`: đọc mã món và số ly, gọi `sell(menu, sales, code_text, qty_text)`: chuẩn hóa mã `strip().upper()`, kiểm tra `code in menu` (O(1)), kiểm tra số ly nguyên trong `1..20`, cộng dồn trực tiếp `sales[code] = sales.get(code, 0) + qty`.
   - `3`: gọi `shift_report(menu, sales)` duyệt theo thứ tự `menu` lấy số ly từ `sales`, tính thành tiền từng món và tổng doanh thu.
   - `4`: gọi `best_sellers(menu, sales)` tìm số ly lớn nhất và liệt kê tất cả món đạt mức đó theo thứ tự thực đơn.
   - `5`: in `Đã chốt ca. Tạm biệt!` và `break`.
   - Khác: in thông báo lựa chọn không hợp lệ.

## 3. Dict sales sau từng lần bán

| Lần bán | `sales` sau lần bán |
|---|---|
| Bắt đầu ca | `{}` |
| Bán `td02`, 3 ly | `{"TD02": 3}` |
| Bán `XX99`, 1 ly *(lỗi: không có món)* | `{"TD02": 3}` *(không đổi)* |
| Bán `CF03`, 25 ly *(lỗi: ngoài 1..20)* | `{"TD02": 3}` *(không đổi)* |
| Bán `CF03`, 3 ly | `{"TD02": 3, "CF03": 3}` |
| Bán `TD02`, 1 ly | `{"TD02": 4, "CF03": 3}` |

## 4. So sánh list các lần bán và dict đếm

Gọi $n$ là số lần bán trong ca (ví dụ $n = 100{,}000$) và $m$ là số món trong thực đơn ($m = 5$):

| Tiêu chí | Cách cũ (list các lần bán, cuối ca đếm lồng nhau) | Cách mới (đếm ngay bằng `dict sales`) |
|---|---|---|
| Ghi 1 lần bán | `append` O(1) (nhưng kiểm tra mã trên list thực đơn mất O(m)) | Kiểm tra `code in menu` và cộng `sales[code]` đều **O(1)** trung bình |
| Ghi cả ca ($n$ lần bán) | O(n) (hoặc O(n × m)) và tốn bộ nhớ **O(n)** lưu toàn bộ $n$ giao dịch | **O(n)** thời gian, nhưng bộ nhớ chỉ **O(m)** (tối đa $m$ món, với $m = 5$ là O(1)) |
| Thống kê cuối ca | Vòng lặp lồng nhau duyệt lại danh sách bán tốn **O(n²)** (hoặc ít nhất O(n × m)) | Chỉ duyệt qua `menu` gồm $m$ món: **O(m)** (không phụ thuộc số lần bán $n$) |
