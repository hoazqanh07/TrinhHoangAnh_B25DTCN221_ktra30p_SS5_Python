number_inventory = int(input("Nhập số lượng tồn kho: "))

if number_inventory >= 50:
    print("Tình trạng: Hàng đầy kho!")
elif 10 <= number_inventory < 50:
    print("Tình trạng: Mức an toàn")
else:
    print("Tình trạng: Sắp hết hàng, cần báo cáo nhập thêm")