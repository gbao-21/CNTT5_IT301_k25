"""Bộ test công khai. Chạy trong thư mục medcare_clinic: python -m pytest -q test_cong_khai.py
Đạt hết bộ này CHƯA CHẮC được đủ điểm: giảng viên chấm thêm bằng bộ kiểm tra ẩn với nhiều trường hợp biên hơn.
Không sửa file này.
"""
import os
import subprocess
import sys

from ctdl import LinkedQueue, LinkedStack
from lich_kham import LichKham
from phong_kham import PhongKham
from vien_phi import vien_phi
from ai_thong_ke import bo_ho_so_da_kham


# ---------- Phần 1 ----------
def test_queue_vao_truoc_ra_truoc():
    q = LinkedQueue()
    for x in ["A", "B", "C"]:
        q.enqueue(x)
    assert q.size() == 3
    assert [q.dequeue(), q.dequeue()] == ["A", "B"]
    assert q.size() == 1


def test_queue_roi_hang_benh_nhan_giua():
    q = LinkedQueue()
    for x in ["A", "B", "C"]:
        q.enqueue(x)
    assert q.roi_hang("B") is True
    assert q.to_list() == ["A", "C"]


def test_stack_vao_sau_ra_truoc():
    s = LinkedStack()
    for x in [1, 2, 3]:
        s.push(x)
    assert s.peek() == 3
    assert [s.pop(), s.pop()] == [3, 2]
    assert s.size() == 1


def test_lich_dat_huy_hoan_tac():
    lich = LichKham()
    lich.dat_lich("BN-1001")
    lich.dat_lich("BN-1002")
    assert lich.huy_lich("BN-1001") is True
    assert lich.ds_lich == ["BN-1002"]
    assert lich.hoan_tac() == "BN-1001"
    assert lich.ds_lich == ["BN-1001", "BN-1002"]


def test_lich_lam_lai():
    lich = LichKham()
    lich.dat_lich("BN-1001")
    lich.hoan_tac()
    assert lich.lam_lai() == "BN-1001"
    assert lich.ds_lich == ["BN-1001"]


# ---------- Phần 2 ----------
def test_phong_kham_xep_hang_va_goi_kham():
    pk = PhongKham()
    assert pk.tiep_nhan("bn-1001", "9") == ("uu_tien", "BN-1001")
    assert pk.tiep_nhan("CC-2002", "3") == ("thuong", "CC-2002")
    assert pk.goi_kham() == "BN-1001"
    assert pk.goi_kham() == "CC-2002"
    assert pk.goi_kham() is None


def test_vien_phi_vi_du():
    assert vien_phi(12) == 5450000


def test_bo_ho_so_da_kham_vi_du():
    ds = [{"ma_bn": "BN-1001", "vien_phi": 500000, "trang_thai": "da_kham"},
          {"ma_bn": "BN-2002", "vien_phi": 950000, "trang_thai": "dang_kham"}]
    assert [hs["ma_bn"] for hs in bo_ho_so_da_kham(ds)] == ["BN-2002"]


KEYS = ["1", "BN-1024", "9", "1", "CC-1122", "4", "4", "2", "5", "BN-1024", "7", "8",
        "9", "12", "11", "0"]


def test_chuong_trinh_menu():
    thu_muc = os.path.dirname(os.path.abspath(__file__))
    env = dict(os.environ, PYTHONIOENCODING="utf-8")
    r = subprocess.run([sys.executable, "main.py"], input="\n".join(KEYS) + "\n", capture_output=True,
                       text=True, encoding="utf-8", timeout=20, cwd=thu_muc, env=env)
    assert "Traceback" not in r.stderr, r.stderr
    can_co = ["Đã xếp BN-1024 vào hàng ưu tiên.", "Đã xếp CC-1122 vào hàng thường.",
              "Ưu tiên (1): BN-1024", "Thường (1): CC-1122", "Mời bệnh nhân BN-1024 vào phòng khám.",
              "Đã đặt lịch cho BN-1024.", "Đã hoàn tác thao tác của BN-1024.", "Lịch khám: trống",
              "Đã làm lại thao tác của BN-1024.", "Viện phí 12 ngày: 5.450.000đ",
              "Lựa chọn không hợp lệ, vui lòng nhập số từ 0 đến 10.", "Tạm biệt!"]
    vi_tri = 0
    for dong in can_co:
        k = r.stdout.find(dong, vi_tri)
        assert k >= 0, f'không thấy "{dong}" (hoặc sai thứ tự)'
        vi_tri = k + len(dong)
