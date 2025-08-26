#Use a for loop
#Creating a mixed-type list\
myMixedTypeList = [45, 290578, 1.02, True, "My dog is on the bed.", "45"]
for values in myMixedTypeList:
    print("{}. is of the data type {}".format(values, type(values)))

#perulangan dengan range
for j in range(9):
    print(j)

#perulangan pada dictionary
data = {"Nama" : "Budi", "Umur" : 25}
for key, value in data.items():
    print(key, ":", value)
    
#perulangan bersarang
for i in range(1, 8):
    for j in range(1, 9):
        print(f"i={i}, j={j}")


myFruitList = ["Semangka", "Apel", "Naga"]
for en, d in enumerate(myFruitList):
    print("{}. {}".format(en+1, d))


