start = input("Bắt đầu chương trình (c/k): ")
count = 0
sum = 0
large_invoice = 0
while(True):

    if start == "c" or start == "C":
        count =+ 1
        price = int(input(f"Khách hàng {count} - Nhập giá trị hóa đơn: "))
        sum += price
        if price > 1_000_000:
            large_invoice += 1

        start = input("Có muốn nhập tiếp không? (C/K): ")

    elif start == "k" or start == "K":
        print("Kết thúc chương trình!")
        large_order_rate = float(large_invoice/count)*100
        break

print("--- BÁO CÁO DOANH THU CUỐI NGÀY RIKKEI STORE ---")
print(f"Tổng số hóa đơn đã xử lý: {count} hóa đơn.")
print(f"Tổng doanh thu ngày hôm nay: {sum} VNĐ")
print(f"Số hóa đơn lớn (>= 1000000 VNĐ): {large_invoice} hóa đơn")
print(f"Tỷ lệ hóa đơn lớn đạt: {large_order_rate} trên tổng số đơn hàng.")