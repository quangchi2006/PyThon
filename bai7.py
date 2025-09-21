import math 

a = float(input("Nhập cạnh a: "))
b = float(input("Nhập cạnh b: "))
c = float(input("Nhập cạnh c: "))

A_deg = float(input("Nhập góc A (độ): "))
B_deg = float(input("Nhập góc B (độ): "))
C_deg = float(input("Nhập góc C (độ): "))

# Đổi từ độ sang radian
A = math.radians(A_deg)
B = math.radians(B_deg)
C = math.radians(C_deg)

S1 = 0.5 * a * b * math.sin(C)
S2 = 0.5 * a * c * math.sin(B)
S3 = 0.5 * b * c * math.sin(A)

print("Diện tích theo S = 1/2 ab sinC:", S1)
print("Diện tích theo S = 1/2 ac sinB:", S2)
print("Diện tích theo S = 1/2 bc sinA:", S3)
