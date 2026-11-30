bill = float(input("Nhập tổng tiền hóa đơn: "))
tip = float(input("Nhập tip (%): "))
people = int(input("Nhập số người: "))

tip_rate = tip / 100
amount_per_person = (bill + bill * tip_rate) / people
print(f"Số tiền mỗi người phải trả là : {amount_per_person:,.2f}")
