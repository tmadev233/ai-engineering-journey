import random

secret = random.randint(1, 100)
attempts = 0

while True:
    guess = int(input("Hãy đoán 1 số bất kỳ: "))
    attempts += 1
    if guess > secret:
        print("Lớn quá!")
    elif guess < secret:
        print("Nhỏ quá")
    else:
        print(f"Chúc mừng bạn đoán đúng! | Số lượt đoán là: {attempts}")
        break

