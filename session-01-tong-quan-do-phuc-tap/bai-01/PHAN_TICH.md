# Phân tích lỗi: tra cứu đơn hàng theo mã

## 1. Các giá trị của i với danh sách 4 đơn; đơn không bao giờ được xét

Với `i < len(orders)`, i chạy 0, 1, 2, 3. Vì vậy tất cả 4 đơn đều được xét. Mã cũ dùng `i < len(orders) - 1`, nên i chỉ chạy 0, 1, 2 và bỏ sót đơn cuối vị trí 3.

## 2. Bảng chạy tay lần tra DH0903

| Lượt | i | checked | Đơn đang xét | Ghi chú |
|---|---|---|---|---|
| 1 | | | | |
| 2 | | | | |
| 3 | | | | |

Cho DH0903 trên `[DH0901 Đã giao, DH0902 Đã hủy, DH0903 Đang giao]`: lượt 1 i=0, checked=1; lượt 2 i=1, checked=2; lượt 3 i=2, checked=3 và tìm thấy DH0903. Mã cũ gặp đơn hủy ở i=1 rồi `continue`, vì thế bỏ qua `i += 1`, i giữ nguyên 1 và lặp vô hạn.

Vì sao vòng lặp không dừng: điều kiện vẫn đúng (`i < 2`) trong khi i không thay đổi, nên không tiến tới điều kiện dừng.

## 3. Dòng lệnh bỏ qua i += 1 và cách viết lại thân vòng lặp

Dòng `continue` bỏ qua câu `i += 1` ở phía sau. Trong thân mới, tăng `i` trước khi `continue`, hoặc tăng `i` ngay sau khi đã đọc đơn:
```python
checked += 1
if ... == "Đã hủy":
    i += 1
    continue
...
i += 1
```

## 4. Đơn đã hủy có được cộng vào checked không

Có. Quy tắc “số đơn đã xét” tính cả đơn đã hủy, nên `checked += 1` phải nằm trước nhánh kiểm tra trạng thái hủy.

## 5. Tra mã DH0902 phải trả về gì

Phải trả `(None, 3)` vì là đơn đã hủy và vẫn cần đọc vị trí 1. Không trả `(1, 2)` vì vị trí 1 không được xem là đơn hợp lệ.

## 6. Số đơn đã xét trong trường hợp tốt nhất và xấu nhất

Trường hợp tốt nhất là 1 (đơn đầu tiên khớp). Trường hợp xấu nhất là n (không tìm thấy hoặc mã nằm ở đơn cuối), cho danh sách n đơn.

## 7. Ba bộ dữ liệu thử

| Bộ | Dữ liệu | Kết quả mong đợi | Kết quả sau khi sửa |
|---|---|---|---|
| Mã có | | | |
| Mã không có | | | |
| Danh sách rỗng | | | |

- Mã có: `TODAY, "DH1004"` -> `(3, 4)`.
- Mã không có: `TODAY, "DH9999"` -> `(None, 4)`.
- Danh sách rỗng: `[], "DH1001"` -> `(None, 0)`.
