total_amount = int(input("Nhập tổng tiền hóa đơn ban đầu: "))

if total_amount >= 500000:
        discount = int(total_amount * 0.10)
else:
        discount = 0  # Không được giảm giá

final_amount = total_amount - discount

print("---- HÓA ĐƠN THANH TOÁN RIKKEI STORE ----")
print(f"Số tiền được giảm giá: {discount} VND")
print(f"Tổng tiền khách phải trả: {final_amount} VND")

print("Vui lòng nhập một số nguyên hợp lệ cho tổng tiền hóa đơn!")