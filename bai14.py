import math

a = int(input("Nhập số nguyên a: "))
b = int(input("Nhập số nguyên b: "))

print("Tổng:", a + b)
print("Hiệu:", a - b)
print("Tích:", a * b)

if b != 0:
    print("Thương:", a / b)
    print("Phần dư:", a % b)
else:
    print("Không thể chia cho 0!")

if a > 0:
    print("log10(a):", math.log10(a))
else:
    print("Không thể tính log10 với a <= 0")

print(f"a^b = {a**b}")
