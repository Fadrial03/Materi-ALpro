jam = int(input("Waktu mulai (jam): "))
menit = int(input("Waktu (menit): "))
durasi = int(input("Durasi acara (menit): "))


Tmenit = menit + durasi
Jselesai = jam + Tmenit // 60
Mselesai = Tmenit % 60


print("Waktu selesai acara :", Jselesai, ":", Mselesai)