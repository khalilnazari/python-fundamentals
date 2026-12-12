# Tuples are used to store multiple items in a single variable.

# A tuple is ordered, allow duplicate and unchangeable 

mytuple = ("apple", "banana", "cherry", "apple")
mytuple = tuple(("apple", "banana", "cherry", "apple")) # double rounded-brackets  
mytuple = "apple", "banana", "cherry", "apple"

tuple_length = len(mytuple)

one_item_tuple = ("apple",) # must add a comma

tuple_type = type(mytuple) # <class 'tuple'>

multiple_data = (False, True, "string", 12, 2000, "tuple")

# ============ Access item ==========
item =multiple_data[1] # by index 

item =multiple_data[2:5] # by index range 
# The search will start at index 2 (included) and end at index 5 (not included).

item =multiple_data[:5]
item =multiple_data[2:]

# Negative range
item =multiple_data[-4:-2]

# check if exist 
is_exist = "apple" in mytuple # True
is_exist = "orange" in mytuple # False
is_exist = "apple" not in mytuple # False
# print(is_exist)


# ============ Update Tuple ==========
# Tuple is unchangeable 
# Convert Tuple to list, change and revert back 


x = ("apple", "banana", "cherry")
y = list(x)
y[1] = "kiwi" # change 
y.append("orange") # add 

# add two tuples 
x = tuple(y)
newTuple = ("grape",)
x += newTuple 

# remove item from tuple 
y = list(x)
y.remove("apple") 
x = tuple(y)


# ============ Update Tuple ==========
# packing = creating a tuple 
fruits = ("apple", "banana", "cherry", "orange", "grape")

# unpacking = extracting values from a tuple 
# (a, b, c, d, e) = fruits
# (apple, banana) = fruits # Error since there are more items 

(apple, banana, cherry, orange, grape) = fruits # correct: apple ['banana', 'cherry', 'orange', 'grape'] 
 

# Using Asterisk* for the rest 

(apple, *banana, grape) = fruits # apple ['banana', 'cherry', 'orange'] grape



# ============ Loop Tuple ==========
# similar to list: for, while 
thistuple = ("apple", "banana", "cherry")
for x in thistuple:
    # print(x)
    pass

# Loop through index number 
for i in range(len(thistuple)): 
    # print(thistuple[i])
    pass 

# while loop
i = 0
while (i < len(thistuple)): 
    # print(thistuple[i])
    i += 1
    pass 


# ============ Join Tuple ==========
tuple1 = ("a", "b" , "c")
tuple2 = (1, 2, 3)

tuple3 = tuple1 + tuple2
# print(tuple3)

fruits = ("apple", "banana", "cherry")
mytuple = fruits * 2

print(mytuple)
