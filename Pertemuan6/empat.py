secret_number = 3

print(
"""
+=======================================+
| Selamat datang di game saya, muggle!  |
| masukkan suatu angka dan tebak        |
| angka berapa yang saya pilih          |
| untuk kamu.                           |
| Jadi, berapa angka rahasianya?        |
+=======================================+
""")

angka = int(input("Masukkan angka tebakan: "))

while angka != secret_number:
    print("hahaha! kamu nyangkut deh di Loop saya")
    angka = int(input("Masukkan angka tebakan lagi: "))

print("Selamat, Muggle! kamu bebas sekarang!")