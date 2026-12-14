"""Chương trình menu dòng lệnh đọc báo VnExpress. Chạy: python main.py"""
from doc_bao import Reader, visit, go_back, go_forward, history


def show_menu():
    """Có sẵn. In menu chính."""
    print()
    print("===== VNEXPRESS - ĐỌC BÁO =====")
    print("1. Xem bài đang đọc")
    print("2. Mở bài")
    print("3. Quay lại")
    print("4. Tiến tới")
    print("5. Xem lịch sử")
    print("6. Thoát")


def main():
    """Vòng lặp menu: đọc lựa chọn 1-6; lỗi dữ liệu in "Lỗi: <thông báo>"."""
    reader = Reader()
    while True:
        show_menu()
        choice = input("Chọn chức năng (1-6): ").strip()
        if choice == "1":
            print(f"Đang đọc: {reader.current}")
        elif choice == "2":
            code_text = input("Mã bài: ")
            try:
                code = visit(reader, code_text)
            except ValueError as error:
                print(f"Lỗi: {error}")
            else:
                print(f"Đang đọc: {code}")
        elif choice == "3":
            try:
                code = go_back(reader)
            except ValueError as error:
                print(f"Lỗi: {error}")
            else:
                print(f"Đang đọc: {code}")
        elif choice == "4":
            try:
                code = go_forward(reader)
            except ValueError as error:
                print(f"Lỗi: {error}")
            else:
                print(f"Đang đọc: {code}")
        elif choice == "5":
            print("1. Lịch sử quay lại  2. Lịch sử tiến tới")
            sub_choice = input("Chọn: ").strip()
            if sub_choice == "1":
                items = history(reader, "back")
                print("Quay lại:", ", ".join(items) if items else "(trống)")
            elif sub_choice == "2":
                items = history(reader, "forward")
                print("Tiến tới:", ", ".join(items) if items else "(trống)")
            else:
                print("Lựa chọn không hợp lệ.")
        elif choice == "6":
            print("Cảm ơn bạn đã đọc VnExpress!")
            break
        else:
            print("Lựa chọn không hợp lệ, vui lòng nhập số từ 1 đến 6.")


if __name__ == "__main__":
    main()
