""" 
    Phân tích và thiết kế giải pháp:
        + Input: 
            Nhập chức năng trong menu 
            + Chức năng 2: 
                - Nhập mã sản phẩm:
                - Nhập số lượng sản phẩm:
            + Chức năng 3:
                - Nhập mã sản phẩm cần nhập:
                - Nhập số lượng nhập thêm:
            + Chức năng 4: 
                - xem báo cáo doanh thu
        + Output:
            + Chức năng 1:
                + Hiển thị danh sách sản phẩm hiện tại
            + Chức năng 2:
                + Thông báo bán sản phẩm thành công 
            + Chức năng 3:
                + Thông báo nhập sản phẩm thành công hoặc không tìm thấy
            + Chức năng 4: 
                + Thông báo Hiển thị thống kê doanh thu
            + Chức năng 5:
                + Thông báo thoát chương trình
                
        + Thiết kế thuật toán
            + Khi người dùng chạy chương trình sẽ có menu để người dùng chọn các chức năng
            => Về giải quyết có thể dùng vòng lặp while với điều kiện luông đúng
            => Chỉ khi người dùng chọn chức năng 5 thì mới có thể thoát ra
            + Nếu người dùng chọn chức năng 1:
                + Sẽ duyệt vòng list và in ra thông tin trong Dictionary và có căn lề
            + Nếu người dùng chọn chức năng 2:
                + Người dùng sẽ nhập những thông tin của sản phẩm sẽ bán
                    Bao gồm: 
                        - Mã sản phẩm
                        0 Tên sản pahamr
                        - Giá sản phẩm
                        - Số lượng sản phẩm
                    + Nếu dữ liệu hợp lệ thì 
                    Trừ số lượng tồn kho.
                    Tăng số lượng đã bán.
                    Tính tiền khách cần thanh toán.!
                    
            + Nếu người dùng chọn chức năng 3:
                + Người dùng phải nhập mã sản phẩm cần phải nhập kho
                    => Nếu mã không có trong list => Thông báo không có !
                    => Nếu có thì sẽ nhập thêm lại bao gồm :
                        + Số lượng tồn kho
                    = > Thông báo nhập sản phẩm nào thành công !
            + Nếu người dùng chọn chức năng 4:
                Thống kê ra doanh thu dựa trên số lượng sản phẩm đã bán
                + Nếu cho có sản phẩm
                => Chưa có doanh thu phát sinh
                    
            + BẪY
                NGƯỜI DÙNG NHẬP MÃ SẢN PHẨM BỊ THỪA HOẶC VIẾT THƯỜNG
                => YÊU CẦU KIỂM TRA TÍNH HỢP LỆ VÀ CHUẨN HÓA LẠI MÃ SẢN PHẨM
                + NGƯỜI DÙNG NHẬP MÃ SẢN PHẨM TỒN TẠI
                => MÃ SẢN PHẨM BỊ TRÙNG
                BẪY 3:
                NẾU NGƯỜI DÙNG NHẬP MÃ SẢN PHẨM KHÔNG CÓ TRONGG LIST
                => KHÔNG TÌM THẤY MÃ SẢN PHẨM CẦN CẬP NHÂT /XÓA CHO NGƯỜI DÙNG
                BẪY 4:
                NẾU NGƯỜI DÙNG NHẬP GIÁ HOẶC SỐ LƯỢNG LÀ CHỮ, SỐ ÂM HAOWCJ BẰNG 0
                => GIÁ / SỐ LƯỢNG KHÔNG HỢP LỆ
                BẪY 5: NGƯỜI DÙNG NHẬP 1-5 HOẶC CHỮ CÁI 
                => LỰA CHỌN KHÔNG HỢP LỆ!
        CODE
"""
product_list = [
    {
        "product_id": "SP001",
        "product_name": "Áo polo nam",
        "price": 299000,
        "quantity": 20,
        "sold": 5
    },
    {
        "product_id": "SP002",
        "product_name": "Quần kaki nam",
        "price": 399000,
        "quantity": 8,
        "sold": 3
    },
    {
        "product_id": "SP003",
        "product_name": "Váy công sở nữ",
        "price": 459000,
        "quantity": 3,
        "sold": 7
    }
]
LINE = "-"*60
LINE_EQUAL = "="*61
while True:
    try:
        choose = int(input(
        f"{LINE} \n"
        f"{" HỆ THÔNG VẬN HÀNH CỬA HÀNG YODY ".center(61, "=")}\n"
        f"{"| 1. Hiện thị danh sách sản phẩm và cảnh cáo tồn kho".ljust(60, " ")}|\n"
        f"{"| 2. Bán sản phẩm cho khách hàng".ljust(60, " ")}|\n"
        f"{"| 3. Nhập thêm hàng vào kho".ljust(60, " ")}|\n"
        f"{"| 4. Xem báo cáo doanh thu".ljust(60, " ")}|\n"
        f"{"| 5. Thoát chương trình".ljust(60, " ")}|\n"
        f"{LINE_EQUAL} \n"
        f"> Lựa chọn của bạn: "
        ))
    except:
        print("Lỗi ! dữ liệu không khớp, chỉ được nhập số")
        continue 
    match choose:
        case 1:
            print()
            if(len(product_list) == 0):
                print("Mảng rỗng không hiển thị !")
            else:
                print("+" + "".center(113, "-") + "+")
                print("|" + "DANH SÁCH SẢN PHẨM HIỆN TẠI:".center(113, " ") + "|")
                print("+" + "".center(113, "-") + "+")
                print(f"| {"STT":<5} | {"MÃ SP":<10} | {"TÊN SẢN PHẨM":<30} | {"GIÁ":<20} | {"TỒN KHO":<10} | {"ĐÃ BÁN":<5} | {"TRẠNG THÁI":<12} |")
                print("+" + "".center(113, "-") + "+")

                for index, value in enumerate(product_list):
                    print(f"| {(index + 1):<5} | {value.get("product_id"):<10} | {value.get("product_name"):<30} | {value.get("price"):<20} | {value.get("quantity"):<10} | {value["sold"]:<5}  | {f"{"Còn hàng":<12}" if (value.get("quantity") > 5) else f"{"Sắp hết hàng":<12}"  if (value.get("quantity") <=5) else f"{"Hết hàng":<12}" } |")
                print("+" + "".center(113, "-") + "+")

            print()
        case 2:
            print()
            has_in = False
            out_idx = -1
            while True:
                product_code = input("Vui lòng nhập mã sản phẩm: ").strip().upper()
                if(not product_code):
                    print("Mã san phẩm không được để trống")
                    continue 
                break
            for index, value in enumerate(product_list):
                if(value["product_id"] == product_code):
                    has_in = True
                    out_idx = index
                    break 
                
            if(has_in):
                while True:
                    try:
                        number_of_product = int(input("Vui lòng nhập số lượng mà khách muốn mua: "))
                    except:
                        print("số lượng mua không hợp lệ !")
                        continue
                    if(number_of_product <= 0 ):
                        print("số lượng sản phẩm không được âm và = 0 !")
                        continue 
                    if(number_of_product > product_list[out_idx]["quantity"]):
                        print("số lượng mua không đủ để trong tồn kho")
                        continue
                    break
                product_list[out_idx]["quantity"] -= number_of_product
                product_list[out_idx]["sold"] += number_of_product
                
                print(f"Mã sản phẩm {product_code} đã được bán với {number_of_product}")
            else:
                print(f"Mã sản phẩm {product_code} chưa có trong danh sách")
                
            print()
        case 3:
            has_exists = False
            idx_update = -1
            print()
            while True:
                product_code = input("Vui lòng nhập mã sản phẩm: ").strip().upper()
                if(not product_code):
                    print("Mã san phẩm không được để trống")
                    continue 
                break
            for index, value in enumerate(product_list):
                if(value["product_id"] == product_code):
                    has_exists = True
                    out_idx = index
                    break 
                
            if(has_exists):
                while True:
                    try:
                        number_of_product = int(input("Vui lòng nhập số lượng mà muốn được nhập: "))
                    except:
                        print("số lượng mua không hợp lệ !")
                        continue
                    if(number_of_product <= 0 ):
                        print("số lượng sản phẩm không được âm và = 0 !")
                        continue 
                    if(number_of_product > product_list[out_idx]["quantity"]):
                        print("số lượng mua không đủ để trong tồn kho")
                        continue
                    break
                product_list[out_idx]["quantity"] += number_of_product
                
                print(f"Mã sản phẩm {product_code} đã được nhập với {number_of_product}")
            else:
                print(f"Mã sản phẩm {product_code} chưa có trong danh sách")
            print()
        case 4:
            total_revunue = 0
            max_value = -999
            max_index = -1
            print()
            print("+" + "".center(69, "-") + "+")
            print("|" + "BÁO CÁO DOANH THU CỬA HÀNG YODY".center(69, "=") + "|")
            print("+" + "".center(69, "-") + "+")
            print(f"| {"STT":<5} | {"TÊN SẢN PHẨM":<30} | {"ĐÃ BÁN":<5} | {"DOANH THU":<17} |")
            print("+" + "".center(69, "-") + "+")

            for index, value in enumerate(product_list):
                print(f"| {(index + 1):<5} | {value.get("product_name"):<30} | {value["sold"]:<5}  | {(value["sold"] * value["price"]):<17} |")
                total_revunue += value["sold"] * value["price"]
                if max_value < value["sold"] * value["price"] : 
                    max_index = index
            print("+" + "".center(69, "-") + "+")
            print(f"Tổng doanh thu: {total_revunue}")
            print(f"Sản phẩm bán chạy nhất: {product_list[max_index]["product_name"]}")
            print()
        case 5:
            print("Kết thúc chương trình !")
            break 
        case _:
            print()
            print("Lỗi ! Chỉ được chọn từ 1 ->  5 !")
            print()