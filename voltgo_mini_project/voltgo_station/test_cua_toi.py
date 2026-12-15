"""Bộ test bổ sung kiểm tra các trường hợp biên của VoltGo Station."""
from ctdl import LinkedQueue, LinkedStack
from lich_sac import LichSac
from tram_sac import TramSac, chuan_hoa_bien_so
from tien_sac import tien_sac, dinh_dang_tien
from ai_thong_ke import bo_phien_xong
from do_hieu_nang import do_goi_het


def assert_raises(exc_type, message, func):
    try:
        func()
    except exc_type as error:
        assert str(error) == message, f'báo "{error}", cần "{message}"'
        return
    raise AssertionError(f'phải báo {exc_type.__name__}("{message}")')


# ---------- Kiểm tra LinkedQueue ----------
def test_queue_rong_va_lay_het_roi_them_lai():
    q = LinkedQueue()
    assert q.is_empty() and q.size() == 0
    assert_raises(IndexError, "hàng đợi rỗng", q.dequeue)
    assert_raises(IndexError, "hàng đợi rỗng", q.peek)

    q.enqueue("A")
    assert q.head is q.tail and q.size() == 1
    assert q.dequeue() == "A"
    assert q.is_empty() and q.head is None and q.tail is None and q.size() == 0

    q.enqueue("B")
    assert q.head is q.tail and q.peek() == "B" and q.size() == 1


def test_queue_roi_hang_cac_bien():
    q = LinkedQueue()
    assert q.roi_hang("X") is False

    # Rời phần tử duy nhất
    q.enqueue("A")
    assert q.roi_hang("A") is True
    assert q.is_empty() and q.head is None and q.tail is None and q.size() == 0

    # Rời đầu, cuối (kiểm tra tail lùi đúng), giữa, và không có
    for x in ["A", "B", "C", "D"]:
        q.enqueue(x)
    assert q.roi_hang("A") is True and q.to_list() == ["B", "C", "D"] and q.size() == 3
    assert q.roi_hang("D") is True and q.tail.value == "C" and q.size() == 2
    q.enqueue("E")
    assert q.to_list() == ["B", "C", "E"] and q.tail.value == "E" and q.size() == 3
    assert q.roi_hang("Z") is False and q.size() == 3


# ---------- Kiểm tra LinkedStack ----------
def test_stack_rong_peek_clear():
    s = LinkedStack()
    assert s.is_empty() and s.size() == 0
    assert_raises(IndexError, "ngăn xếp rỗng", s.pop)
    assert_raises(IndexError, "ngăn xếp rỗng", s.peek)

    s.push("X")
    s.push("Y")
    assert s.size() == 2 and s.peek() == "Y" and s.size() == 2
    s.clear()
    assert s.is_empty() and s.size() == 0 and s.head is None
    s.push("Z")
    assert s.pop() == "Z" and s.is_empty()


# ---------- Kiểm tra LichSac ----------
def test_lich_sac_bien_va_xoa_lam_lai():
    lich = LichSac()
    assert lich.hoan_tac() is None
    assert lich.lam_lai() is None
    assert lich.huy_lich("51K-111.11") is False

    lich.dat_lich("51K-111.11")
    lich.dat_lich("51K-222.22")
    lich.dat_lich("51K-333.33")
    assert_raises(ValueError, "Xe đã có lịch sạc", lambda: lich.dat_lich("51K-222.22"))

    # Hủy phần tử giữa rồi hoàn tác -> khôi phục đúng vị trí
    assert lich.huy_lich("51K-222.22") is True
    assert lich.ds_lich == ["51K-111.11", "51K-333.33"]
    assert lich.hoan_tac() == "51K-222.22"
    assert lich.ds_lich == ["51K-111.11", "51K-222.22", "51K-333.33"]

    # Làm lại thao tác hủy
    assert lich.lam_lai() == "51K-222.22"
    assert lich.ds_lich == ["51K-111.11", "51K-333.33"]

    # Hoàn tác rồi thực hiện thao tác mới -> xóa sạch ngăn xếp làm lại
    assert lich.hoan_tac() == "51K-222.22"
    lich.dat_lich("51K-444.44")
    assert lich.lam_lai() is None
    assert lich.ds_lich == ["51K-111.11", "51K-222.22", "51K-333.33", "51K-444.44"]


# ---------- Kiểm tra TramSac ----------
def test_tram_luan_phien_va_gan_day():
    tram = TramSac()
    for i in range(1, 6):
        assert tram.xe_den(f"51K-100.0{i}", "10") == ("uu_tien", f"51K-100.0{i}")
    assert tram.xe_den("30A-200.01", "20") == ("thuong", "30A-200.01")
    assert tram.xe_den("30A-200.02", "100") == ("thuong", "30A-200.02")

    # 3 ưu tiên liên tiếp -> bắt buộc gọi 1 thường -> lại gọi ưu tiên
    goi = [tram.goi_xe() for _ in range(7)]
    assert goi == [
        "51K-100.01", "51K-100.02", "51K-100.03",
        "30A-200.01",
        "51K-100.04", "51K-100.05",
        "30A-200.02",
    ]
    # gan_day chỉ giữ tối đa 5 xe gần nhất, mới nhất ở cuối
    assert list(tram.gan_day) == ["51K-100.03", "30A-200.01", "51K-100.04", "51K-100.05", "30A-200.02"]


def test_tram_loi_du_lieu_va_roi_hang():
    tram = TramSac()
    assert chuan_hoa_bien_so(" 51k-123.45 ") == "51K-123.45"
    assert_raises(ValueError, "Biển số không hợp lệ", lambda: tram.xe_den("51K12345", "10"))
    for pin_sai in ["-1", "101", "abc", "12.5", 12.5, True]:
        assert_raises(ValueError, "Pin phải là số nguyên từ 0 đến 100", lambda: tram.xe_den("51K-123.45", pin_sai))

    tram.xe_den("51K-123.45", "0")
    assert_raises(ValueError, "Xe đã có trong hàng chờ", lambda: tram.xe_den("51K-123.45", "50"))
    assert tram.so_xe_cho() == (1, 0)
    assert tram.roi_hang("51k-123.45") is True
    assert tram.roi_hang("51K-123.45") is False
    assert tram.so_xe_cho() == (0, 0)


# ---------- Kiểm tra tien_sac, bo_phien_xong, do_goi_het ----------
def test_tien_sac_cac_moc():
    assert tien_sac(0) == 0
    assert tien_sac(10) == 35000
    assert tien_sac(30) == 115000
    assert tien_sac(35) == 137500
    assert tien_sac(8, [(5, 1000), (None, 2000)]) == 11000
    assert dinh_dang_tien(137500) == "137.500đ"


def test_bo_phien_xong_lien_tiep_khong_sua_goc():
    ds = [
        {"bien_so": "51K-111.11", "kwh": 10, "trang_thai": "xong"},
        {"bien_so": "51K-222.22", "kwh": 15, "trang_thai": "xong"},
        {"bien_so": "51K-333.33", "kwh": 20, "trang_thai": "dang_sac"},
        {"bien_so": "51K-444.44", "kwh": 25, "trang_thai": "xong"},
    ]
    ban_sao = [p.copy() for p in ds]
    kq = bo_phien_xong(ds)
    assert [p["bien_so"] for p in kq] == ["51K-333.33"]
    assert ds == ban_sao
    assert bo_phien_xong([]) == []


def test_do_goi_het():
    rows = do_goi_het([500, 1000])
    assert len(rows) == 2 and [r[0] for r in rows] == [500, 1000]
    assert all(len(r) == 4 and all(isinstance(v, float) for v in r[1:]) for r in rows)
