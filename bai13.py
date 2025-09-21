n = int(input("Nhập số nguyên dương n: "))

if n > 0:
    s = n * (n + 1) // 2
    print("Tổng các số từ 1 đến", n, "là:", s)
else:
    print("Vui lòng nhập số nguyên dương!")
