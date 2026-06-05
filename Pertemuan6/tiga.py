angkagenap = 0
angkaganjil = 0

angka = int(input("Masukkan suatu angka atau ketik angka 0 untuk berhenti: "))

while angka != 0:   
    if angka % 2 == 1:  
        angkaganjil += 1
    else:   
        angkagenap += 1

    angka = int(input("Masukkan suatu angka atau ketik angka 0 untuk berhenti: "))

print("Jumlah Angka Ganjil:", angkaganjil)
print("Jumlah Angka Genap:", angkagenap)
