weight = float(input("Cân nặng của bạn là? (kg): "))
height = float(input("Chiều cao của bạn là? (m): "))

bmi = weight / (height**2)
print(f"BMI của bạn là: {bmi:.2f}")