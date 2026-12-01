n = int(input("Nhập số nguyên n: "))

if n < 2:
    print(f"{n} Không phải số nguyên tố")
else:
    is_prime = True
    for i in range(2, n):
        if n % i == 0:
            is_prime = False
            break
    if is_prime:
        print(f"{n} là số nguyên tố")
    else:
        print(f"{n} không phải là số nguyên tố")