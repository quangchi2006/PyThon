import math

d = float(input("Nhập độ cao (m): "))
g = 9.8
vi = 0

vf = math.sqrt(vi**2 + 2 * g * d)

print(f"Tốc độ của vật khi chạm đất: {vf:.2f} m/s")
