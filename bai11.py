dai = float(input("Nhập chiều dài (m): "))
rong = float(input("Nhập chiều rộng (m): "))

dien_tich_m2 = dai * rong
dien_tich_acre = dien_tich_m2 / 43560  # theo đề: 1 acre = 43560 m²

print("Diện tích cánh đồng là:", dien_tich_acre, "Mẫu Anh")
