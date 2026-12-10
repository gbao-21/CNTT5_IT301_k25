"""Chương trình menu dòng lệnh đặt cọc CellphoneS. Chạy: python main.py"""
from dat_coc import make_list, deposit, prioritize, cancel_at, page


def show_menu():
    """Có sẵn. In menu chính."""
    print()
    print("===== CELLPHONES - ĐẶT CỌC TRƯỚC =====")
    print("1. Xem danh sách")
    print("2. Khách đặt cọc")
    print("3. Chèn khách ưu tiên")
    print("4. Hủy suất theo vị trí")
    print("5. Thoát")


def main():
    """Vòng lặp menu: đọc lựa chọn 1-5; lỗi dữ liệu in "Lỗi: <thông báo>"."""
    customers = make_list()
    while True:
        show_menu()
        choice = input("Chọn chức năng (1-5): ").strip()
        if choice == "1":
            print("1. Toàn bộ  2. Một trang 3 khách")
            sub_choice = input("Chọn cách xem: ").strip()
            if sub_choice == "1":
                print(customers.to_text())
                print(f"Tổng: {customers.count()} khách")
            elif sub_choice == "2":
                start_text = input("Từ vị trí: ")
                try:
                    rows = page(customers, start_text)
                except ValueError as error:
                    print(f"Lỗi: {error}")
                else:
                    for pos, code in rows:
                        print(f"{pos}. {code}")
            else:
                print("Lựa chọn không hợp lệ.")
        elif choice == "2":
            code_text = input("Mã khách: ")
            try:
                code, pos = deposit(customers, code_text)
            except ValueError as error:
                print(f"Lỗi: {error}")
            else:
                print(f"Đã nhận cọc của {code}, vị trí {pos}.")
        elif choice == "3":
            code_text = input("Mã khách: ")
            pos_text = input("Vị trí chèn: ")
            try:
                code, pos = prioritize(customers, code_text, pos_text)
            except ValueError as error:
                print(f"Lỗi: {error}")
            else:
                print(f"Đã chèn {code} vào vị trí {pos}.")
        elif choice == "4":
            pos_text = input("Vị trí hủy: ")
            try:
                code, pos = cancel_at(customers, pos_text)
            except ValueError as error:
                print(f"Lỗi: {error}")
            else:
                print(f"Đã hủy suất của {code} (vị trí {pos}).")
        elif choice == "5":
            print("Đã lưu danh sách đặt cọc. Tạm biệt!")
            break
        else:
            print("Lựa chọn không hợp lệ, vui lòng nhập số từ 1 đến 5.")


if __name__ == "__main__":
    main()
