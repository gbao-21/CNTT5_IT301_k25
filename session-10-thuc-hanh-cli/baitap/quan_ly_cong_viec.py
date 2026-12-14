class StackCongViec:
    def __init__(self):
        self.items = []

    # Thêm công việc vào đỉnh Stack
    def push(self, cong_viec):
        self.items.append(cong_viec)

    # Lấy và loại bỏ công việc ở đỉnh Stack
    def pop(self):
        if not self.items:
            return None

        return self.items.pop()

    # Lấy công việc ở đỉnh nhưng không loại bỏ
    def peek(self):
        if not self.items:
            return None

        return self.items[-1]

    # Hiển thị một công việc
    def in_cong_viec(self, cong_viec):
        print(f"Mã công việc: {cong_viec['ma']}")
        print(f"Tên công việc: {cong_viec['ten']}")
        print(f"Ngày thực hiện: {cong_viec['ngay']}")
        print(f"Trạng thái: {cong_viec['trang_thai']}")
        print("-" * 40)

    # Hiển thị từ đỉnh xuống đáy Stack
    def hien_thi(self):
        if not self.items:
            print("Danh sách công việc đang trống.")
            return

        for cong_viec in reversed(self.items):
            self.in_cong_viec(cong_viec)

    # Tìm công việc theo mã
    def tim_theo_ma(self, ma):
        for cong_viec in reversed(self.items):
            if cong_viec["ma"].casefold() == ma.casefold():
                return cong_viec

        return None

    # Tìm các công việc có tên chứa từ khóa
    def tim_theo_ten(self, tu_khoa):
        ket_qua = []

        for cong_viec in reversed(self.items):
            if tu_khoa.casefold() in cong_viec["ten"].casefold():
                ket_qua.append(cong_viec)

        return ket_qua

    # Cập nhật thông tin công việc theo mã
    def cap_nhat(self, ma):
        cong_viec = self.tim_theo_ma(ma)

        if cong_viec is None:
            print("Không tìm thấy công việc.")
            return

        print("Thông tin hiện tại:")
        self.in_cong_viec(cong_viec)
        print("Nhấn Enter nếu muốn giữ nguyên thông tin.")

        ten_moi = input("Tên công việc mới: ").strip()
        ngay_moi = input("Ngày thực hiện mới (dd/mm/yyyy): ").strip()
        trang_thai_moi = input("Trạng thái mới: ").strip()

        if ten_moi:
            cong_viec["ten"] = ten_moi

        if ngay_moi:
            cong_viec["ngay"] = ngay_moi

        if trang_thai_moi:
            cong_viec["trang_thai"] = trang_thai_moi

        print("Đã cập nhật công việc.")


def main():
    stack = StackCongViec()

    while True:
        print("\n--------------- QUẢN LÝ CÔNG VIỆC -----------------")
        print("1. Thêm mới 1 công việc")
        print("2. Hiển thị tất cả công việc")
        print("3. Tìm kiếm công việc theo mã công việc")
        print("4. Tìm kiếm công việc theo tên công việc")
        print("5. Cập nhật thông tin công việc")
        print("6. Thoát")

        lua_chon = input("Nhập lựa chọn: ").strip()

        if lua_chon == "1":
            ma = input("Mã công việc: ").strip()

            if not ma:
                print("Mã công việc không được để trống.")
                continue

            if stack.tim_theo_ma(ma) is not None:
                print("Mã công việc đã tồn tại.")
                continue

            ten = input("Tên công việc: ").strip()
            ngay = input("Ngày thực hiện (dd/mm/yyyy): ").strip()
            trang_thai = input("Trạng thái: ").strip()

            if not ten or not ngay or not trang_thai:
                print("Vui lòng nhập đầy đủ thông tin.")
                continue

            cong_viec = {
                "ma": ma,
                "ten": ten,
                "ngay": ngay,
                "trang_thai": trang_thai
            }

            stack.push(cong_viec)
            print("Thêm công việc thành công.")

        elif lua_chon == "2":
            stack.hien_thi()

        elif lua_chon == "3":
            ma = input("Nhập mã cần tìm: ").strip()
            cong_viec = stack.tim_theo_ma(ma)

            if cong_viec is None:
                print("Không tìm thấy công việc.")
            else:
                stack.in_cong_viec(cong_viec)

        elif lua_chon == "4":
            tu_khoa = input("Nhập tên hoặc một phần tên: ").strip()

            if not tu_khoa:
                print("Vui lòng nhập từ khóa tìm kiếm.")
                continue

            ket_qua = stack.tim_theo_ten(tu_khoa)

            if not ket_qua:
                print("Không tìm thấy công việc.")
            else:
                print(f"Tìm thấy {len(ket_qua)} công việc:")

                for cong_viec in ket_qua:
                    stack.in_cong_viec(cong_viec)

        elif lua_chon == "5":
            ma = input("Nhập mã công việc cần cập nhật: ").strip()
            stack.cap_nhat(ma)

        elif lua_chon == "6":
            print("Đã thoát chương trình.")
            break

        else:
            print("Lựa chọn không hợp lệ. Vui lòng chọn từ 1 đến 6.")


if __name__ == "__main__":
    main()