"""Phần 2 (AI-2): ba hàm do trợ lý AI viết cho báo cáo cuối ngày. KHÔNG sửa ba hàm ai_*.
Mỗi hồ sơ là dict, ví dụ {"ma_bn": "BN-1024", "vien_phi": 500000, "trang_thai": "da_kham"}.
Ghi đánh giá giữ / sửa / loại bỏ vào NHAT_KY_AI.md; viết bản sửa ở cuối file.
"""


def ai_tong_vien_phi(ds_ho_so):
    """Yêu cầu gửi AI: tổng viện phí của mọi hồ sơ."""
    tong = 0
    for hs in ds_ho_so:
        tong += hs["vien_phi"]
    return tong


def ai_bo_ho_so_da_kham(ds_ho_so):
    """Yêu cầu gửi AI: trả về list các hồ sơ chưa khám xong (trang_thai khác "da_kham"), giữ thứ tự,
    không làm thay đổi ds_ho_so."""
    for hs in ds_ho_so:
        if hs["trang_thai"] == "da_kham":
            ds_ho_so.remove(hs)
    return ds_ho_so


def ai_dem_luot_kham(ds_ma_bn):
    """Yêu cầu gửi AI: với mỗi mã bệnh nhân, đếm số lượt khám; trả list (ma_bn, so_luot) theo thứ tự
    xuất hiện đầu tiên."""
    ket_qua = []
    for ma in ds_ma_bn:
        if ma not in [cap[0] for cap in ket_qua]:
            ket_qua.append((ma, ds_ma_bn.count(ma)))
    return ket_qua


def bo_ho_so_da_kham(ds_ho_so):
    """Bản sửa của ai_bo_ho_so_da_kham: đúng yêu cầu, O(n), không sửa ds_ho_so."""
    # HOAN_THIEN
    pass
