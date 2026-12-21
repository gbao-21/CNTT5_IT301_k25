"""Phần 2 (AI-1): chương trình menu MedCare Clinic. Chạy: python main.py"""
from phong_kham import PhongKham, chuan_hoa_ma_bn
from lich_kham import LichKham
from vien_phi import vien_phi, dinh_dang_tien
from do_hieu_nang import do_goi_het

MENU = """===== MEDCARE - QUẢN LÝ PHÒNG KHÁM =====
1. Tiếp nhận bệnh nhân
2. Gọi bệnh nhân vào khám
3. Bệnh nhân rời hàng chờ
4. Xem hàng chờ
5. Đặt lịch khám
6. Huỷ lịch khám
7. Hoàn tác lịch
8. Làm lại lịch
9. Tính viện phí nội trú
10. Đo hiệu năng hàng đợi
0. Thoát"""


def noi(ds):
    """Nối list mã bệnh nhân thành chuỗi, rỗng thì "trống"."""
    return ", ".join(ds) if ds else "trống"


def main():
    """Vòng lặp menu: in MENU một lần, sau đó mỗi lượt hỏi "Chọn chức năng (0-10): ",
    làm chức năng tương ứng, in một dòng trống. Thông báo đúng từng chữ như mục 3.2 của tài liệu SRS.
    Không dừng vì lỗi ở bất kỳ thao tác nào."""
    # HOAN_THIEN
    pass


if __name__ == "__main__":
    main()
