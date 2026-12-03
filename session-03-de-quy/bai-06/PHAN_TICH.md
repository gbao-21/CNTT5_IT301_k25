# Phân tích lỗi: giao dịch lớn nhất tháng

## 1. largest([]) và cơ sở đúng

- **Vì sao `largest([])` gây `IndexError`?**
  Mã hiện tại chỉ có trường hợp cơ sở `if len(transactions) == 1:`, bỏ sót đầu vào hợp lệ `[]` (độ dài `0`). Khi gọi `largest([])`, điều kiện `len(transactions) == 1` sai nên chương trình nhảy xuống dòng `if transactions[0] > largest(transactions[1:]):` và truy cập `transactions[0]` trên list rỗng, gây lỗi `IndexError: list index out of range`.
- **Cách sửa trường hợp cơ sở**:
  Kiểm tra list rỗng trước, rồi mới kiểm tra list một phần tử:
  ```python
  if not transactions:
      return None
  if len(transactions) == 1:
      return transactions[0]
  ```
  Khi `transactions` rỗng thì trả về `None`; khi có đúng 1 phần tử thì vẫn trả về `transactions[0]`.

## 2. Cây lời gọi

**Với list tăng dần `[1, 2, 3]` (7 lời gọi):**

```plaintext
largest([1, 2, 3])
├── largest([2, 3])            # lần gọi trong điều kiện if (trả về 3)
│   ├── largest([3])           # trong if (trả về 3)
│   └── largest([3])           # vì 2 > 3 sai -> gọi lại ở return (trả về 3)
└── largest([2, 3])            # vì 1 > 3 sai -> gọi lại ở return (trả về 3)
    ├── largest([3])           # trong if (trả về 3)
    └── largest([3])           # vì 2 > 3 sai -> gọi lại ở return (trả về 3)
```

**Với list giảm dần `[3, 2, 1]` (3 lời gọi):**

```plaintext
largest([3, 2, 1])
└── largest([2, 1])            # trong if (trả về 2); 3 > 2 đúng -> trả về 3 ngay
    └── largest([1])           # trong if (trả về 1); 2 > 1 đúng -> trả về 2 ngay
```

| List | Số lời gọi |
|---|---|
| [1, 2, 3] | 7 |
| [3, 2, 1] | 3 |

## 3. Số lời gọi đo được với list tăng dần

Với list tăng dần độ dài $n$, công thức số lời gọi của mã cũ là $T(1) = 1$, $T(n) = 1 + 2T(n - 1) = 2^n - 1$:

| Độ dài | Số lời gọi |
|---|---|
| 10 | 1023 |
| 15 | 32767 |
| 20 | 1048575 |

**Vì sao list giảm dần nhanh:**
Ở list giảm dần, phần tử đầu `transactions[0]` luôn lớn hơn kết quả của phần còn lại `largest(transactions[1:])`, nên điều kiện `if transactions[0] > largest(transactions[1:]):` luôn **đúng** và hàm `return transactions[0]` ngay lập tức, không bao giờ chạy tới lời gọi đệ quy thứ hai ở dòng cuối. Do đó mỗi tầng chỉ gọi đệ quy 1 lần (tổng $n$ lời gọi). Ngược lại, ở list tăng dần, điều kiện `if` luôn **sai**, khiến mỗi tầng gọi đệ quy tới 2 lần trên cùng `transactions[1:]` và làm số lời gọi tăng theo hàm mũ $2^n - 1$ (với $n = 30$ là $2^{30} - 1 = 1{,}073{,}741{,}823$ lời gọi nên chương trình bị treo).

## 4. Phần ghép mới; số lời gọi; Big-O

- **Phần ghép mới** (gọi đệ quy đúng một lần, lưu vào biến `rest_largest` rồi so sánh):
  ```python
  rest_largest = largest(transactions[1:])
  if transactions[0] > rest_largest:
      return transactions[0]
  return rest_largest
  ```
- **Số lời gọi sau khi sửa**: với list dài $n$ ($n \ge 1$), mỗi tầng chỉ gọi đệ quy đúng 1 lần trên phần còn lại ngắn đi 1 phần tử, nên tổng cộng chỉ có **$n$ lời gọi** (1 lời gọi ban đầu + $n - 1$ lời gọi đệ quy; khi $n = 0$ là 1 lời gọi).
- **Big-O thời gian**:
  - Xét riêng số lời gọi và số phép so sánh: **O(n)** (giảm mạnh từ **O(2ⁿ)** của mã cũ).
  - Xét cả chi phí tạo lát cắt `transactions[1:]` ở mỗi tầng: tổng thời gian thực tế là **O(n²)** (do tổng số phần tử sao chép là $\frac{n(n - 1)}{2}$).

## 5. Chi phí sao chép lát cắt

- Ở tầng thứ 1 (list dài $n$), `transactions[1:]` tạo list mới dài $n - 1$; tầng tiếp theo dài $n - 2$; ...; tầng cuối trước cơ sở tạo list dài $1$.
- Tổng số phần tử được sao chép với list dài $n$:
  $$(n - 1) + (n - 2) + \dots + 1 = \frac{n(n - 1)}{2}$$
- **Ảnh hưởng khi $n$ chỉ vài trăm**: ví dụ với $n = 300$, tổng số tham chiếu được sao chép là $\frac{300 \times 299}{2} = 44{,}850$ (và với $n = 500$ là $124{,}750$), chỉ mất vài mili-giây và vài trăm KB bộ nhớ tạm, hoàn toàn không gây ảnh hưởng đáng kể về tốc độ hay tải máy chủ (trong khi lỗi cũ O(2ⁿ) đã treo ngay từ $n = 30$). Tuy nhiên nếu danh sách lên tới hàng nghìn phần tử, Python sẽ chạm giới hạn độ sâu đệ quy mặc định (~1000) và chi phí cắt lát O(n²) sẽ trở nên đáng kể.

## 6. Bộ dữ liệu thử

| Đầu vào | Kết quả mong đợi | Kết quả sau khi sửa |
|---|---|---|
| `[]` (list rỗng) | `None` | `None` |
| `[75000]` (một phần tử) | `75000` | `75000` |
| `[10000, 20000, ..., 300000]` (30 phần tử tăng dần) | `300000` | `300000` |
| `[500000, 1200000, 300000, 1200000]` (hai giao dịch bằng nhau và lớn nhất) | `1200000` | `1200000` |
