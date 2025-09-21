import math

a = float(input("Nhập cạnh tam giác đều a: "))

p = (3 * a) / 2  # nửa chu vi
S = math.sqrt(p * (p - a) * (p - a) * (p - a))

print("Diện tích tam giác đều (theo định lý Heron) là:", S)
