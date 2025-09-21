meal_cost = float(input("Nhập chi phí bữa ăn: "))

tip = meal_cost * 0.18
tax = meal_cost * 0.05
total = meal_cost + tip + tax

print("Tiền bữa ăn: {:.2f}".format(meal_cost))
print("Tiền boa (18%): {:.2f}".format(tip))
print("Thuế (5%): {:.2f}".format(tax))
print("Tổng cộng: {:.2f}".format(total))
