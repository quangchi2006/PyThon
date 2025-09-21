M = float(input("Nhập khối lượng nước (gram): "))
dT = float(input("Nhập độ thay đổi nhiệt độ (°C): "))

C = 4.186  # J/g°C
joule_to_kWh = 2.777e-7
cost_per_kWh = 8.9  # cent

Q = M * C * dT  # Joules
kWh = Q * joule_to_kWh
cost = kWh * cost_per_kWh

print(f"Năng lượng cần thiết: {Q:.2f} J")
print(f"Năng lượng cần thiết: {kWh:.6f} kWh")
print(f"Chi phí điện: {cost:.4f} cent")
