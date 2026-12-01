# Phân tích và thiết kế: khung giờ cao điểm

## 1. Input / Output

| Hàm | Đầu vào (kiểu dữ liệu) | Trả về khi hợp lệ | Trả về trong các bẫy |
|---|---|---|---|
| `parse_hour(text)` | Chuỗi `text` | Giờ nguyên 0..23 | `None` nếu sai kiểu, sai độ dài, sai dấu `:` hoặc ngoài khoảng |
| `count_by_hour(times)` | Iterable các chuỗi thời điểm | `(list 24 số đếm, số dòng lỗi)` | Dòng sai được bỏ qua và tính vào số lỗi |
| `peak_hour_message(times)` | Iterable các chuỗi thời điểm | Chuỗi mô tả giờ cao điểm, số đơn và số dòng lỗi | Thông báo không có đơn hợp lệ kèm số dòng lỗi |

## 2. Vì sao 24 ô đếm là đủ

Chỉ có 24 khung giờ trong ngày. Mỗi ô lưu số đơn của một giờ nên không cần lưu từng đơn. Sau kịch bản chạy thử: giờ 7 có 1 đơn, giờ 9 có 1, giờ 13 có 2, giờ 20 có 3, giờ 21 có 2.

## 3. Các bước kiểm tra trong parse_hour

1. Kiểm tra giá trị có phải chuỗi và bỏ khoảng trắng hai đầu.
2. Kiểm tra độ dài bằng 5.
3. Kiểm tra ký tự thứ 3 là `:`.
4. Kiểm tra hai phần giờ/phút đều gồm đúng hai chữ số ASCII.
5. Chuyển phần hợp lệ sang số nguyên.
6. Kiểm tra giờ 0..23 và phút 0..59.

Kiểm tra độ dài và dấu `:` trước `int()` để không ép kiểu dữ liệu sai và không gây ngoại lệ.

## 4. Mã giả của peak_hour_message

```text
counts, invalid = count_by_hour(times)
peak_count = giá trị lớn nhất trong counts
nếu peak_count == 0:
    trả thông báo chưa có đơn hợp lệ
peak_hour = giờ đầu tiên có counts[hour] == peak_count
trả thông báo giờ đó
```
Vì duyệt từ giờ 0 đến 23 và chỉ thay giờ khi gặp count lớn hơn, giờ sớm hơn được chọn khi bằng nhau.

## 5. Độ phức tạp

| Hàm | Thời gian | Bộ nhớ phụ |
|---|---|---|
| `parse_hour` | O(1) | O(1) |
| `count_by_hour` | O(n) | O(1), ngoài 24 ô đếm |
| `peak_hour_message` | O(n) | O(1) |

Cách lưu toàn bộ giờ rồi sắp xếp dùng O(n) bộ nhớ và O(n log n) thời gian; 24 ô dùng O(1) bộ nhớ và O(n) thời gian.

## 6. Thêm khung giờ vắng nhất

Có thể thêm tham số hoặc hàm riêng để tìm count nhỏ hơn trong các giờ có count > 0. Thiết kế chỉ cần thêm một biến giá trị và giờ vắng nhất trong khi duyệt 24 ô; độ phức tạp vẫn O(n) thời gian và O(1) bộ nhớ.
