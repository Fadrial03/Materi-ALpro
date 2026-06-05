# Game Tebak Angka Rahasia Pesulap

secret_number = 777

print("🔮 Selamat datang di permainan Pesulap!")
print("Tebak angka rahasia pesulap untuk bisa keluar dari loop sihirnya.\n")

while True:
    tebakan = int(input("Masukkan angka tebakanmu: "))

    if tebakan == secret_number:
        print("✨ Selamat, Muggle! kamu bebas sekarang!")
        break
    else:
        print("😈 hahaha! kamu nyangkut deh di Loop saya, coba lagi!\n")
