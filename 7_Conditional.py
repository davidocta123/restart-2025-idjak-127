# Comperative Operator -> Always Return True/False
# <, >, <=, >=, ==, ===, !=
value1 = 7
value2 = 10
print(value1 == value2)

# Logikal Operator -> working with Comperative Operator
# and, or
value3 = 8
value4 = 12
value5 = 18
print(value4 > value5 and value3 < value4)
print(value4 < value5 or value3 < value4)

# Conditional Statement
nama = "David Octa"
tahun_masuk = 2021
tahun_lulus = 2026
spending_time =  tahun_lulus - tahun_masuk

if(spending_time < 4):
    print("Punya Potensi Cumlaude")
    
elif(spending_time == 4):
    print("Lulus Tepat Waktu")

else:
    print("Waduh Jangan Sampe DO")
    

# Conditional Statement Mengikuti Modul Lab
userReply = input("Would you like to buy stamps, buy an envelope, or make a copy? (Enter stamps, envelope, or copy) ")
if userReply == "stamps":
    print("We have many stamp designs to choose from.")
elif userReply == "envelope":
    print("We have many envelope sizes to choose from.")
elif userReply == "copy":
    copies = input("How many copies would you like? (Enter a number) ")
    print("Here are {} copies.".format(copies))
else:
    print("Thank you, please come again.")