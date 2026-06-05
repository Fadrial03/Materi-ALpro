# meminta user memasukkan kata
kata = input("Masukkan sebuah kata: ")

# mengubah kata menjadi huruf kapital
kata = kata.upper()

# perulangan untuk membaca setiap huruf
for huruf in kata:
    if huruf == 'A':
        continue
    elif huruf == 'I':
        continue
    elif huruf == 'U':
        continue
    elif huruf == 'E':
        continue
    elif huruf == 'O':
        continue
    else:
        print(huruf)
