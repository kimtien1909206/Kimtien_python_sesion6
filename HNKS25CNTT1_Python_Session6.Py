# Bài 1
unit_price = float(input("Mời người dùng nhập đơn giá sản phẩm: "))
quantity = int(input("Mời người dùng nhập số lượng sản phẩm: "))
if unit_price <= 0 or quantity <=0 :
    print("Người dùng nhập không hợp lệ")
else: 
    total_amount = unit_price * quantity
    if total_amount >= 1000000:
        total_amount = total_amount * 10/100
        print("Số tiền cuối cùng khách hàng phải thanh toán là: ", total_amount)
    else:
        print("Số tiền cuối cùng khách hàng phải thanh toán là : ",total_amount)
#Bài 2
password_correct = "123456"
count = 0
while count < 3: 
    password = input("Mời bạn nhập mật khẩu: ")
    if password == password_correct :
        print("Đăng nhập thành công!!")
        break
    else: 
        count += 1
        print("Nhập mật khẩu sai vui lòng nhập lại")
if count == 3:
    print("Nhập quá số lần cho phép !!!")

# Bài 3
total_number_of_products = input("Mời bạn nhập tổng số lượng sản phẩm: ")
number_of_valid_packages = input("Mời bạn nhập số thùng hàng hợp lệ:")
while True:
    if total_number_of_products < 0 or number_of_valid_packages < 0:
        print("Số lượng không hợp lệ bỏ qua thùng hàng !!!")
    
