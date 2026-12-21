"""Phần 2 (AI-1): tính viện phí nội trú theo bậc, bằng đệ quy."""

# Mỗi bậc: (số ngày của bậc, đơn giá đồng/ngày); bậc cuối không giới hạn (None).
BANG_GIA = [(3, 500000), (7, 450000), (None, 400000)]


def vien_phi(so_ngay, bang_gia=BANG_GIA):
    """Viện phí cho so_ngay (số nguyên >= 0) theo bảng giá bậc thang, tính bằng đệ quy trên bang_gia.
    Không dùng for, while, comprehension, sum(), map(), reduce().
    Ví dụ: vien_phi(12) = 3*500000 + 7*450000 + 2*400000 = 5450000; vien_phi(0) = 0."""
    # HOAN_THIEN
    pass


def dinh_dang_tien(so_tien):
    """Có sẵn. 5450000 -> "5.450.000đ"."""
    return f"{so_tien:,}".replace(",", ".") + "đ"
