inventory_stock = 100 
total_revenue = 0.0
def displayMenu():
    print('''========== TECHSTORE MANAGEMENT SYSTEM ==========
1. Nhập thêm hàng vào kho
2. Bán hàng (Tính toán hóa đơn)
3. Xem báo cáo tổng quan
4. Thoát chương trình
=================================================''')
def addStock():
    print('''--- NHẬP HÀNG ---''')
    while True:
        add=input('Nhap so luong hang vao kho').strip()
        try:
            add=int(add)
            if add<=0:
                print('Hang nhap khong hop le')
            else:
                break
        except ValueError:
            print('Khong hop le')
    global inventory_stock
    inventory_stock+=add
    print('So luong hang hien tai la :',inventory_stock)
    
def calculate_final_price(quantity, price):
    subtotal = quantity * price
 
    discount = 0.0
    if subtotal >= 1000:
        discount = subtotal * 0.10
 
    after_discount = subtotal - discount
    vat = after_discount * 0.08
    final_total = after_discount + vat
 
    return final_total, subtotal, discount, vat
 
 
def process_sale(quantity, price):
    global inventory_stock, total_revenue
 
    if inventory_stock < quantity:
        print(f'Lỗi: Không đủ hàng trong kho. Tồn kho hiện tại chỉ còn {inventory_stock}.')
        return
 
    final_total, subtotal, discount, vat = calculate_final_price(quantity, price)
 
    inventory_stock -= quantity
    total_revenue += final_total
 
    print('-> Hóa đơn chi tiết:')
    print(f'Số lượng: {quantity} | Đơn giá: ${price}')
    print(f'Tạm tính: ${subtotal}')
    if discount > 0:
        print(f'Giảm giá (10%): ${discount}')
    print(f'Thuế VAT (8%): ${vat}')
    print(f'Tổng thanh toán: ${final_total}')
    print('Đã bán thành công!')
 
 
def print_report():
    print('--- BÁO CÁO KINH DOANH ---')
    print(f'Tồn kho hiện tại: {inventory_stock} sản phẩm')
    print(f'Tổng doanh thu: ${total_revenue}')
 
 
    while True:
        displayMenu()
        choice = input('Chọn chức năng (1-4): ').strip()
 
        if choice == '1':
            addStock()
        elif choice == '2':
            print('--- BÁN HÀNG ---')
            while True:
                try:
                    quantity = int(input('Nhập số lượng mua: ').strip())
                    if quantity <= 0:
                        print('Dữ liệu nhập vào phải lớn hơn 0.')
                    else:
                        break
                except ValueError:
                    print('Lỗi: Vui lòng nhập số nguyên!')
            while True:
                try:
                    price = float(input('Nhập đơn giá ($): ').strip())
                    if price <= 0:
                        print('Dữ liệu nhập vào phải lớn hơn 0.')
                    else:
                        break
                except ValueError:
                    print('Lỗi: Vui lòng nhập số hợp lệ!')
            process_sale(quantity, price)
        elif choice == '3':
            print_report()
        elif choice == '4':
            print('Đã lưu dữ liệu. Cảm ơn bạn đã sử dụng hệ thống. Tạm biệt!')
            break
        else:
            print('Lỗi: Vui lòng chọn từ 1 đến 4!')

        
    
    
    
    