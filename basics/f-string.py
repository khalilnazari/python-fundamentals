# f-string 
txt = f"The price is 49 dollars"

# placeholder 
price = 40
txt = f"The price is {price} dollars"

# modifier 
txt = f"The price is {price:.2f} dollars"

txt = f"The price is {95:.2f} dollars"


# perform operation 
txt = f"The price is {20 * 59} dollars"

price = 59
tax = 0.25
txt = f"The price is {price + (price * tax)} dollars"


price = 49
txt = f"It is very {'Expensive' if price>50 else 'Cheap'}"


# execute function in f-string 
fruit = "apples"
txt = f"I love {fruit.upper()}"


def myconverter(x):
  return x * 0.3048

txt = f"The plane is flying at a {myconverter(30000)} meter altitude"


# more modifiers 

price = 59000
txt = f"The price is {price:,} dollars"
# print(txt)


# format()
price = 49
txt = "The price is {} dollars"
# print(txt.format(price))


txt = f"The price is {90:.2f} dollars"
# print(txt)


#mutliple values 
quantity = 3
itemno = 567
price = 49
myorder = "I want {} pieces of item number {} for {:.2f} dollars."
# print(myorder.format(quantity, itemno, price))


quantity = 3
itemno = 567
price = 49
myorder = "I want {0} pieces of item number {1} for {2:.2f} dollars."
# print(myorder.format(quantity, itemno, price))


age = 36
name = "John"
txt = "His name is {1}. {1} is {0} years old."
# print(txt.format(age, name))

myorder = "I have a {carname}, it is a {model}."
print(myorder.format(carname = "Ford", model = "Mustang"))