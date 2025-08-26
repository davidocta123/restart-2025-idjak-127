myString = "This is String"
print(myString)
print(type(myString))
print(myString + " ini adalah tipe data " + str(type(myString)))
print("{} ini adalah tipe  data ".format(type(myString)))

#Menggabungkan kata String
firstName = "David"
lastName = " Octa "
fullName = firstName + lastName
print(fullName)

name = input("What is Your Name? ")
print(name)

fruit = input("What is Your Favorite fruit? ")
food = input("What is Your Favorite food? ")
print("I like fruit "+ fruit + " and i also like to eat " + food)
print("I like fruit {} and i also like to eat {}".format(fruit, food))

