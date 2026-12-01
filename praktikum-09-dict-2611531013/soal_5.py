n = int(input())

setoran = {}
total_cash = 0

for i in range(n):
    data = input().split()
    nama = data[0]
    nominal = int(data[1])

    if nama in setoran:
        setoran[nama] += nominal
    else:
        setoran[nama] = nominal

    total_cash += nominal

top_name = None
top_total = 0

for nama, total in setoran.items():
    print(f"{nama}: {total}")

    if total > top_total:
        top_total = total
        top_name = nama

print(f"Total cash: {total_cash}")
print(f"Top contributor: {top_name} ({top_total})")