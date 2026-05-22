inventory = 100

while True:
    export_goods = int(input("Nhập số lượng hàng muốn xuất: "))
    
    if export_goods < 0:
        print("Không được nhập số âm, nhập lại!")
    elif export_goods > 100:
        print("Kho không đủ hàng, vui lòng nhập lại!")
    else:
        inventory -= export_goods
        print("Xuất kho thành công!")
        print(f"Số lượng tồn kho còn lại là: {inventory}")
        break
        