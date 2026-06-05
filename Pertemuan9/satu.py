# Bubble Sort biasa (tanpa optimasi)

my_list = []

# input jumlah data
num = int(input("Masukkan panjang elemen list: "))

# input elemen
for i in range(num):
    val = float(input("Masukkan elemen: "))
    my_list.append(val)

# proses bubble sort biasa
n = len(my_list)
for i in range(n):
    for j in range(0, n - i - 1):
        if my_list[j] > my_list[j + 1]:
            my_list[j], my_list[j + 1] = my_list[j + 1], my_list[j]

# output
print("\nSorted:")
print(my_list)