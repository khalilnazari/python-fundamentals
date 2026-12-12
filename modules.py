# import a built-in module 
import platform
 
x = platform.system()
x = platform.machine()
x = dir(platform)
# print(x)


import datetime 
dt = datetime.datetime

print("Now: ", dt.now())

dt = dt.now()
print(dt.year)
print(dt.strftime("%A"))


# camelcase module 
import camelcase

c = camelcase.CamelCase()

txt = "hello world"

print(c.hump(txt))

# import custom module 
import modulestest

modulestest.moduletest() # call the moduletest function 