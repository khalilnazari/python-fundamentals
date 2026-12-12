# ========== Assignement operator ==========
x = 10
x = x + 3
x = x - 3
x = x * 3
x = x / 3
x = x % 3

x = 10
x = x // 3
x = x ** 3

x = 10
x = x & 3
x = x | 3
x = x ^ 3

x = 10
x = x >> 3
x = x << 3
# print(x)

# ========== Ternary operator ==========
num = 5
day = "weekend" if num > 5 else "workday"


x = "Fri" if num == 5 else "Sat" if num == 6  else "Sun" if num == 7 else "weekday"
# print(x)

# ========== Comparison Operators ===========
x = 5
y = 3

check = x == y
check = x != y
check = x > y
check = x < y
check = x >= y
check = x <= y
check = 1 < x < 10
check = 1 < x and x < 10

# print(check)

# ============ Logical Operators ============
check = x < 10 and y < 5
check = x < 10 or y > 5

# print(check)


# ============ Identity Operators ============
# is / is not 
x = ["apple", "banana"]
y = ["apple", "banana"]
z = x

# print(x is z)
# print(x is y)
# print(x == y)
# print(["a"] is not ["a"]) # True 
# print("a" is not "a") # False 

# ============ Membership Operators ============
fruits = ["apple", "banana", "cherry"]
is_true = "banana" in fruits # True 
is_true = "banana" not in fruits # false 


text = "hello world"
is_true = "hello" in text # True 
is_true = "hello" not in text # False 


# ============ Bitwise Operators ============
a = True 
b = False 

if a & b: 
    print("ok") # it never goes here 

if a | b: 
    print("ok") # ok

# AND / &
is_true = 7 & 3

# OR / | 
is_true = 6 | 3

# XOR / ^
is_true = 6 ^ 3

# NOT / ~
is_true = bool(~3)

# >> / Zero fill left shift  
# >> / Zero fill left right  
print(is_true)


# ============= Operator Precedence =========
# https://www.w3schools.com/python/python_operators_precedence.asp


