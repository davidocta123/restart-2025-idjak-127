#Belajar Membuat Variable
myVariable = "AWS Restart"
print(myVariable)
myNumber = 1
print(myNumber)

#Belajar Menggabungkan Variable String
nama = "David"
Asal_Kota = "Kota Bekasi"
print(nama + " Berasal dari " + Asal_Kota)


#Belajar Menggabungkan Integer dan String
nama = "David"
Jumlah_Saudara = 2
#Mengecek Tipe data dalam Variable
print(type(nama))
print(type(Jumlah_Saudara))
#Pemanggilan sebuah Variable (cara simple)
print(nama + " Mempunyai " + str(Jumlah_Saudara) + " Saudara ")
#Pemanggilan sebuah Variable (cara keren)
print("{} mempunyai {} Saudara".format(nama, str(Jumlah_Saudara)))

myValue = True
myNumber = 3.14
myNumber1 = 2
myNumber2 = 5j
print(type(myValue))
print(type(myNumber))
print(type(myNumber1))
print(type(myNumber2))

angka1 = 10
angka2 = 55
print(angka1 + angka2)
print(angka1 - angka2)
print(angka1 * angka2)
print(angka1 / angka2)