#For Loop: Cetak angka 1 sampai 5
for i in range(1, 6):
     print("Angka:", i)

#While Loop: Hitung mundur dari 5
angka = 5
while angka > 0:  
    print("Hitung mundur:", angka)
    angka -= 1  

#Loop dengan If Else: Cetak genap/ganjil
for i in range(1, 11): 
    if i % 2 == 0:
        print(i, "adalah bilangan genap")
    else:
        print(i, "adalah bilangan ganjil")

#Loop untuk nilai sekolah
nilai_siswa = [90, 45, 78, 82, 60]

for nilai in nilai_siswa:
    if nilai >= 75:
        print("Nilai", nilai, "-> LULUS")
    else:
        print("Nilai", nilai, "-> TIDAK LULUS")