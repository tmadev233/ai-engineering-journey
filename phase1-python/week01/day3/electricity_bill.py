kwh = float(input("Nhập số điện tiêu thụ trong tháng (kWh): "))

if kwh < 0:
     print("Không hợp lệ")
else:
    if kwh <= 50:
        bill = kwh * 1806
    elif kwh <= 100:
        bill = 50 * 1806 + (kwh - 50) * 1866
    else:
        bill = 50 * 1806 + 50 * 1866 + (kwh - 100) * 2167
    print(f"Tiền điện là: {bill:.0f} đ")
