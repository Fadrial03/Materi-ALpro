my_list = []
swapped = True


# input jumlah data
num = int(input("Masukkan panjang elemen list yang akan diurutkan: "))


# input elemen list
for i in range(num):
    val = float(input("Masukkan elemen list: "))
    my_list.append(val)


# proses bubble sort
while swapped:
    swapped = False
    for i in range(len(my_list) - 1):
        if my_list[i] > my_list[i + 1]:
            swapped = True
            my_list[i], my_list[i + 1] = my_list[i + 1], my_list[i]


# output hasil
print("\nSorted:")
print(my_list)
