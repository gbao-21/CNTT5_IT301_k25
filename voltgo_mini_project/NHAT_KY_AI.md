# NHẬT KÝ DÙNG AI – MINI PROJECT VOLTGO STATION

## 1. Các cuộc trò chuyện với AI (Phần 2)

| STT | Công cụ | Link chia sẻ | Dùng cho mục nào |
|---|---|---|---|
| 1 | ChatGPT / Antigravity | *(dán link chia sẻ nếu có)* | FR-05 đến FR-11 (`tram_sac.py`, `tien_sac.py`, `do_hieu_nang.py`, `main.py`, `ai_thong_ke.py`) |

## 2. Giữ – sửa – loại bỏ (ai_thong_ke.py)

| Hàm | Quyết định (giữ / sửa / loại bỏ) | Dữ liệu thử chứng minh | Lý do |
|---|---|---|---|
| `ai_tong_kwh` | Giữ | `[{"kwh": 10}, {"kwh": 20}]` → `30`; `[]` → `0` | Đúng yêu cầu, độ phức tạp O(n), không làm đổi danh sách đầu vào. |
| `ai_bo_phien_xong` | Sửa (`bo_phien_xong`) | Hai phiên `"xong"` liên tiếp `["xong", "xong", "dang_sac"]` | Hàm AI vừa bỏ sót phiên `"xong"` thứ hai do xóa trong lúc duyệt, vừa sửa trực tiếp `ds_phien` và tốn O(n²). Bản sửa tạo list mới trong 1 lượt O(n). |
| `ai_dem_luot` | Giữ (ghi chú có thể tối ưu bằng `dict`) | `["A", "B", "A"]` → `[("A", 2), ("B", 1)]` | Trả đúng kết quả và giữ thứ tự xuất hiện đầu tiên, tuy nhiên độ phức tạp O(n²) do gọi `.count()` trong vòng lặp. |

## 3. Mã AI viết cho bạn ở Phần 2: một chỗ AI viết sai hoặc chưa đủ và cách bạn phát hiện

- **Chỗ chưa đủ đã phát hiện**:
  1. Trong `tram_sac.py`, hàm `xe_den` kiểm tra `isinstance(pin_text, float)` nhưng chưa chặn giá trị kiểu `bool` (`True`/`False`, vì trong Python `bool` kế thừa `int` nên `int(True) == 1` sẽ lọt qua kiểm tra pin `0..100`). Đã bổ sung kiểm tra `isinstance(pin_text, (bool, float))`.
  2. Trong `main.py`, lựa chọn menu `input("Chọn chức năng (0-10): ")` chưa gọi `.strip()`, dễ báo sai khi người dùng gõ thừa dấu cách. Đã bổ sung `.strip()`.
- **Kiểm thử tích hợp**: Đã chạy đầy đủ bộ test công khai (`test_cong_khai.py`, gồm cả kiểm thử CLI menu `main.py`) và bộ test bổ sung (`test_cua_toi.py`) kiểm tra toàn bộ các trường hợp biên sau khi hoàn thiện Phần 1 (`ctdl.py`, `lich_sac.py`).
