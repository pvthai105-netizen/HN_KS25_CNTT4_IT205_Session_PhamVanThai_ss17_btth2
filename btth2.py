# Sử dụng key để xác định tiêu chí sắp xếp cho từng sản phẩm.
# Hàm lambda trả về Tuple (-rating, price).
# Python so sánh Tuple từ trái sang phải.
# -rating giúp Rating được sắp xếp giảm dần.
# price giúp sắp xếp tăng dần khi các Rating bằng nhau.
# Nhờ đó chương trình thực hiện được sắp xếp đa tiêu chí chỉ với một lần gọi sort().
# Phân tích cơ chế Accumulator của reduce()
# reduce() dùng để gộp nhiều giá trị thành một kết quả duy nhất.
# Biến total đóng vai trò Accumulator (biến tích lũy).
# Sau mỗi lần cộng, kết quả được lưu vào total và dùng cho lần tính tiếp theo.
# Với danh sách giá sản phẩm, reduce() lần lượt cộng từng giá trị để tạo ra tổng giá trị kho hàng.

from functools import reduce
product_list = [
    "P01-Tai Nghe Bluetooth-550000-4.5",
    "P02-Chuột Không Dây-250000-4.8",
    "P03-Bàn Phím Cơ-850000-4.5"
]
def fomat_str_and_read():
    global product_list
    print("==== Danh Sách Tem Nhãn ====")
    for product in product_list:
        str_fomat = product.split("-")
        str_fomat[2] = int(str_fomat[2])
        str_fomat[3] = float(str_fomat[3])
        print(f"Mã: {str_fomat[0]:<10} | Tên: {str_fomat[1]:<20} | Giá: {str_fomat[2]:,} VND  | Rating: {str_fomat[3]}*")
def sort_list_product():
    global product_list
    print("=== Sắp Xếp Sản Phẩm ===")
    product_list.sort(key= lambda product: (-float(product.split("-")[3]), int(product.split("-")[2])))
    print("Đã sắp xếp thành công! Cập nhật danh sách:")
    for i, product in enumerate(product_list, 1):
        print(f"{i}. {product}")


def total_money_warehouse():
    global product_list
    print("--- Tổng giá trị kho ---")
    price_list = [int(product.split("-")[2]) for product in product_list]
    total_price = reduce(lambda total, price: total + price, price_list)
    print(f"Tổng giá trị các mặt hàng hiện tại là: {total_price:,} VND")
    return total_price
        
def main():
    while True:
        choice = input("""\n============ E-COMMERCE ANALYTICS =============
1. Hiển thị tem nhãn sản phẩm (format_map & F-String)
2. Sắp xếp sản phẩm thông minh (sort key)
3. Tính tổng giá trị kho hàng (reduce)
4. Đóng hệ thống
================================================
Chọn chức năng (1-4):""").strip()
        match choice:
            case "1":
                fomat_str_and_read()
            case "2":
                sort_list_product()
            case "3":
                total_money_warehouse()
            case "4":
                print("Đóng hệ thống")
                break
            case _:
                print("Không có lựa chọn này")
main()
