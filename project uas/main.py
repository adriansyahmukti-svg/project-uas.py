from process import Proses
from view import View

p = Proses()
v = View()

while True:
    try:
        nama = input("Nama  : ")
        nilai = int(input("Nilai : "))
        if nilai < 0 or nilai > 100:
            raise ValueError
        p.tambah(nama, nilai)
    except:
        print("Input salah!")
        continue

    if input("Tambah lagi? (y/n): ") != "y":
        break

v.tampil(p.data)
