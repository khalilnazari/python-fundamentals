# ==================== If else in Python ==================
 
# Using expression directly in if state state  
m = 3
n = 10
if m < n:
    print("yes")
    # this block can be any operation
else:
    print("no")
    # this block can be any operation
 
 
# Using variable in if statement
condition = 1 > 2  
if condition:
    print("yes")
else:
    print("no")
 
 
# else-if to evaluate another condition
a = 100
b = 100
if a > b:
    print("Yes")
elif a == b:
    print("No - elif")
 
# muliple elif
temperature = 22
 
if temperature > 30:
  print("It's hot outside!")
elif temperature > 20:
  print("It's warm outside")
elif temperature > 10:
  print("It's cool outside")
else: # fallback
  print("It's cold outside!")
 
 
# Short hand if
a = 4
b = 2
if a > b: print("4 is greather then 2")
 
 
# Short hand if else
print("A") if a > b else print("B")
 
# assign a value with if ... else
bigger = a if a > b else b
print("Bigger is ", bigger)
 
# multiple condition on one line
a = 330
b = 330
print("A") if a > b else print("=") if a == b else print("B")
 
 
username = ""
display_name = username if username else "Guest"
print("Welcome,", display_name)
 
x = 15
y = 20
max_value = x if x > y else y
print("Maximum value:", max_value)
 

# =================== Python match ==================

# It's switch in JavaScript 

day = 4
match day: 
  case 1: 
    print("Mon")
  case 2: 
    print("Tue")
  case 3:
    print("Wed") 
  case 4: 
    print("Thu")
  case 5: 
    print("Fri")
  case 6: 
    print("Sat")
  case 7:
    print("Sun")
  case _: # default
    print("invalid day")

# combine values 
match day: 
  case 1 | 2 | 3 | 4 | 5: 
    print('week days')
  case 6 | 7:
    print("weekend")
  case _: 
    print("invalid day")