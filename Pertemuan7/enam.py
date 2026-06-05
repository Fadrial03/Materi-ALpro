angka_list = [1, 2, 3, 4, 5]

nilai_baru = int(input("Masukkan angka untuk mengganti bagian tengah: "))
angka_list[2] = nilai_baru

del angka_list[-1]

print("Jumlah elemen sekarang:", len(angka_list))

print(angka_list)