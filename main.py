from dat_coc import make_list, deposit, prioritize, cancel_at, page


def show_menu():
    print("--- MENU ĐẶT CỌC CELLPHONES ---")
    print("1. Xem danh sách")
    print("2. Đặt cọc")
    print("3. Ưu tiên")
    print("4. Hủy")
    print("5. Thoát")
    print("Chọn chức năng (1-5): ", end="")


def main():
    customers = make_list()

    while True:
        show_menu()
        chon = input().strip()

        if chon == "5":
            print("Đã lưu danh sách đặt cọc. Tạm biệt!")
            break

        elif chon == "1":
            che_do = input().strip()
            if che_do == "1":
                print(customers.to_text())
                print("Tổng: " + str(customers.count()) + " khách")
            elif che_do == "2":
                start_text = input()
                try:
                    cac_dong = page(customers, start_text)
                    for vt, ma in cac_dong:
                        print(str(vt) + ". " + ma)
                except ValueError as err:
                    print("Lỗi: " + str(err))
            else:
                print("Lựa chọn không hợp lệ.")

        elif chon == "2":
            ma_nhap = input()
            try:
                ma, vi_tri = deposit(customers, ma_nhap)
                print("Đã nhận cọc của " + ma + ", vị trí " + str(vi_tri) + ".")
            except ValueError as err:
                print("Lỗi: " + str(err))

        elif chon == "3":
            ma_nhap = input()
            vt_nhap = input()
            try:
                ma, pos = prioritize(customers, ma_nhap, vt_nhap)
                print("Đã chèn " + ma + " vào vị trí " + str(pos) + ".")
            except ValueError as err:
                print("Lỗi: " + str(err))

        elif chon == "4":
            vt_nhap = input()
            try:
                ma, pos = cancel_at(customers, vt_nhap)
                print("Đã hủy suất của " + ma + " (vị trí " + str(pos) + ").")
            except ValueError as err:
                print("Lỗi: " + str(err))

        else:
            print("Lựa chọn không hợp lệ, vui lòng nhập số từ 1 đến 5.")


if __name__ == "__main__":
    main()