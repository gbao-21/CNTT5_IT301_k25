# Phân tích lỗi: kiểm tra dấu ngoặc trong mẫu tin nhắn

## 1. matches của mã hiện tại; viết lại

- Trong mã hiện tại, `matches("{", "]")` kiểm tra `"{" in "([{"` (`True`) và `"]" in ")]}"` (`True`), nên trả về **`True`** — miễn là một dấu mở bất kỳ đi với một dấu đóng bất kỳ đều bị coi là khớp!
- **Viết lại `matches`** để chỉ đúng 3 cặp `()`, `[]`, `{}` trả `True`:
  ```python
  def matches(open_ch, close_ch):
      return (open_ch, close_ch) in {("(", ")"), ("[", "]"), ("{", "}")}
  ```

## 2. Chạy tay mẫu thiếu dấu đóng

Chạy tay `is_balanced("Đơn (dự kiến {ngay}")` trên mã hiện tại (chỉ ghi các ký tự dấu ngoặc):

| Ký tự | Ngăn xếp sau ký tự |
|---|---|
| `(` | `['(']` |
| `{` | `['(', '{']` |
| `}` | `['(']` (`pop` được `'{'`, `matches('{', '}') == True`) |

- **Hết chuỗi ngăn xếp còn gì?** Còn `['(']` (dấu `(` mở nhưng chưa được đóng).
- **Mã hiện tại trả gì?** Trả về **`True`** (sai) vì dòng cuối luôn `return True` mà không kiểm tra ngăn xếp có rỗng hay không.

## 3. Chạy tay mẫu đóng thừa; cách sửa

Chạy tay `is_balanced("Hoàn tiền) cho đơn {ma_don}")`:
- Các ký tự trước `)` không phải dấu ngoặc nên `stack` vẫn đang rỗng `[]`.
- Khi gặp ký tự `)`: nhánh `elif ch in ")]}":` chạy tới dòng **`top = stack.pop()`** (dòng 14). Vì `stack` đang rỗng nên Python báo lỗi **`IndexError: pop from empty list`** và làm dừng chương trình.
- **Cách sửa**: kiểm tra ngăn xếp rỗng **trước khi `pop()`**:
  ```python
  if not stack:
      return False
  top = stack.pop()
  ```

## 4. Ba kiểu sai và ba dòng xử lý

| Kiểu sai | Dòng xử lý |
|---|---|
| Lệch cặp | `if not matches(top, ch): return False` |
| Đóng thừa | `if not stack: return False` (ngay trước `top = stack.pop()`) |
| Mở thừa | `return not stack` (cuối hàm, sau khi duyệt hết chuỗi) |

## 5. Số lần push, pop; Big-O

Với mẫu tin nhắn dài $n$ ký tự:
- Mỗi ký tự dấu mở được `push` (`append`) tối đa **1 lần**, mỗi dấu đóng được `pop` tối đa **1 lần** -> tổng số lần `push` nhiều nhất là **$n$** (khi cả chuỗi chỉ gồm dấu mở), số lần `pop` nhiều nhất là **$\lfloor n/2 \rfloor$** (vì mỗi lần `pop` phải khớp một phần tử đã `push`), tổng cả `push` và `pop` không vượt quá **$n$** thao tác.
- **Big-O thời gian**: **O(n)** (duyệt chuỗi một lượt; `append`, `pop`, `matches` đều O(1)).
- **Big-O bộ nhớ phụ**: **O(n)** (xấu nhất ngăn xếp chứa tối đa $n$ dấu mở chưa đóng).

## 6. Bộ dữ liệu thử

| Dữ liệu | Kết quả mong đợi | Sau khi sửa |
|---|---|---|
| `""` (chuỗi rỗng) | `True` | `True` |
| `"([)]"` (lệch thứ tự lồng nhau) | `False` | `False` |
| `")("` (đóng trước khi mở) | `False` | `False` |
| `"({[ok]})"` (ngoặc lồng sâu ba tầng) | `True` | `True` |
| `"((["` (chuỗi chỉ có dấu mở) | `False` | `False` |

## 7. Phản biện cách "chỉ đếm số dấu mở và dấu đóng"

Chỉ đếm số lượng dấu mở bằng số lượng dấu đóng sẽ cho kết quả **sai** vì bỏ qua cả **thứ tự xuất hiện** lẫn **cấu trúc lồng nhau** và **loại cặp ngoặc**:
- Mẫu `")("` (hoặc `"Hoàn tiền) (đơn mới"`): 1 dấu mở, 1 dấu đóng -> đếm ra bằng nhau (`True`), nhưng thực tế sai vì đóng trước khi mở.
- Mẫu `"([)]"`: 2 mở, 2 đóng (thậm chí mỗi loại đều 1 mở 1 đóng) -> đếm vẫn báo đúng, nhưng thực tế sai vì lồng chéo.
- Mẫu `"Mã {ma_giam] giảm 10%"`: 1 mở, 1 đóng -> đếm báo đúng, nhưng thực tế sai vì lệch cặp `{` với `]`.
