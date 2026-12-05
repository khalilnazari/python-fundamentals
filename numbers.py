# Numbers 


# int
my_int = 12
my_int = int(12)

x = 1
y = 35656222554887711
z = -3255522

# float
my_float = 12.90
my_float = 10.3
my_float = float(12.3)

x = 1.10
y = 1.0
z = -35.59

# Float can also be scientific numbers with an "e" to indicate the power of 10.
x = 35e3
y = 12E4
z = -87.7e100


# complex
my_complex = 12j 
my_complex = complex(12j)

x = 3+5j
y = 5j
z = -5j

# Verify the type using type()
print(type(12)) # <class 'int'>
print(type(12.3)) # <class 'float'>
print(type(12j)) # <class 'complex'>


# Numbers Type conversion 
print(float(12)) # 12.0
print(int(12.23)) # 12
print(complex(120.33)) # 120.33+0j


# Casing Numbers vs Strings
print(int("12")) # 12
print(float("12")) # 12.0
# print(float("s12")) # error 

print(str(12)) # '12'
print(str(3.0)) # '3.0'


# Generate random number - no builtin function use random library 
import random

print(random.randrange(1, 100))