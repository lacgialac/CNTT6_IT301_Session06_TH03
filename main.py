import don_thuoc as dt

MENU = """===== PHARMACITY - ĐƠN ONLINE TRONG NGÀY =====
1. Xem danh sách đơn
2. Nhận đơn
3. Hủy đơn
4. Dọn danh sách
5. Thoát"""


def xem_danh_sach(orders):
    if not orders:
        print("Danh sách đơn trống.")
    for code, status, amount in orders:
        print(f"{code} | {status} | {dt.format_money(amount)}")


def nhan_don(orders):
    code = dt.parse_code(input("Mã đơn (PC + 4 chữ số): "))
    amount = dt.parse_amount(input("Số tiền (đồng): "))
    dt.add_order(orders, code, amount)
    print(f"Đã nhận đơn {code}.")


def huy_don(orders):
    code = dt.parse_code(input("Mã đơn: "))
    count = dt.cancel_order(orders, code)
    print(f"Đã hủy {count} đơn.")


def don_danh_sach(orders):
    print("1. Bỏ đơn hủy  2. Gộp đơn trùng liền nhau  3. Đảo thứ tự")
    choice = input("Chọn thao tác: ").strip()
    if choice == "1":
        removed = dt.drop_cancelled(orders)
        print(f"Đã bỏ {removed} đơn hủy. Còn {len(orders)} đơn.")
    elif choice == "2":
        removed = dt.merge_duplicates(orders)
        print(f"Đã gộp {removed} đơn trùng. Còn {len(orders)} đơn.")
    elif choice == "3":
        dt.reverse_in_place(orders)
        print("Đã đảo thứ tự danh sách.")
    else:
        print("Lựa chọn không hợp lệ.")


def main():
    orders = dt.make_orders()
    while True:
        print(MENU)
        choice = input("Chọn chức năng (1-5): ").strip()
        try:
            if choice == "1":
                xem_danh_sach(orders)
            elif choice == "2":
                nhan_don(orders)
            elif choice == "3":
                huy_don(orders)
            elif choice == "4":
                don_danh_sach(orders)
            elif choice == "5":
                break
            else:
                print("Lựa chọn không hợp lệ, vui lòng nhập số từ 1 đến 5.")
        except ValueError as e:
            print(f"Lỗi: {e}")
        print()


if __name__ == "__main__":
    main()
