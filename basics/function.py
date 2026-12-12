# function in python

def my_function(): 
  print('hello from function')

my_function()
my_function()
my_function()


# function name 
"""
myfunction2(): # good 
my_function(): # good 
_myfunction(): # good 
1_myfunction(): #incorrect
"""

# return value 
def get_greeting():
  return "Hello Python"

message = get_greeting()
print(message)


# emtpy function using pass 
def emtpy_function(): 
  pass 

# ============== arguments ===============
def my_function(name): 
  print("hello", name)

my_function("Khalil")

# multiple argumens 
def my_function(fname, lname):
  print(fname + " " + lname)

my_function("Emil", "Refsnes")

# default values 
def my_function(name="User"): 
  print(name)

my_function()
my_function("Khalil")

# ================ Keyword arguments =============
def my_function(animal, name):
  print("I have a", animal)
  print("My", animal + "'s name is", name)

my_function(animal = "dog", name = "Buddy")
