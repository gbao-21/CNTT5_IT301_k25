"""Phần 2 (AI-1): điều phối hai hàng chờ (ưu tiên, thường) của một phòng khám."""
from collections import deque
from ctdl import LinkedQueue

NGUONG_UU_TIEN = 7              # mức độ khẩn cấp từ 7 trở lên (1-10) vào hàng ưu tiên
TOI_DA_UU_TIEN_LIEN_TIEP = 3    # sau 3 bệnh nhân ưu tiên liên tiếp phải gọi 1 bệnh nhân thường (nếu có)
SO_BENH_NHAN_GAN_DAY = 5


def chuan_hoa_ma_bn(text):
    """Có sẵn. Bỏ khoảng trắng hai đầu, viết hoa. Hợp lệ khi có dạng 2 chữ cái ASCII, dấu -,
    4 chữ số (ví dụ BN-1024). Sai báo ValueError("Mã bệnh nhân không hợp lệ")."""
    ma = text.strip().upper()
    ok = (len(ma) == 7 and ma[:2].isalpha() and ma[:2].isascii()
          and ma[2] == "-" and ma[3:].isdigit())
    if not ok:
        raise ValueError("Mã bệnh nhân không hợp lệ")
    return ma


class PhongKham:
    def __init__(self):
        self.hang_uu_tien = LinkedQueue()
        self.hang_thuong = LinkedQueue()
        self._lien_tiep = 0                                 # số bệnh nhân ưu tiên vừa gọi liên tiếp
        self.gan_day = deque(maxlen=SO_BENH_NHAN_GAN_DAY)   # các bệnh nhân vừa gọi, mới nhất ở cuối

    def tiep_nhan(self, ma_bn_text, muc_do_text):
        """Xếp bệnh nhân vào hàng. Mã bệnh nhân chuẩn hoá bằng chuan_hoa_ma_bn.
        Mức độ khẩn cấp là số nguyên 1-10 (sai báo ValueError("Mức độ khẩn cấp phải là số nguyên từ 1 đến 10")).
        Bệnh nhân đã có trong một trong hai hàng báo ValueError("Bệnh nhân đã có trong hàng chờ").
        Mức độ >= NGUONG_UU_TIEN vào hàng ưu tiên.
        Trả về ("uu_tien" hoặc "thuong", mã bệnh nhân đã chuẩn hoá)."""
        # HOAN_THIEN
        pass

    def goi_kham(self):
        """Gọi bệnh nhân tiếp theo vào phòng khám, trả về mã bệnh nhân; hai hàng đều rỗng trả None.
        Hàng ưu tiên trước, trừ khi đã gọi TOI_DA_UU_TIEN_LIEN_TIEP bệnh nhân ưu tiên liên tiếp và hàng thường có người.
        Gọi một bệnh nhân thường thì đếm liên tiếp về 0. Bệnh nhân được gọi thêm vào gan_day."""
        # HOAN_THIEN
        pass

    def roi_hang(self, ma_bn_text):
        """Bệnh nhân rời hàng chờ (tìm ở hàng ưu tiên trước, rồi hàng thường). Trả True/False.
        Mã bệnh nhân sai định dạng báo ValueError("Mã bệnh nhân không hợp lệ")."""
        # HOAN_THIEN
        pass

    def so_cho(self):
        """Trả về (số bệnh nhân hàng ưu tiên, số bệnh nhân hàng thường)."""
        # HOAN_THIEN
        pass
