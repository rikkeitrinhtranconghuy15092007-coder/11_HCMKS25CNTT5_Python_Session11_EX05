# (1) Phân tích và thiết kế giải pháp
# 1. Phân tích Input / Output
# Input (Đầu vào):

# Lựa chọn tính năng từ menu: Chuỗi ký tự (str).

# Mã sản phẩm: Chuỗi ký tự (str), cần loại bỏ khoảng trắng và chuyển chữ hoa.

# Số lượng (mua, đổi trả, nhập thêm) và Phần trăm giảm giá: Chuỗi ký tự, cần ép kiểu sang số nguyên (int).

# Output (Đầu ra):

# Danh sách sản phẩm được định dạng kèm trạng thái tính toán động (Còn hàng, Sắp hết hàng, Hết hàng).

# Doanh thu/Chi phí hoàn trả sau khi áp dụng công thức giảm giá.

# Các thông báo lỗi tương ứng khi vi phạm ràng buộc dữ liệu.

# 2. Đề xuất giải pháp và xử lý Edge Cases
# Xác định trạng thái kho: Sử dụng cấu trúc if - elif - else lồng vào vòng lặp hiển thị để phân loại dựa trên trường quantity.

# Chuẩn hóa chuỗi: Đồng bộ toàn bộ dữ liệu nhập mã sản phẩm bằng .strip().upper().

# Tìm kiếm nhanh: Sử dụng hàm next() kết hợp với biểu thức generator để tìm kiếm sản phẩm theo ID trong một dòng lệnh. Nếu không tìm thấy, trả về None.

# Kiểm soát tính hợp lệ của số nguyên: Sử dụng khối try - except ValueError kết hợp điều kiện kiểm tra khoảng giá trị (> 0 đối với số lượng, hoặc 0 <= discount <= 70 đối với giảm giá). Nếu không hợp lệ, dùng câu lệnh continue để hủy giao dịch hiện tại một cách an toàn mà không làm sập chương trình.


# Cấu trúc danh sách sản phẩm ban đầu với đầy đủ các trường nghiệp vụ
product_list = [
    {
        "product_id": "SP001",
        "product_name": "Áo polo nam",
        "price": 299000,
        "quantity": 20,
        "sold": 5,
        "returned": 1,
        "discount": 0
    },
    {
        "product_id": "SP002",
        "product_name": "Quần kaki nam",
        "price": 399000,
        "quantity": 8,
        "sold": 3,
        "returned": 0,
        "discount": 10
    },
    {
        "product_id": "SP003",
        "product_name": "Váy công sở nữ",
        "price": 459000,
        "quantity": 3,
        "sold": 7,
        "returned": 1,
        "discount": 15
    }
]

while True:
    print("\n===== HỆ THỐNG QUẢN LÝ GIAO DỊCH CỬA HÀNG YODY =====")
    print("1. Hiển thị danh sách sản phẩm")
    print("2. Bán sản phẩm cho khách hàng")
    print("3. Xử lý đổi trả sản phẩm")
    print("4. Áp dụng giảm giá cho sản phẩm")
    print("5. Nhập thêm hàng vào kho cửa hàng")
    print("6. Thoát chương trình")
    
    choice = input("Vui lòng chọn chức năng (1-6): ").strip()
    
    # --- CHỨC NĂNG 1: HIỂN THỊ DANH SÁCH SẢN PHẨM ---
    if choice == "1":
        if not product_list:
            print("Danh sách sản phẩm hiện đang trống.")
        else:
            print("Danh sách sản phẩm hiện tại:")
            for index, prod in enumerate(product_list, start=1):
                # Tính toán trạng thái kho động
                qty = prod["quantity"]
                if qty == 0:
                    status = "Hết hàng"
                elif qty <= 5:
                    status = "Sắp hết hàng"
                else:
                    status = "Còn hàng"
                
                print(f"{index}. Mã SP: {prod['product_id']} | Tên: {prod['product_name']} | "
                      f"Giá: {prod['price']} | Tồn kho: {qty} | Đã bán: {prod['sold']} | "
                      f"Đổi trả: {prod['returned']} | Giảm giá: {prod['discount']}% | Trạng thái: {status}")

    # --- CHỨC NĂNG 2: BÁN SẢN PHẨM CHO KHÁCH ---
    elif choice == "2":
        pid = input("Nhập mã sản phẩm khách muốn mua: ").strip().upper()
        prod = next((p for p in product_list if p["product_id"] == pid), None)
        
        # Bẫy 2: Kiểm tra sản phẩm tồn tại
        if not prod:
            print("Không tìm thấy sản phẩm cần bán!")
            continue
            
        try:
            buy_qty = int(input("Nhập số lượng khách mua: "))
            # Bẫy số nguyên dương
            if buy_qty <= 0: raise ValueError
        except ValueError:
            print("Số lượng mua không hợp lệ!")
            continue
            
        # Bẫy 3: Kiểm tra vượt quá tồn kho
        if buy_qty > prod["quantity"]:
            print("Số lượng trong kho không đủ để bán!")
            continue
            
        # Tính toán tiền tệ sau khi giảm giá
        discount_price = prod["price"] * (100 - prod["discount"]) / 100
        total_payment = discount_price * buy_qty
        
        # Cập nhật trạng thái hệ thống
        prod["quantity"] -= buy_qty
        prod["sold"] += buy_qty
        
        print(f"Bán hàng thành công! Tổng tiền khách cần thanh toán: {int(total_payment)} VNĐ")

    # --- CHỨC NĂNG 3: XỬ LÝ ĐỔI TRẢ SẢN PHẨM ---
    elif choice == "3":
        pid = input("Nhập mã sản phẩm khách muốn đổi/trả: ").strip().upper()
        prod = next((p for p in product_list if p["product_id"] == pid), None)
        
        # Bẫy 4: Kiểm tra sản phẩm tồn tại
        if not prod:
            print("Không tìm thấy sản phẩm cần đổi trả!")
            continue
            
        try:
            return_qty = int(input("Nhập số lượng đổi/trả: "))
            if return_qty <= 0: raise ValueError
        except ValueError:
            print("Số lượng đổi/trả không hợp lệ!")
            continue
            
        # Bẫy 5: Số lượng đổi/trả vượt quá số lượng đã bán
        if return_qty > prod["sold"]:
            print("Số lượng đổi/trả không được vượt quá số lượng đã bán!")
            continue
            
        # Tính toán tiền hoàn trả dựa trên giá trị giảm giá hiện tại
        discount_price = prod["price"] * (100 - prod["discount"]) / 100
        refund_money = discount_price * return_qty
        
        # Cập nhật trạng thái hệ thống
        prod["sold"] -= return_qty
        prod["quantity"] += return_qty
        prod["returned"] += return_qty
        
        print(f"Xử lý đổi trả thành công! Số tiền hoàn lại cho khách: {int(refund_money)} VNĐ")

    # --- CHỨC NĂNG 4: ÁP DỤNG GIẢM GIÁ ---
    elif choice == "4":
        pid = input("Nhập mã sản phẩm cần áp dụng giảm giá: ").strip().upper()
        prod = next((p for p in product_list if p["product_id"] == pid), None)
        
        if not prod:
            print("Không tìm thấy sản phẩm cần áp dụng giảm giá!")
            continue
            
        try:
            discount_pct = int(input("Nhập phần trăm giảm giá (0-70): "))
            # Bẫy 6: Giới hạn phần trăm giảm giá từ 0 đến 70
            if discount_pct < 0 or discount_pct > 70: raise ValueError
        except ValueError:
            print("Phần trăm giảm giá không hợp lệ!")
            continue
            
        # Cập nhật phần trăm giảm giá mới
        prod["discount"] = discount_pct
        print(f"Đã áp dụng mức giảm giá {discount_pct}% cho sản phẩm {prod['product_name']}.")

    # --- CHỨC NĂNG 5: NHẬP THÊM HÀNG VÀO KHO ---
    elif choice == "5":
        pid = input("Nhập mã sản phẩm cần nhập thêm: ").strip().upper()
        prod = next((p for p in product_list if p["product_id"] == pid), None)
        
        if not prod:
            print("Không tìm thấy sản phẩm trong hệ thống kho cửa hàng!")
            continue
            
        try:
            add_qty = int(input("Nhập số lượng nhập thêm: "))
            if add_qty <= 0: raise ValueError
        except ValueError:
            print("Số lượng nhập thêm phải là số nguyên dương!")
            continue
            
        # Cộng dồn hàng vào kho
        prod["quantity"] += add_qty
        print(f"Nhập thêm hàng thành công! Tồn kho hiện tại: {prod['quantity']}")

    # --- CHỨC NĂNG 6: THOÁT CHƯƠNG TRÌNH ---
    elif choice == "6":
        print("Thoát chương trình.")
        break
        
    # --- BẪY 7: NHẬP SAI MENU CHỌN ---
    else:
        print('"Lựa chọn không hợp lệ", vui lòng nhập lại!')