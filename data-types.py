# Text Type:	str
my_string = "this is a string in Python"
my_string2 = 'this is also a string'
empty_string = ""


# Numeric Types:	int, float, complex
my_int = 12
my_int = int(12)

my_float = 12.23
my_float = float(12.23)

my_complext = 12j
my_complext = complex(12j)


# Sequence Types:	list, tuple, range
my_list = ["apple", "banana", "cherry"]
my_list = list(("apple", "banana", "cherry"))


my_tuple = ("one", "two", "three")
my_tuple = tuple(("one", "two", "three"))

my_range = range(10) # 0 - 9
my_range = range(2, 10) # 2 - 10


# Mapping Type:	dict
my_dict = {"name" : "khalil", "age" : 36}
my_dict = dict(name="khalil", age=36)

# Set Types:	set, frozenset
my_set = {"apple", "banana", "cherry"}
my_set = set(("apple", "banana", "cherry"))

my_fronzenset = frozenset(("apple", "banana", "cherry"))

# Boolean Type:	bool
is_true = True 
is_true = bool(1) # any non-zero number 
is_true = bool("non-empty string")

is_false = False 
is_false= bool(0)
is_false= bool("") # or is_false = ""

# Binary Types:	bytes, bytearray, memoryview
my_byte = b"Hello"
my_bytearray = bytearray(5)
my_memoryview = memoryview(bytes(5))

# None Type:	NoneType
my_none = None
if my_none is None: 
  print('None is ok')
  print(my_none)


my_str = "hello"
if my_str is not None: 
  print('This is not None')

if bool(my_none): # false 
  print('hello')


# A function without a return statement returns None:
def myfunc(): 
  print('hllow')
x = myfunc()
print('myfunc ', x) # None