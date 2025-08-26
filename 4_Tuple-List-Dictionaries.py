#Defining a list
myFruitList = ["Semangka", "Apel", "Naga"]
print(myFruitList)
print(type(myFruitList))

#Accessing a list by position
print(myFruitList[0])
print(myFruitList[1])
print(myFruitList[2])

#Changing the values in a list
myFruitList[2] = "Pear"
print(myFruitList)
#------------------------------------------------------------------------
#Defining a tuple
myFruitList = ("Apel", "Banana", "Cherry")
print(myFruitList)
print(type(myFruitList))
#Accessing a tuple by position
print(myFruitList[0])
print(myFruitList[1])
print(myFruitList[2])
#-----------------------------------------------------------------------
#Defining a Dictionaries
myFavoriteFruitDictionary = {
    "David" :  "Apel",
    "Budi" : "Banana",
    "Joko" : "Pear"
}
#Accessing a Dictionaries by position
print(myFavoriteFruitDictionary)
print(type(myFavoriteFruitDictionary))
print(myFavoriteFruitDictionary["David"])
print(myFavoriteFruitDictionary["Budi"])