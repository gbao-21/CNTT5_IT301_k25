# PHÂN TÍCH VÀ THIẾT KẾ – MINI PROJECT VOLTGO STATION

- **Họ tên:** *(điền họ tên của bạn)*
- **Lớp:** *(điền lớp của bạn)*
- **Link repository:** *(điền link repo của bạn)*
- **Máy đo (CPU, hệ điều hành) và phiên bản Python:** Apple Silicon (arm64), macOS 15.7.1, Python 3.13.9

## 1. Lựa chọn cấu trúc dữ liệu

| Chức năng | Cấu trúc đã chọn | Thao tác chính và Big-O | Lý do chọn | Phương án đã loại và vì sao |
|---|---|---|---|---|
| Hàng xe chờ (FR-01, FR-05) | Hai `LinkedQueue` | Thêm O(1), kiểm tra trùng O(n) | FIFO, lấy đầu và thêm cuối đều O(1) | `list` lấy đầu `pop(0)` tốn O(n) |
| Gọi xe luân phiên ưu tiên/thường (FR-06) | Hai `LinkedQueue` và biến đếm `_lien_tiep` | O(1) | Đảm bảo tối đa 3 xe ưu tiên liên tiếp rồi gọi 1 xe thường (nếu có) | Không cần sắp xếp hay priority queue phức tạp |
| Xe rời hàng chờ (FR-07) | `LinkedQueue.roi_hang` | O(n) | Duyệt tìm biển số và nối lại con trỏ tại chỗ, giữ nguyên thứ tự hàng | Không dùng `dict` vì phải giữ thứ tự hàng đợi |
| Lịch sạc có Hoàn tác, Làm lại (FR-03) | `list` (`ds_lich`) + hai `LinkedStack` (`_lich_su`, `_lam_lai`) | `push`/`pop`/`clear` O(1); `huy_lich`/khôi phục vị trí O(n) | Ngăn xếp LIFO tự nhiên cho thao tác gần nhất khi Hoàn tác và Làm lại; `clear()` O(1) khi có thao tác mới | Lưu bản sao toàn bộ `ds_lich` mỗi bước tốn O(n) bộ nhớ mỗi thao tác |
| Danh sách 5 xe vừa gọi (FR-06) | `collections.deque(maxlen=5)` | `append` O(1) | Tự động loại bỏ xe cũ nhất khi đầy 5 xe | `list` phải kiểm tra độ dài và xóa đầu `pop(0)` |
| Tính tiền theo bậc (FR-08) | Đệ quy trên danh sách `bang_gia` | O(b²) do cắt lát `bang_gia[1:]` (với số bậc $b$ rất nhỏ, $b = 3$, thực tế O(1)) | Gọn, rõ ràng theo đúng yêu cầu không dùng vòng lặp | Vòng lặp bị cấm theo đặc tả FR-08 |

## 2. Độ phức tạp các phương thức

| Phương thức | Big-O (xấu nhất) | Lý do (một câu) |
|---|---|---|
| `LinkedQueue.enqueue` | O(1) | Nối trực tiếp node mới vào sau `tail` và tăng `_size`. |
| `LinkedQueue.dequeue` | O(1) | Lấy giá trị ở `head`, dời `head = head.next` (cập nhật `tail = None` nếu rỗng) và giảm `_size`. |
| `LinkedQueue.roi_hang` | O(n) | Duyệt tuần tự từ `head` để tìm node có giá trị cần xóa; xấu nhất đi qua hết $n$ node. |
| `LichSac.huy_lich` | O(n) | Tìm vị trí biển số trong `ds_lich` bằng `index` và xóa bằng `pop(vi_tri)` (dồn các phần tử phía sau). |
| `LichSac.hoan_tac` (thao tác huỷ) | O(n) | Lấy bản ghi từ `_lich_su` tốn O(1), nhưng chèn lại biển số vào đúng `vi_tri` cũ bằng `ds_lich.insert` tốn O(n). |
| `TramSac.xe_den` | O(n) | Phải kiểm tra biển số trùng trên hai hàng chờ trước khi `enqueue` O(1). |
| `TramSac.goi_xe` | O(1) | Chỉ kiểm tra biến `_lien_tiep`, gọi `dequeue()` ở một trong hai hàng và `append` vào `gan_day`. |

## 3. Số đo hiệu năng (chức năng 10 trên máy của bạn)

```text
n | list.pop(0) (ms) | LinkedQueue (ms) | deque (ms)
20000 | 26.2 | 2.5 | 0.6
40000 | 124.3 | 5.1 | 1.1
80000 | 509.1 | 10.4 | 2.3
```

Nhận xét: khi n gấp đôi, thời gian của `list.pop(0)` tăng khoảng **4 lần** (26.2 → 124.3 → 509.1 ms) vì mỗi lần lấy đầu phải dồn toàn bộ phần còn lại, tổng chi phí là **O(n²)**. Ngược lại, cả `LinkedQueue` (2.5 → 5.1 → 10.4 ms) và `collections.deque` (0.6 → 1.1 → 2.3 ms) chỉ tăng khoảng **2 lần** khi n gấp đôi, thể hiện đúng độ phức tạp tuyến tính **O(n)** (mỗi lần lấy đầu là O(1)). Do `deque` được cài đặt tối ưu bằng C nên nhanh hơn `LinkedQueue` viết bằng Python thuần khoảng 4–5 lần. Kết luận: với hệ thống VoltGo thực tế, tuyệt đối không dùng `list.pop(0)`; nên dùng `collections.deque` khi chỉ cần thao tác hai đầu, hoặc `LinkedQueue` khi cần tự quản lý con trỏ và thao tác nội bộ như rời hàng giữa chừng.

## 4. Phân tích mã do AI sinh (ai_thong_ke.py)

| Hàm | Đúng/Sai với yêu cầu | Big-O | Giải thích |
|---|---|---|---|
| `ai_tong_kwh` | Đúng | O(n) | Duyệt một lượt cộng dồn `phien["kwh"]`; ví dụ 10 và 20 cho tổng 30, không sửa đầu vào. |
| `ai_bo_phien_xong` | Sai | O(n²) | Xóa trực tiếp bằng `ds_phien.remove(phien)` ngay khi đang duyệt `for` nên làm thay đổi `ds_phien` đầu vào và bỏ sót phần tử khi có hai phiên `"xong"` đứng liền nhau. |
| `ai_dem_luot` | Đúng | O(n²) | Cho kết quả đúng theo thứ tự xuất hiện đầu tiên (`A, B, A` → `[('A', 2), ('B', 1)]`), nhưng tạo list kiểm tra và gọi `ds_bien_so.count(bs)` bên trong vòng lặp nên tốn O(n²). |
