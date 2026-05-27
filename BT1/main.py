price = int(input("Enter the price: "))
if price < 0:
    print("Số tiền hoá đơn không hợp lệ! Vui long nhập số nguyên dương")
elif price >= 500000:
    sale_price = price * 0.1
    print("Số tiền được giảm giá: ", sale_price,"VND")

    print("Tổng số tiền khác phải trả: ", price - sale_price,"VND")
else:
    print("Số tiền được giảm giá: ", 0,"VND")
    print("Tổng số tiền phải trả: ", price,"VND")