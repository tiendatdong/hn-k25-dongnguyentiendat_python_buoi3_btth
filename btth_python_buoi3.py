order_list = ["GE001", "GE002", "GE003"]

def hien_thi_danh_sach():
    if order_list:
        print("Danh sách đơn hàng hiện tại:")
        for i, order in enumerate(order_list, start=1):
            print(f"{i}. {order}")
    else:
        print("Danh sách đơn hàng hiện đang trống.")

def them_don_hang():
    new_order = input("Nhập mã đơn hàng mới: ").strip().upper()
    order_list.append(new_order)
    print(f"Đã thêm đơn hàng {new_order} vào danh sách.")

def xoa_don_hang():
    del_order = input("Nhập mã đơn hàng cần xóa: ").strip().upper()
    if del_order in order_list:
        order_list.remove(del_order)
        print(f"Đã xóa đơn hàng {del_order}.")
    else:
        print("Không tìm thấy mã đơn hàng cần xóa!")

def menu():
    while True:
        print("\n===== HỆ THỐNG QUẢN LÝ ĐƠN HÀNG GRAB EXPRESS =====")
        print("1. Hiển thị danh sách đơn hàng")
        print("2. Thêm đơn hàng mới")
        print("3. Xóa đơn hàng theo mã")
        print("4. Thoát chương trình")

        choice = input("Vui lòng chọn chức năng (1-4): ")

        if choice == "1":
            hien_thi_danh_sach()
        elif choice == "2":
            them_don_hang()
        elif choice == "3":
            xoa_don_hang()
        elif choice == "4":
            print("Thoát chương trình.")
            break
        else:
            print("Lựa chọn không hợp lệ, vui lòng nhập lại!")

# Chạy chương trình
menu()
