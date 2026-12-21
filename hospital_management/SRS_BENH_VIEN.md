# ĐẶC TẢ YÊU CẦU PHẦN MỀM
## MEDCARE CLINIC
### Hệ thống điều phối khám chữa bệnh – Phiên bản 1.0

| Thông tin | Nội dung |
|---|---|
| Dự án | Mini project 01 – Cấu trúc dữ liệu và giải thuật (IT301) |
| Loại tài liệu | Software Requirements Specification (SRS) |
| Người thực hiện | Cá nhân sinh viên |
| Mã nguồn khởi đầu | Thư mục `medcare_clinic/` |
| Hình thức nộp | Link repository GitHub trên Portal |

---

## 1. Giới thiệu

### 1.1 Mục đích
Tài liệu mô tả yêu cầu của **MedCare Clinic**, chương trình dòng lệnh giúp nhân viên y tế / điều dưỡng tiếp đón xếp hàng bệnh nhân chờ khám, gọi bệnh nhân vào phòng khám, quản lý lịch hẹn khám đặt trước và tính viện phí nội trú theo bậc. Tài liệu dành cho người phát triển (sinh viên) và người nghiệm thu (giảng viên).

### 1.2 Phạm vi
- **Trong phạm vi:** hàng chờ hai mức ưu tiên, lịch khám có Hoàn tác/Làm lại, tính viện phí theo bậc, đo hiệu năng hàng đợi, giao diện menu dòng lệnh.
- **Ngoài phạm vi:** lưu trữ ra file hoặc cơ sở dữ liệu, giao diện đồ hoạ, nhiều phòng khám/chuyên khoa, thanh toán bảo hiểm thật.

### 1.3 Thuật ngữ

| Thuật ngữ | Định nghĩa |
|---|---|
| Hàng ưu tiên / hàng thường | Hàng chờ của bệnh nhân có mức độ khẩn cấp từ 7 đến 10 / từ 1 đến 6 |
| Gọi khám | Lấy một bệnh nhân khỏi hàng chờ để mời vào phòng khám |
| Lịch khám | Danh sách mã bệnh nhân đặt lịch khám trong ngày, theo thứ tự lượt |
| Mã bệnh nhân hợp lệ | Dạng 2 chữ cái ASCII, dấu `-`, 4 chữ số; ví dụ `BN-1024`, `CC-0015` |
| AI-0 / AI-1 / AI-2 | Không dùng AI / được dùng AI, có nhật ký / phản biện mã do AI viết sẵn |

---

## 2. Mô tả tổng quan

### 2.1 Bối cảnh sản phẩm
Phòng khám đa khoa MedCare đang ghi sổ chờ khám bằng giấy. Vào giờ cao điểm sáng, các ca sốt cao, đau cấp hoặc người cao tuổi cần khám sớm phải chờ quá lâu; ngược lại nếu ưu tiên tuyệt đối các ca mức độ cao thì bệnh nhân khám định kỳ/tái khám ở hàng thường bị bỏ quên. MedCare Clinic thay sổ giấy bằng một chương trình chạy trên máy tính tại quầy tiếp đón.

### 2.2 Kiến trúc

| Module | Trách nhiệm | Mức AI |
|---|---|---|
| `ctdl.py` | Thư viện hàng đợi, ngăn xếp tự cài (FR-01, FR-02) | AI-0 |
| `lich_kham.py` | Lịch khám, Hoàn tác, Làm lại (FR-03) | AI-0 |
| `test_cua_toi.py` | Kiểm thử thư viện và lịch khám (FR-04) | AI-0 |
| `phong_kham.py` | Tiếp nhận xếp hàng, gọi khám, rời hàng (FR-05 – FR-07) | AI-1 |
| `vien_phi.py` | Tính viện phí nội trú theo bậc (FR-08) | AI-1 |
| `do_hieu_nang.py` | Đo hiệu năng hàng đợi (FR-09) | AI-1 |
| `main.py` | Giao diện menu (FR-10) | AI-1 |
| `ai_thong_ke.py` | Báo cáo cuối ngày do AI viết, cần phản biện (FR-11) | AI-2 |

### 2.3 Người dùng
Nhân viên tiếp đón / điều dưỡng phòng khám: thao tác qua menu, nhập mã bệnh nhân, mức độ khẩn cấp (1–10), số ngày nằm viện; không cần kiến thức lập trình.

### 2.4 Ràng buộc thiết kế
- **C-01:** Python 3.10 trở lên, chỉ thư viện chuẩn (`pytest` dùng cho kiểm thử).
- **C-02:** `LinkedQueue`, `LinkedStack` lưu dữ liệu bằng các `Node` nối nhau, không dùng `list` hay `deque` bên trong.
- **C-03:** Không dùng `dict`, `set` làm công cụ tra cứu nhanh.
- **C-04:** Giữ nguyên tên file, lớp, hàm, tham số, thuộc tính và các hàm ghi `"Có sẵn"` trong mã khởi đầu; chỉ viết mã tại `# HOAN_THIEN`.
- **C-05:** Hàm nghiệp vụ không gọi `input()`, `print()`; báo lỗi bằng `ValueError`/`IndexError` với đúng thông báo của tài liệu.
- **C-06:** Test dùng `assert`; kiểm tra ngoại lệ bằng `try/except` (không dùng `pytest.raises`).

---

## 3. Yêu cầu cụ thể

### 3.1 Yêu cầu chức năng

#### Nhóm A – Thư viện và lịch khám (AI-0)

| Mã | Yêu cầu |
|---|---|
| **FR-01** | `LinkedQueue` (`head`, `tail`, `_size`; có sẵn `is_empty`, `peek`, `to_list`): `enqueue(value)` thêm cuối `O(1)`; `dequeue()` lấy đầu `O(1)`, rỗng báo `IndexError("hàng đợi rỗng")`, lấy phần tử cuối thì `head = tail = None`; `size()` `O(1)`; `roi_hang(value)` bỏ node đầu tiên có giá trị `value`, trả `True`/`False`, giữ đúng `head`, `tail`, `_size` ở mọi vị trí (đầu, giữa, cuối, duy nhất). |
| **FR-02** | `LinkedStack` (`head` là đỉnh, `_size`; có sẵn `is_empty`): `push`, `pop`, `peek`, `size`, `clear` đều `O(1)`; `pop`, `peek` khi rỗng báo `IndexError("ngăn xếp rỗng")`. |
| **FR-03** | `LichKham` (`ds_lich`, hai `LinkedStack` là `_lich_su` và `_lam_lai`): `dat_lich(ma_bn)` thêm cuối, ghi `("dat", ma_bn)`, trùng báo `ValueError("Bệnh nhân đã có lịch khám")`; `huy_lich(ma_bn)` bỏ mã bệnh nhân, ghi `("huy", ma_bn, vi_tri)`, trả `True`/`False`; `hoan_tac()` đưa `ds_lich` về trước thao tác gần nhất, đẩy thao tác sang `_lam_lai`, trả mã bệnh nhân hoặc `None`; `lam_lai()` làm lại thao tác vừa hoàn tác, ghi lại vào `_lich_su`, trả mã bệnh nhân hoặc `None`. Mọi thao tác mới thành công làm mất các thao tác chờ làm lại. |
| **FR-04** | Bộ test `test_cua_toi.py` có ít nhất 6 hàm test cho FR-01 – FR-03, tập trung vào trường hợp biên (rỗng, một phần tử, lấy hết rồi thêm lại, phần tử ở đầu/cuối, thao tác mới sau hoàn tác). |

#### Nhóm B – Ứng dụng phòng khám (AI-1, AI-2)

| Mã | Yêu cầu |
|---|---|
| **FR-05** | `PhongKham.tiep_nhan(ma_bn_text, muc_do_text)`: chuẩn hoá mã bệnh nhân bằng `chuan_hoa_ma_bn` (có sẵn; sai báo `ValueError("Mã bệnh nhân không hợp lệ")`); mức độ khẩn cấp là số nguyên `1–10`, sai báo `ValueError("Mức độ khẩn cấp phải là số nguyên từ 1 đến 10")`; bệnh nhân đã có ở một trong hai hàng báo `ValueError("Bệnh nhân đã có trong hàng chờ")`; mức độ từ `7` trở lên (`>= NGUONG_UU_TIEN`) vào cuối hàng ưu tiên, trả `("uu_tien", ma_bn)`, còn lại (`1–6`) vào cuối hàng thường, trả `("thuong", ma_bn)`. |
| **FR-06** | `PhongKham.goi_kham()`: gọi bệnh nhân ở hàng ưu tiên trước, trừ khi đã gọi `3` bệnh nhân ưu tiên liên tiếp và hàng thường có người thì gọi `1` bệnh nhân thường (đếm lại từ 0). Mỗi hàng vào trước ra trước. Bệnh nhân được gọi lưu vào `gan_day` (`deque` giữ 5 người gần nhất). Hai hàng rỗng trả `None`. `so_cho()` trả `(số người hàng ưu tiên, số người hàng thường)`. Ví dụ: ưu tiên U1–U5, thường T1, T2 → U1, U2, U3, T1, U4, U5, T2. |
| **FR-07** | `PhongKham.roi_hang(ma_bn_text)`: chuẩn hoá mã bệnh nhân, bỏ bệnh nhân ở hàng ưu tiên, không có thì ở hàng thường; trả `True`/`False`. |
| **FR-08** | `vien_phi(so_ngay, bang_gia=BANG_GIA)` tính bằng đệ quy (không vòng lặp, comprehension, `sum`, `map`, `reduce`), đúng với mọi bảng giá dạng `[(số ngày của bậc, đơn giá), ..., (None, đơn giá)]`. Bảng mặc định: 3 ngày đầu `500.000đ`/ngày, 7 ngày tiếp `450.000đ`/ngày, còn lại `400.000đ`/ngày; `vien_phi(12) = 5450000`. |
| **FR-09** | `do_goi_het(cac_n)`: với mỗi `n`, dựng sẵn `list`, `LinkedQueue`, `deque` `n` phần tử rồi đo bằng `timeit` (`number=1`) thời gian lấy hết bằng `pop(0)`, `dequeue()`, `popleft()`; trả list `(n, ms_list, ms_linked, ms_deque)`, làm tròn 1 chữ số thập phân. |
| **FR-10** | `main.py`: menu 11 chức năng theo mục 3.2; không dừng vì lỗi nhập liệu; chỉ thoát khi chọn `0`. |
| **FR-11** | Đánh giá ba hàm `ai_*` trong `ai_thong_ke.py` (giữ, sửa hay loại bỏ, kèm dữ liệu thử). Viết `bo_ho_so_da_kham(ds_ho_so)`: trả list mới các hồ sơ có `trang_thai` khác `"da_kham"`, giữ thứ tự, không sửa đầu vào, chạy `O(n)`. |

---

### 3.2 Giao diện người dùng
Mỗi lượt in `Chọn chức năng (0-10): `, thực hiện, rồi in một dòng trống. Danh sách nối bằng `", "`, rỗng in `"trống"`. Lỗi `ValueError` in thành `Lỗi: <thông báo>`.

| Chức năng | Nhập | Kết quả hiển thị |
|---|---|---|
| 1. Tiếp nhận bệnh nhân | `Mã bệnh nhân: `<br>`Mức độ khẩn cấp (1-10): ` | `Đã xếp <mã BN> vào hàng ưu tiên.` / `Đã xếp <mã BN> vào hàng thường.` |
| 2. Gọi bệnh nhân vào khám | | `Mời bệnh nhân <mã BN> vào phòng khám.` / `Không có bệnh nhân đang chờ.` |
| 3. Bệnh nhân rời hàng chờ | `Mã bệnh nhân: ` | `Bệnh nhân <mã BN> đã rời hàng chờ.` / `Lỗi: Không tìm thấy bệnh nhân trong hàng chờ` |
| 4. Xem hàng chờ | | `Ưu tiên (<n>): <ds>`<br>`Thường (<n>): <ds>`<br>`Vừa gọi: <ds, cũ trước>` |
| 5. Đặt lịch khám | `Mã bệnh nhân: ` | `Đã đặt lịch cho <mã BN>.` |
| 6. Huỷ lịch khám | `Mã bệnh nhân: ` | `Đã huỷ lịch của <mã BN>.` / `Lỗi: Không có lịch của bệnh nhân này` |
| 7. Hoàn tác lịch | | `Đã hoàn tác thao tác của <mã BN>.` / `Không có thao tác để hoàn tác.` |
| 8. Làm lại lịch | | `Đã làm lại thao tác của <mã BN>.` / `Không có thao tác để làm lại.` |
| 9. Tính viện phí nội trú | `Số ngày nằm viện: ` | `Viện phí <k> ngày: <số tiền>đ` (dùng `dinh_dang_tien`) / `Lỗi: Số ngày phải là số nguyên từ 1 đến 90` |
| 10. Đo hiệu năng hàng đợi | | Dòng tiêu đề `n | list.pop(0) (ms) | LinkedQueue (ms) | deque (ms)`, rồi một dòng cho mỗi `n = 20000, 40000, 80000` |
| 0. Thoát | | `Tạm biệt!` |
| Lựa chọn khác | | `Lựa chọn không hợp lệ, vui lòng nhập số từ 0 đến 10.` |

- Chức năng 5–8 in thêm `Lịch khám: <ds>` sau thông báo, trừ khi báo `"Lỗi: Mã bệnh nhân không hợp lệ"` hoặc `"Lỗi: Bệnh nhân đã có lịch khám"`.
- Màn hình đầu tiên in tiêu đề `===== MEDCARE - QUẢN LÝ PHÒNG KHÁM =====` và danh sách chức năng dạng `1. Tiếp nhận bệnh nhân` … `0. Thoát` (có sẵn trong `main.py`).

---

### 3.3 Yêu cầu phi chức năng

| Mã | Yêu cầu |
|---|---|
| **NFR-01** | Hiệu năng: thao tác `enqueue`, `dequeue`, `push`, `pop`, `peek`, `size`, `clear`, `goi_kham` `O(1)`; `tiep_nhan`, `roi_hang`, `huy_lich` `O(n)`. |
| **NFR-02** | Độ tin cậy: chương trình không dừng vì lỗi với mọi dữ liệu nhập (chữ, số âm, để trống, mã bệnh nhân sai). |
| **NFR-03** | Bảo trì: tên `snake_case`, có chú thích ở đoạn xử lý chính; `main.py` chỉ gọi hàm của các module, không lặp logic nghiệp vụ. |
| **NFR-04** | Kiểm thử: `python -m pytest -q` trong `medcare_clinic` chạy bộ test công khai và FR-04, tất cả xanh. |

---

## 4. Bàn giao và nghiệm thu

### 4.1 Sản phẩm bàn giao
- Repository GitHub `[Tên Lớp]_IT301_MiniProject01` chứa toàn bộ thư mục `hospital_management` (không có `__pycache__`, `.pytest_cache`); nộp link lên Portal trước hạn.
- `PHAN_TICH.md`: lựa chọn cấu trúc dữ liệu cho từng chức năng (cấu trúc, Big-O, lý do, phương án đã loại); Big-O các phương thức chính; số đo FR-09 trên máy mình và nhận xét khi `n` gấp đôi; phân tích ba hàm `ai_*`.
- `NHAT_KY_AI.md`: link các cuộc trò chuyện với AI, bảng giữ – sửa – loại bỏ cho ba hàm `ai_*`, ít nhất một chỗ AI viết sai hoặc các trường hợp biên đã dùng để kiểm chứng.

### 4.2 Quy định dùng AI
Nhóm A (FR-01 – FR-04) không dùng AI. Nhóm B được dùng AI, phải ghi nhật ký và tự chạy thử. Sinh viên không giải thích được mã nhóm A của mình ở buổi chữa bài thì không được tính điểm phần đó.

### 4.3 Nghiệm thu
- Bộ test công khai (`test_cong_khai.py`) kiểm tra trường hợp cơ bản; bộ kiểm tra ẩn của giảng viên chạy thêm trường hợp biên, một kịch bản menu dài có dữ liệu sai, và chạy FR-04 trên các bản mã cố ý cài sai (mỗi bản sai bị test phát hiện mới được điểm).

| Hạng mục | Điểm | Cách chấm |
|---|---|---|
| Nhóm A: FR-01 (12), FR-02 (6), FR-03 (14), FR-04 (8) | 40 | Tự động |
| Nhóm B: FR-05 (5), FR-06 (7), FR-07 (1), FR-08 (6), FR-09 (2), FR-10 (9), FR-11 (8) | 38 | Tự động; nhật ký FR-11 chấm tay |
| `PHAN_TICH.md` | 17 | Chấm tay |
| Bàn giao đúng quy định | 5 | Chấm tay |
| **Tổng** | **100** | |
