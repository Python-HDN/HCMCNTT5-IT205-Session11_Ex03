product_list = [
    {
        "product_id": "SP001",
        "product_name": "Áo polo nam",
        "price": 299000,
        "quantity": 20
    },
    {
        "product_id": "SP002",
        "product_name": "Quần kaki nam",
        "price": 399000,
        "quantity": 15
    },
    {
        "product_id": "SP003",
        "product_name": "Váy công sở nữ",
        "price": 459000,
        "quantity": 10
    }
]

def menu ():
    print ('''
===== HỆ THỐNG QUẢN LÝ SẢN PHẨM YODY =====
1. Hiển thị danh sách sản phẩm
2. Thêm sản phẩm mới
3. Cập nhật thông tin sản phẩm
4. Xóa sản phẩm theo mã
5. Thoát chương trình''')
def main ():
    while True:
        menu()
        choice = input ("Nhập vào lựa chọn của bạn: ")
        match choice:
            case "1":
                if len(product_list) <=0:
                    print ("Danh sách hiện tại trống")
                else:
                    print ("Danh sách sản phẩm hiện tại: ")
                    for i in range (len(product_list)):
                        print (f"{i+1}. Mã SP: {product_list[i]["product_id"]} | Tên: {product_list[i]["product_name"]} | Giá: {product_list[i]["price"]} | Số lượng: {product_list[i]["quantity"]}")
            case "2":
                input_id = input ("Nhập mã sản phẩm: ").strip().upper()
                input_name = input ("Nhập tên sản phẩm: ")
                input_price = int (input ("Nhập giá sản phẩm: "))
                input_quantity = int (input ("Nhập số lượng sản phẩm: "))
                if input_id in product_list:
                    print ("Mã sản phẩm đã tồn tại")
                elif input_price < 0:
                    print ("Giá sản phẩm phải dương")
                elif input_quantity < 0:
                    print ("Số lượng sản phẩm phải dương")
                else:
                    new_product = {
                        "product_id": input_id,
                        "product_name": input_name,
                        "price": input_price,
                        "quantity": input_quantity
                    }
                    product_list.append(new_product)
                    print ("Thêm thành công. ")
            case "3":
                update_id = input("Nhập mã sản phẩm cần cập nhật: ").strip().upper()
        
                found_product = None
                for product in product_list:
                    if product["product_id"] == update_id:
                        found_product = product
                        break
                if found_product:
                    print(f"--- Đang cập nhật cho sản phẩm: {found_product['product_name']} ---")
                    new_name = input("Nhập tên mới: ")
                    raw_new_price = input("Nhập giá mới: ").strip()
                    raw_new_quantity = input("Nhập số lượng mới: ").strip()
            
            # Bẫy 4: Kiểm tra tính hợp lệ của giá và số lượng mới
                    if not raw_new_price.isdigit() or int(raw_new_price) <= 0:
                        print("Giá không hợp lệ!")
                    elif not raw_new_quantity.isdigit() or int(raw_new_quantity) <= 0:
                        print("Số lượng không hợp lệ!")
                    else:
                        found_product["product_name"] = new_name
                        found_product["price"] = int(raw_new_price)
                        found_product["quantity"] = int(raw_new_quantity)
                        print("Cập nhật thông tin sản phẩm thành công!")
                else:
                    print("Không tìm thấy mã sản phẩm cần cập nhật!")
            
            case "4":
                delete_id = input("Nhập mã sản phẩm cần xóa: ").strip().upper()
        
                found_index = -1
                for i in range(len(product_list)):
                    if product_list[i]["product_id"] == delete_id:
                        found_index = i
                        break
        
                if found_index != -1:
                    product_list.pop(found_index)
                    print("Xóa sản phẩm thành công!")
                else:
                    print("Không tìm thấy mã sản phẩm cần xoá!")
            case "5":
                print ("Thoát chương trình thành công. ")
                break
            case _:
                print ("Lựa chọn của bạn không hợp lệ")
if __name__ == "__main__":
    main()