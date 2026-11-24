menus = ["Nasi Goreng", "Mie Ayam", "Soto"]
number_of_days = 3
sales = []

# Data Penjualan
for day in range(number_of_days):
    daily_sales = []

    for menu in menus:
        quantity = int(input(f"Day {day + 1}, {menu}: "))
        daily_sales.append(quantity)

    sales.append(daily_sales)

# Total penjualan setiap hari
print("Total per day:")

for i in range(number_of_days):
    daily_total = 0

    for quantity in sales[i]:
        daily_total += quantity

    print(f"Day {i + 1}: {daily_total}")

# Total Penjualan setiap menu
menu_totals = []

for j in range(len(menus)):
    menu_total = 0

    for i in range(number_of_days):
        menu_total += sales[i][j]

    menu_totals.append((menus[j], menu_total))

print("Total per menu:", menu_totals)

# Cari menu terlaris
best_name = menu_totals[0][0]
best_total = menu_totals[0][1]

for name, total in menu_totals:
    if total > best_total:
        best_name = name
        best_total = total

print(f"Best seller: {best_name} ({best_total})")