number_of_rows = 4
seats_per_row = 5

# Membuat denah 4 x 5 dengan list yang berbeda
seats = [["."] * seats_per_row for _ in range(number_of_rows)]

seats_taken = 0

while True:
    # Tampilkan denah
    for i in range(number_of_rows):
        print(f"Row {i + 1}:", *seats[i])

    row = int(input("Row (0 to stop): "))

    if row == 0:
        break

    seat = int(input("Seat: "))

    # Cek rentang
    if row < 1 or row > number_of_rows or seat < 1 or seat > seats_per_row:
        print("Invalid seat.")
    
    # Cek kursi sudah terisi
    elif seats[row - 1][seat - 1] == "X":
        print("Seat already taken.")
    
    # Pesan kursi
    else:
        seats[row - 1][seat - 1] = "X"
        seats_taken += 1
        print("Seat booked.")

print(f"Seats taken: {seats_taken}")