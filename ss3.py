order_list = ["GE001", "GE002", "GE003"]

while True:
    decision = int(input("===== HỆ THỐNG QUẢN LÝ ĐƠN HÀNG GRAB EXPRESS =====\n"
                         "1. Hiển thị danh sách đơn hàng\n"
                         "2. Thêm đơn hàng mới\n"
                         "3. Xóa đơn hàng theo mã\n"
                         "4. Thoát chương trình\n"
                         "Lựa chọn của bạn: "
                         ))
    match decision:
        case 1:
            print("Danh sách đơn hàng hiện tại:")
            for i in range(len(order_list)):
                print(f"{i+1}. {order_list[i]}")
        case 2:
            new_id = str(input("Nhập mã đơn hàng mới: ")).strip().upper()
            order_list.append(new_id)
            print("Đã thêm thành công đơn hàng")
        case 3:
            del_id = str(input("Nhập mã đơn cần xóa: ")).strip().upper()
            if del_id in order_list:
                order_list.remove(del_id)
                print("Đã xóa thành công đơn hàng")
            else:
                print("Không tìm thấy mã đơn hàng cần xóa.")
        case 4:
            print("Thoát chương trình.")
            break
        case _:
            print("Lựa chọn không hợp lệ, vui lòng nhập lại!")