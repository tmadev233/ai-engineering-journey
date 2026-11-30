total_second = int(input("Nhập tổng số giây bạn muốn quy đổi: "))
hour = total_second // 3600
minute = total_second % 3600 // 60
second = total_second  % 60
print(f"{hour} giờ {minute} phút {second} giây")