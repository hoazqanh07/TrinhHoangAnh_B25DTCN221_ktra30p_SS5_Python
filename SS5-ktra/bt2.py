total_goodsError = 0
flag = True

while True: 
    goods_error = int(input("Nhập số lượng hàng lỗi của từng quầy: "))
    
    if goods_error == -1:
        print("Đã thống kê xong hàng lỗi!")
        break
    else: 
        total_goodsError += goods_error

print(f"Tổng số hàng lỗi thu lại trong ngày là: {total_goodsError}")
        