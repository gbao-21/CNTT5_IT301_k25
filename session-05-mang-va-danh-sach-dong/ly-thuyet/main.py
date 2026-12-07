"""Chương trình menu dòng lệnh quản lý danh sách điểm thi. Chạy: python main.py"""
from diem_thi import ScoreData


def read_int(prompt):
    """Đọc một số nguyên từ bàn phím; sai định dạng trả về None."""
    text = input(prompt).strip()
    try:
        return int(text)
    except ValueError:
        print("Lỗi: Vui lòng nhập số nguyên hợp lệ.")
        return None


def read_score(prompt):
    """Đọc điểm thi (số thực từ 0 đến 10); sai định dạng trả về None."""
    text = input(prompt).strip()
    try:
        score = float(text)
    except ValueError:
        print("Lỗi: Điểm thi phải là số thực từ 0 đến 10.")
        return None
    if not 0 <= score <= 10:
        print("Lỗi: Điểm thi phải nằm trong khoảng từ 0 đến 10.")
        return None
    return score


def show_menu():
    """In menu chính."""
    print()
    print("===== QUẢN LÝ DANH SÁCH ĐIỂM THI =====")
    print("1. Khởi tạo danh sách")
    print("2. Thêm 1 điểm thi mới vào danh sách")
    print("3. Cập nhật điểm thi")
    print("4. Xem điểm thi theo vị trí")
    print("5. Xem toàn bộ điểm thi")
    print("6. Kết thúc")


def main():
    scores = None
    while True:
        show_menu()
        choice = input("Chọn chức năng (1-6): ").strip()

        if choice == "1":
            capacity = read_int("Nhập sức chứa tối đa của danh sách (số nguyên dương): ")
            if capacity is None or capacity <= 0:
                if capacity is not None:
                    print("Lỗi: Sức chứa phải là số nguyên dương.")
                continue
            scores = ScoreData(capacity)
            print(f"Đã khởi tạo danh sách điểm thi với sức chứa {capacity}.")

        elif choice == "2":
            if scores is None:
                print("Chưa khởi tạo danh sách! Vui lòng chọn chức năng 1 trước.")
                continue
            k = read_int("Nhập vị trí cần thêm k (nhập -1 để thêm cuối): ")
            if k is None:
                continue
            v = read_score("Nhập điểm thi (0 - 10): ")
            if v is None:
                continue
            if scores._additem(k, v):
                print(f"Đã thêm điểm {v}. Hiện có {scores.__size__()} phần tử.")

        elif choice == "3":
            if scores is None:
                print("Chưa khởi tạo danh sách! Vui lòng chọn chức năng 1 trước.")
                continue
            k = read_int("Nhập vị trí cần cập nhật k: ")
            if k is None:
                continue
            v = read_score("Nhập điểm thi mới (0 - 10): ")
            if v is None:
                continue
            if scores._insertitem(k, v):
                print(f"Đã cập nhật điểm tại vị trí {k} thành {v}.")

        elif choice == "4":
            if scores is None:
                print("Chưa khởi tạo danh sách! Vui lòng chọn chức năng 1 trước.")
                continue
            k = read_int("Nhập vị trí cần xem k: ")
            if k is None:
                continue
            value = scores._getitem(k)
            if value is not None:
                print(f"Điểm thi tại vị trí {k}: {value}")

        elif choice == "5":
            if scores is None:
                print("Chưa khởi tạo danh sách! Vui lòng chọn chức năng 1 trước.")
                continue
            print("Danh sách điểm thi:")
            scores._viewlist()
            print(f"Tổng số phần tử: {scores.__size__()}")

        elif choice == "6":
            print("Kết thúc chương trình. Tạm biệt!")
            break

        else:
            print("Lựa chọn không hợp lệ, vui lòng nhập số từ 1 đến 6.")


if __name__ == "__main__":
    main()
