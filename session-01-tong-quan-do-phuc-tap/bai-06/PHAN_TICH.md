# Phân tích lỗi: chia lô đơn hàng cho kho

## 1. Kiểu dữ liệu của batch / 2; biểu thức chia đôi làm tròn lên

`batch / 2` cho số thực (float), ví dụ `625 / 2 == 312.5`. Dùng `(batch + 1) // 2` để chia nguyên làm tròn lên; 625 -> `(626 // 2) = 313`, 624 -> `(625 // 2) = 312`.

## 2. Chạy tay 1.000 đơn, sức chứa 500

| Lượt | batch trước | Điều kiện batch >= capacity | batch sau |
|---|---|---|---|
| 1 | | | |

Với capacity 0, batch luôn là n hoặc gần n; nếu dùng batch / 2 hoặc // 2, batch sẽ giảm thật sự. Tuy nhiên điều kiện batch >= 0 luôn đúng với batch không âm, nên không bao giờ dừng. Cần kiểm tra `capacity <= 0` và trả `None` trước vòng lặp. |

Cách sửa điều kiện:

Dùng `while batch > capacity`; lô đúng bằng capacity không cần chia nữa.

## 3. Vì sao capacity = 0 làm vòng lặp không dừng

| Lượt | batch |
|---|---|
| 1 | |

Kiểm tra cần thêm trước vòng lặp:

## 4. Số lần chia đôi theo n

| n | Số lần chia |
|---|---|
| 1.000 | |
| 10.000 | |
| 100.000 | |
| 1.000.000 | |

Với capacity 500: 1000 ->1, 10000 ->5, 100000 ->8, 1000000 ->11 lần.

## 5. Vì sao là O(log n)

Mỗi lượt giảm batch còn khoảng một nửa, nên số lượt là O(log n). Không ghi cơ số vì mọi log cùng cơ số sai khác nhau một hằng số nhân.

## 6. Ước lượng với 8.000.000 đơn

Ước lượng khoảng 14 lượt, vì 500.000... Dùng `2^14=16384`, rồi tính lô theo công thức: `8000000` cần 14 lượt khoảng 489.
