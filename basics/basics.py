# Single line comment 
"""
This is a
Multiline comment 
In Python programming language 
"""

# ============== Print / output ======================
print("Print: no semi-colon in Python is weird and good :)")
print("one"); print('tow'); print("three")
print(2026)

# Print in the same line by using `end=""` in the first print. end=" " just add a space.
print("Hello!", end=" ")
print("I'm learning Python")

# Print mix of values 
print("I am", 35, "years old.")


# ============== Creating variable ======================
# number 
number_int = 100 
number_float = 100.40
string_one = "this is string"
string_two = 'this is also a string'

print(number_int, number_float, string_one, string_two)

# check type 
print(type(number_int)) # <class 'int'>
print(type(string_two)) # <class 'str'>

# Variable naming
camleCase="camle case naming"
snake_case="variable name using snake case"
PascalCase="pascal case naming"
variable_2_with_1 = "Variable name can have number in the middle and end but not as first char"

# Multiple variable naming
x, y, z = "Orange", "Banana", "Cherry"

# Assigning same values to multiple variables 
x = y = z = "Orange"

# printing variable same as above 
print(x, y, z)


# Global Variable 
x = "awesome"

def myfunc():
  print("Python is " + x)

myfunc()