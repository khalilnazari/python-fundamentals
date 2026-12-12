# The try block lets you test a block of code for errors.
# The except block lets you handle the error.
# The else block lets you execute code when there is no error.
# The finally block lets you execute code, regardless of the result of the try- and except blocks.


# try-except 
try: 
  print('this is try block')
except: 
  print("An exception is occured")


# multiple except 
try: 
  print("This is try block 1")
except NameError: 
  print("An exception is ocurred", NameError)
except: 
  print("Another exception is ocurred")


# else 
try: 
  print("A try block 2")
except: 
  print("Another exception is ocurred")
else: 
  print("This is an else block")


# finnaly block 
try: 
  print('this is try block')
except: 
  print("An exception is occured")
finally: 
  print("This is finally here..")


# nested try-except 
'''
try: 
  f = open("document.txt")
  print('file opened')
  try: 
    print('writing to file ...')
    f.write("hello world from try-except")
    print('write finished...')
  except:
    raise TypeError("Only integers are allowed")
    raise Exception("Sorry, no numbers below zero")
    print("Something went wrong when writing to the file (nested)")
  finally:
    f.close()
except NameError: 
  print("Something went wrong when opening the file", NameError)
'''

x = -1
if x < 0:
  raise Exception("Sorry, no numbers below zero")

x = "hello"
if not type(x) is int:
  raise TypeError("Only integers are allowed")