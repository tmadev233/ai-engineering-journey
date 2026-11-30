principal = float(input("Nhập số tiền gửi: "))
rate = float(input("Nhập lãi suất năm (%): ")) / 100
year = float(input("Nhập số năm gửi: "))


total_amount = principal * (1+rate)**year
profit = total_amount - principal
print(f"Lãi kép là: {total_amount:,.2f} (Lãi: {profit:,.2f})")