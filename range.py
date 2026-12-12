my_range = range(5, 20, 2)
# start from 5
# end to 20-1 = 19
# Add 2 in each iteration
 
for i in my_range:
    # print(i)
    pass
#output:
# 5
# 7
# 9
# 11
# 13
# 15
# 17
# 19
 
# print(my_range)
 
# create list using range
list_range = list(range(5)) # [0, 1, 2, 3, 4]
list_range = list(range(5, 20, 3)) # [5, 8, 11, 14, 17]
# print(list_range)
 
r = range(10)
# print(r[2]) # 2
# print(r[:5]) # range(0, 5)
 
 
# Membership testing
r = range(0, 10, 2)
# print(6 in r) # True
# print(7 in r) # False
 
 
r = range(0, 10, 2)
# print(len(r)) # 5
 
 
 
mytuple = ("apple", "banana", "cherry")
myit = iter(mytuple)
 
print(next(myit))
print(next(myit))
print(next(myit))
print(next(myit))
 
# built-in modules
import platform
 
x = platform.system()
x = platform.machine()
x = dir(platform)
# print(x)
 