# Phân tích và thiết kế: bảng giá khuyến mãi Co.opmart

## 1. Input / Output

| Chức năng | Dữ liệu nhập (kiểu) | Kết quả in ra khi hợp lệ | Thông báo trong các bẫy |
|---|---|---|---|
| 1 | Không có | Từng dòng `<stt>. <tên> - <giá> đ` xếp giá tăng dần, cùng giá theo tên | Bảng gốc giữ nguyên thứ tự ngành hàng gửi |
| 2 | `name` (str), `price_text` (str -> int 1000..5000000) | `Đã thêm <tên>` | `Lỗi: Tên sản phẩm không được để trống`, `Lỗi: Sản phẩm đã có: <tên>`, `Lỗi: Giá phải là số nguyên từ 1000 đến 5000000` |
| 3 | `name` (str), `price_text` (str -> int 1000..5000000) | `Đã đổi giá <tên>: <giá cũ> -> <giá mới>` | `Lỗi: Không có sản phẩm <tên>`, `Lỗi: Giá phải là số nguyên từ 1000 đến 5000000` |
| 4 | `k_text` (str -> int 1..n) | `k` dòng rẻ nhất theo thứ tự tăng dần | `Lỗi: Số sản phẩm phải từ 1 đến <n>` |
| Menu | `choice` (str, `"1"`..`"5"`) | Điều hướng chức năng 1-4; chọn `5` in `Đang có <n> sản phẩm. Tạm biệt!` và thoát | `Lựa chọn không hợp lệ, vui lòng nhập số từ 1 đến 5.` |

## 2. Luồng chương trình

1. Khởi tạo 6 sản phẩm mẫu bằng `make_items()`.
2. Lặp vô hạn:
   - In menu chính (`show_menu()`), đọc lựa chọn `choice`.
   - `1`: gọi `merge_sort_items(items)` (Merge sort đệ quy trả list mới), in bằng `show_rows()`.
   - `2`: đọc tên và giá, gọi `add_item(items, name, price_text)` trong `try/except ValueError`.
   - `3`: đọc tên và giá mới, gọi `update_price(items, name, price_text)` trong `try/except ValueError`.
   - `4`: đọc `k`, gọi `cheapest(items, k_text)` lấy `k` phần tử đầu sau khi Merge sort, in bằng `show_rows()`.
   - `5`: in `Đang có {len(items)} sản phẩm. Tạm biệt!` và `break`.
   - Khác: in thông báo lựa chọn không hợp lệ.

## 3. Merge sort: giải thuật, lưu đồ, cây chia trên 6 sản phẩm

**Giải thuật từng bước:**
- **B1 (Cơ sở)**: Nếu `len(items) <= 1`, trả về bản sao `items[:]` (đảm bảo trả list mới ngay cả khi chỉ có 1 sản phẩm).
- **B2 (Chia)**: Đặt `mid = len(items) // 2`, tách thành nửa trái `items[:mid]` và nửa phải `items[mid:]`.
- **B3 (Xếp nửa trái)**: `left = merge_sort_items(items[:mid])`.
- **B4 (Xếp nửa phải)**: `right = merge_sort_items(items[mid:])`.
- **B5 (Trộn)**: Dùng hai chỉ số `i = 0`, `j = 0`; trong khi còn cả hai nửa, chọn `left[i]` nếu `comes_first(left[i], right[j])` (giá nhỏ hơn, hoặc cùng giá thì tên nhỏ hơn hoặc bằng), ngược lại chọn `right[j]`; cuối cùng nối phần dư của `left[i:]` và `right[j:]` rồi trả về `merged`.

**Lưu đồ:**

```mermaid
flowchart TD
    A["merge_sort_items(items)"] --> B{"len(items) <= 1?"}
    B -- Có --> C["Trả về items[:]"]
    B -- Không --> D["mid = len(items) // 2"]
    D --> E["left = merge_sort_items(items[:mid])"]
    E --> F["right = merge_sort_items(items[mid:])"]
    F --> G["Trộn left và right theo comes_first(left[i], right[j])"]
    G --> H["Nối phần còn lại và trả về merged"]
```

**Cây chia và các lần trộn trên 6 sản phẩm mẫu:**
Ký hiệu ngắn: `S(32)` Sữa tươi 1L, `G(165)` Gạo ST25, `N(39)` Nước mắm, `D(52)` Dầu ăn, `M(105)` Mì gói, `B(39)` Bánh quy.

```plaintext
Chia:
            [S(32), G(165), N(39), D(52), M(105), B(39)]
                     /                        \
        [S(32), G(165), N(39)]         [D(52), M(105), B(39)]
             /           \                  /           \
         [S(32)]    [G(165), N(39)]     [D(52)]    [M(105), B(39)]
                      /       \                      /        \
                  [G(165)]  [N(39)]              [M(105)]    [B(39)]

Trộn lên:
1. [G(165)] + [N(39)]             -> [N(39), G(165)]
2. [S(32)]  + [N(39), G(165)]     -> left  = [S(32), N(39), G(165)]
3. [M(105)] + [B(39)]             -> [B(39), M(105)]
4. [D(52)]  + [B(39), M(105)]     -> right = [B(39), D(52), M(105)]
5. Trộn cuối left + right:
   - S(32) vs B(39)  -> S(32)
   - N(39) vs B(39)  -> cùng giá 39.000, "Bánh quy" < "Nước mắm" -> B(39) trước N(39)
   - N(39) vs D(52)  -> N(39)
   - G(165) vs D(52) -> D(52)
   - G(165) vs M(105)-> M(105)
   - còn lại G(165)
   -> [S(32), B(39), N(39), D(52), M(105), G(165)]
```

## 4. Ba câu hỏi kiểm tra đệ quy

1. **Cơ sở trả đúng chưa?** Đúng: khi `len(items) <= 1` (0 hoặc 1 phần tử), list đã tự xếp sẵn và `return items[:]` luôn trả về một list **mới** khác tham chiếu đầu vào.
2. **Phần ghép đúng chưa?** Đúng: với giả thiết `left` và `right` đều đã xếp theo `comes_first`, vòng trộn luôn lấy phần tử nhỏ hơn ở đầu hai danh sách rồi nối phần dư, tạo ra danh sách kết quả đã xếp đầy đủ và giữ tính ổn định.
3. **Mỗi lần gọi có tiến về cơ sở không?** Đúng: với mọi `len(items) >= 2`, `mid = len(items) // 2` thỏa `1 <= mid < len(items)`, nên cả hai nửa `items[:mid]` và `items[mid:]` đều **ngắn hơn chặt** `items`, chắc chắn đạt `len <= 1` sau $\lceil \log_2 n \rceil$ tầng.

- **Điều gì xảy ra nếu cơ sở viết `len(items) == 1`?**
  Khi truyền vào list rỗng `[]`, điều kiện `len([]) == 1` là `False`; `mid = 0 // 2 = 0`; `items[:0]` và `items[0:]` đều vẫn là `[]` (không hề ngắn đi!), khiến `merge_sort_items([])` tự gọi vô hạn cho đến khi Python báo **`RecursionError: maximum recursion depth exceeded`**.

## 5. Big-O và so sánh với Selection sort

- **Merge sort**:
  - **Thời gian**: **O(n log n)** trong mọi trường hợp (tốt nhất, trung bình, xấu nhất), vì cây chia có $\lceil \log_2 n \rceil$ tầng và mỗi tầng trộn tốn O(n).
  - **Bộ nhớ phụ**: **O(n)** (lưu mảng kết quả `merged` và các nửa con).
- **Vì sao 50.000 sản phẩm Merge sort xong nhanh còn Selection sort thì không?**
  - Với $n = 50{,}000$:
    - **Merge sort**: $n \log_2 n \approx 50{,}000 \times 16 \approx 800{,}000$ phép so sánh → chạy chỉ khoảng vài trăm mili-giây (< 1 giây).
    - **Selection sort**: $\frac{n(n - 1)}{2} \approx 1{,}25 \times 10^9$ phép so sánh (nhiều hơn khoảng **1.500 lần**) → trong Python thuần tốn hàng chục giây đến hàng phút, bị treo quá giới hạn 3 giây.
