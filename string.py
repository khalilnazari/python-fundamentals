# Strings in python

str_double_quote = "this is a s string"
str_single_quote = "this is also a s string"
str_multi_line = """
this is a multi
line 
string
in Python
""" 
str_multi_line = '''
this is a multi
line 
string
in Python
using three single quotes
'''

# String is array - single char is accessible 
a = "hello"
print(a[2])

# Looping through string 
for x in "banana": 
  # print(x)
  pass

# Get string length using le()
print(len(a))

# Checking string, using in 
print("a" in a) # False
print("ell" in a) # True
if "a" in a: 
  print('a not exist in hello')

if "ell" in a: 
  print("ell exsit in hello")

if "a" not in a: 
  print('a not exist in hello')


# ================ Slicing Strings ================
b = "hello world"
print(b[2:4]) ## ll - start from position 2 and stop at postion 4(excluding position 4)

print(b[:4]) # from start to postion 4(excluding position 4)

print(b[2:]) # start from position 2 till end 

print(b[-7:-2])



# ================ Modeify Strings ================
a = "Hello, World!"
b = a.upper()
b = a.lower()
b = a.strip()
b = a.replace("H", "J")
b = a.split(",")
# print(b)

# ================ Concatenate Strings ================
a = "Hello"
b = "World"
c = a + b
# print(c)


# ================ Format Strings ================
# combine string with numeric variable using f-string
age =23
text = f"My name is khalil, I'm {age}"

# Modefier add decimals 
price = 23
text = f"The price is {price:.2f} dolors"
# print(text)

# operation 
# print(f"multiplication: {3 * 4}")



# ================ Escape Character ================
# use \" to scape "
text ="I love \"Python\" for real"
text ="I love \"Python\" \n for real"
text ="I love \"Python\" \n for real with a \t tab here"
# print(text)


# ================ Strings methods ================
text = "these are Python string Methods"
# text = text.capitalize()
# text = text.casefold()
# text = text.center(10)
text = text.count("are")
print(text)


""" 
there are many more pythong string methods 
Ref: https://coddy.tech/playground/python
Ref: https://www.w3schools.com/python/python_ref_string.asp 
"""