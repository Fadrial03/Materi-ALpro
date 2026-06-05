#Exo merupakan grup vokal asal korea selatan beranggotakan 9 orang: Suho, Kai, Chanyeol, Sehun, DO, Baekhyun, Xiumin, Lay dan Chen.
#Langkah 1: buatlah sebuat list kosong dengan nama exo
#Langkah 2: gunakan method append( ) untuk menambahkan anggota:Suho, Kai, Chanyeol dan Sehun.
#Langkah 3: gunakan for untuk menambahkan anggota: DO, Baekhyun, Kris, Lay, Luhan, Tao, dan Chen.
#Langkah 4: Hapuslah anggota: Kris, Luhan dan Tao
#Langkah 5: gunakan method insert() untuk menambahkan anggota Xiumin pada elemen ke tiga dari terakhir

exo = []

print("Langkah 1:", exo)

exo.append("Suho")
exo.append("Kai")
exo.append("Chanyeol")
exo.append("Sehun")

print("Langkah 2:", exo)

anggota_baru = ["DO", "Baekhyun", "Kris", "Lay", "Luhan", "Tao", "Chen"]
for anggota in anggota_baru:
    exo.append(anggota)

print("Langkah 3:", exo)

exo.remove("Kris")
exo.remove("Luhan")
exo.remove("Tao")

print("Langkah 4:", exo)

exo.insert(-2, "Xiumin")

print("Langkah 5:", exo)

print("Jumlah anggota exo:", len(exo))