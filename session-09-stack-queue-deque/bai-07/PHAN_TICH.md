# Phân tích lỗi: hàng yêu cầu hỗ trợ dùng deque

## 1. Chạy tay kịch bản (mã hiện tại)

| Thao tác | waiting (trái → phải) | Trả về |
|---|---|---|
| `add("YC01")` | `['YC01']` | `None` |
| `add("YC02")` | `['YC01', 'YC02']` | `None` |
| `add("YC03")` | `['YC01', 'YC02', 'YC03']` | `None` |
| `add_urgent("GAP1")` | `['YC01', 'YC02', 'YC03', 'GAP1']` | `None` |
| `serve()` lần 1 | `['YC01', 'YC02', 'YC03']` | `'GAP1'` |
| `serve()` lần 2 | `['YC01', 'YC02']` | `'YC03'` |
| `serve()` lần 3 | `['YC01']` | `'YC02'` |
| `add("YC04")` | `['YC01', 'YC04']` | `None` |
| `serve()` lần 4 | `['YC01']` | `'YC04'` |
| `serve()` lần 5 | `[]` | `'YC01'` |
| `serve()` lần 6 | `[]` | Lỗi `IndexError: pop from an empty deque` |

**ADT đang hoạt động:** **Ngăn xếp (Stack — LIFO)**, vì cả thêm (`append`) và lấy (`pop`) đều thực hiện ở cùng một đầu bên phải.

## 2. Vì sao GAP1 vẫn ra đầu tiên

- Trong mã hiện tại, `add_urgent("GAP1")` dùng `append` đưa `"GAP1"` vào cuối bên phải ngay trước khi gọi `serve()`. Vì `serve()` dùng `pop()` (lấy ở cuối bên phải), `"GAP1"` được phục vụ đầu tiên hoàn toàn chỉ do **tình cờ là phần tử được thêm sau cùng**.
- **Nếu thêm một yêu cầu thường (ví dụ `add("YC04")`) ngay sau `GAP1`**: `waiting` sẽ là `['YC01', 'YC02', 'YC03', 'GAP1', 'YC04']`, khi đó `serve()` lấy `YC04` trước chứ **không phải `GAP1`** — lộ rõ lỗi ưu tiên.

## 3. Sửa serve, add_urgent; hai yêu cầu gấp

- Sửa `add_urgent(code)` dùng **`self.waiting.appendleft(code)`** để đưa yêu cầu gấp lên đầu trái.
- Sửa `serve()` dùng **`self.waiting.popleft()`** để phục vụ từ đầu trái (đầu kia so với `add` dùng `append` ở đầu phải -> đúng hàng đợi FIFO).
- **Với hai yêu cầu gấp `G1` rồi `G2`** (trên hàng `['A', 'B']`):
  - Sau `add_urgent("G1")`: `['G1', 'A', 'B']`
  - Sau `add_urgent("G2")`: `['G2', 'G1', 'A', 'B']`
  - Khi gọi `serve()`: **`G2` được phục vụ trước `G1`** (rồi mới đến `A`, `B`). Điều này **đúng với đặc tả** ("nhiều yêu cầu gấp thì cái đến sau đứng trước").

## 4. Hàng rỗng

- Sửa `serve()`: kiểm tra rỗng trước khi lấy:
  ```python
  if not self.waiting:
      return None
  ```
- **Không được ghi `None` vào `self.recent`**, vì `recent_list()` chỉ lưu các yêu cầu thực sự đã được phục vụ; nếu ghi `None` sẽ làm mất mã thật trong danh sách 3 yêu cầu gần nhất (ví dụ khi hàng chỉ phục vụ 1 yêu cầu `"A"` rồi bấm phục vụ khi rỗng, `recent_list()` vẫn phải giữ đúng `["A"]`).

## 5. recent với maxlen

- `self.recent = deque(maxlen=3)` kết hợp `appendleft(code)`: các yêu cầu mới nhất luôn nằm bên trái; khi đã đủ 3 mã mà gọi `appendleft` thêm mã mới, mã nằm ở **đầu bên phải** (mã cũ nhất trong 3 mã) sẽ **tự động bị đẩy bỏ**.
- **Nếu đổi sang `append(code)`**: mã mới nhất nằm bên phải và mã cũ nhất (bên trái) bị đẩy bỏ khi đầy; khi đó muốn `recent_list()` vẫn trả về **mới nhất trước**, phải đảo thứ tự khi trả về: `return list(reversed(self.recent))` (hoặc `list(self.recent)[::-1]`).

## 6. Bộ dữ liệu thử

| Chuỗi thao tác | Kết quả mong đợi | Sau khi sửa |
|---|---|---|
| Hàng rỗng: `serve()`, `recent_list()` | `None`, `[]` | `None`, `[]` |
| Chỉ có yêu cầu gấp: `add_urgent("G1")`, `add_urgent("G2")`, `serve()` × 2 | `["G2", "G1"]` | `["G2", "G1"]` |
| Phục vụ 5 lượt `A..E` rồi gọi `recent_list()` | `["E", "D", "C"]` | `["E", "D", "C"]` |
| Xen kẽ: `add("A")`, `add("B")`, `serve()`, `add_urgent("G1")`, `add("C")`, `serve()` × 3 | `["A", "G1", "B", "C"]` | `["A", "G1", "B", "C"]` |

## 7. Big-O của bốn thao tác sau khi sửa

| Thao tác | Big-O | Lý do |
|---|---|---|
| `add(code)` | **O(1)** | `deque.append` thêm ở đầu phải trong thời gian hằng số. |
| `add_urgent(code)` | **O(1)** | `deque.appendleft` thêm ở đầu trái trong thời gian hằng số. |
| `serve()` | **O(1)** | `deque.popleft` và `recent.appendleft` đều thao tác ở hai đầu deque trong thời gian hằng số. |
| `recent_list()` | **O(1)** | Chép `self.recent` tối đa `maxlen = 3` phần tử sang list (tổng quát với kích thước `k` là O(k)). |
