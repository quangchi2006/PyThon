# Nhập vào chuỗi
s = input("Nhập chuỗi: ")

# Lấy 5 ký tự đầu và 5 ký tự cuối
first5 = s[:5]           # 5 ký tự đầu
last5 = s[-5:]           # 5 ký tự cuối

# Xuất ra màn hình
print("Năm ký tự đầu:", first5)
print("Năm ký tự cuối:", last5)

# In trên 1 dòng cách nhau 1 khoảng trắng (4 chuỗi)
print(first5, last5, first5, last5)

# In trên 4 dòng
print(first5)
print(last5)
print(first5)
print(last5)
