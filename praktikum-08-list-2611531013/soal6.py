LAST_DIGIT = 3  # change to the last digit of your NIM31
daily_limit = 30000 + LAST_DIGIT * 1000
expenses = []

# Pengeluaran selama 7 hari
for i in range(7):
    expense = int(input(f"Day {i + 1}: "))
    expenses.append(expense)

# Hitung Total
total = 0
for expense in expenses:
    total += expense

# Hitung rata - rata
average = total / len(expenses)

# Pengeluaran tertinggi
highest = expenses[0]
highest_day = 1

for i in range(1, len(expenses)):
    if expenses[i] > highest:
        highest = expenses[i]
        highest_day = i + 1

# Hari di atas batas
days_above_limit = 0

for expense in expenses:
    if expense > daily_limit:
        days_above_limit += 1

print(f"Daily limit: {daily_limit}")
print(f"Total: {total}")
print(f"Average: {average:.1f}")
print(f"Highest: day {highest_day} ({highest})")
print(f"Days above limit: {days_above_limit}")


