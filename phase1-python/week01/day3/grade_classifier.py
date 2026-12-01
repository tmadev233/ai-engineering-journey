score = float(input("Nhập điểm hệ 10: "))
if score < 0 or score > 10:
    print("Điểm không hợp lệ")
elif score >= 8.5:
    print("Giỏi")
elif score >= 7.0:
    print("Khá")
elif score >= 5.5:
    print("Trung bình")
elif score >= 4.0:
    print("Yếu")
else: 
    print("Kém")