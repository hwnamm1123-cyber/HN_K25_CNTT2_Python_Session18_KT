orders = [
    {'id': 'HD01', 'name': 'Dai ly Hoang Long', 'price': 45000000, 'status': 'Paid'},
    {'id': 'HD02', 'name': 'Tap hoa Minh Thu', 'price': 15000000, 'status': 'Unpaid'}
]

def show_orders(orders_list):
    if not orders_list:
        print("\nHiện tại danh sách đơn hàng đang trống.")
        return

    print("\n—-- DANH SÁCH ĐƠN HÀNG ĐẠI LÝ —--")
    print(f"{'MÃ ĐƠN':<10} | {'TÊN ĐẠI LÝ':<25} | {'GIÁ TRỊ (VND)':<15} | {'TRẠNG THÁI'}")
    print("-" * 70)
    
    for order in orders_list:
        print(f"{order['id']:<10} | {order['name']:<25} | {str(order['price']):<15} | {order['status']}")
    print("-" * 70)

def create_order(orders_list):
    print("\n—-- TẠO MỚI ĐƠN HÀNG —--")
    
    order_id = input("Nhập mã đơn hàng: ").strip()
    if not order_id:
        print("[Lỗi]: Mã đơn hàng không được để trống!")
        return

    for order in orders_list:
        if order['id'].upper() == order_id.upper():
            print(f"[Lỗi]: Mã đơn hàng này đã tồn tại trong hệ thống! (ERR-01)")
            return

    agent_name = input("Nhập tên đại lý: ").strip()
    if not agent_name:
        print("[Lỗi]: Tên đại lý không được để trống!")
        return

    while True:
        try:
            total_amount = int(input("Nhập giá trị đơn hàng (VND): ").strip())
            if total_amount <= 0:
                print("[Lỗi]: Giá trị đơn hàng phải là số tiền lớn hơn 0! (ERR-02)")
                continue
            break
        except ValueError:
            print("[Lỗi]: Giá trị đơn hàng phải là số tiền lớn hơn 0! (ERR-02)")

    new_order = {
        'id': order_id.upper(),
        'name': agent_name,
        'price': total_amount,
        'status': 'Unpaid'
    }
    orders_list.append(new_order)
    print(f"[Thành công]: Đơn hàng {order_id.upper()} đã được tạo thành công!")

def update_payment_status(orders_list):
    print("\n—-- CẬP NHẬT TRẠNG THÁI THANH TOÁN —--")
    order_id = input("Nhập mã đơn hàng cần cập nhật: ").strip().upper()
    if not order_id:
        print("[Lỗi]: Mã đơn hàng không được để trống!")
        return

    target_order = None
    for order in orders_list:
        if order['id'] == order_id:
            target_order = order
            break

    if target_order is None:
        print(f"[Lỗi]: Không tìm thấy đơn hàng nào có mã [{order_id}]! (ERR-03)")
        return

    print(f"Tìm thấy đơn hàng của: {target_order['name']} (Giá trị: {target_order['price']})")

    if target_order['status'] == 'Paid':
        print(f"[Lỗi]: Đơn hàng này đã được thanh toán trước đó! (ERR-04)")
    else:
        target_order['status'] = 'Paid'
        print(f"[Thành công]: Đơn hàng {order_id} đã được cập nhật trạng thái ĐÃ THANH TOÁN!")

def calculate_financials(orders_list):
    actual_revenue = 0
    for order in orders_list:
        if order['status'] == 'Paid':
            actual_revenue += order['price']
            
    if actual_revenue >= 100000000:
        discount_percentage = 5
    else:
        discount_percentage = 0
        
    discount_amount = int(actual_revenue * (discount_percentage / 100))
    
    return (actual_revenue, discount_percentage, discount_amount)

def main():
    while True:
        print("\n=================================================")
        print("         QUẢN LÝ ĐƠN HÀNG - AGENT ORDER          ")
        print("=================================================")
        print("1. Xem danh sách đơn hàng hiện có")
        print("2. Tạo mới đơn hàng đại lý")
        print("3. Cập nhật trạng thái thanh toán")
        print("4. Tính tổng doanh thu & Chiết khấu")
        print("5. Thoát chương trình")
        print("=================================================")
        
        choice_input = input("Mời chọn chức năng (1-5): ").strip()
        
        if not choice_input:
            print("[Lỗi]: Lựa chọn không hợp lệ. Vui lòng nhập số từ 1 đến 5! (ERR-05)")
            continue

        match choice_input:
            case '1':
                show_orders(orders)
            case '2':
                create_order(orders)
            case '3':
                update_payment_status(orders)
            case '4':
                print("\n—-- BÁO CÁO TÀI CHÍNH DOANH NGHIỆP —--")
                revenue, percentage, discount = calculate_financials(orders)
                print(f"+ Tổng doanh thu thực tế (Đã thanh toán): {revenue:,} VND")
                print(f"+ Tỷ lệ chiết khấu áp dụng: {percentage}%")
                print(f"+ Số tiền chiết khấu đại lý nhận lại: {discount:,} VND")
            case '5':
                print("Cám ơn bạn đã sử dụng phần mềm!")
                print("[Chương trình kết thúc]")
                break
            case _:
                print("[Lỗi]: Lựa chọn không hợp lệ. Vui lòng nhập số từ 1 đến 5! (ERR-05)")