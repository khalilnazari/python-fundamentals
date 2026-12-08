"""
Array in Python all with different qualities and usage:
List
Tuple
Set
Dictionary
 
These are used to store collections of data.
 
==========
List is a collection which is ordered and changeable. Allows duplicate members.
Tuple is a collection which is ordered and unchangeable. Allows duplicate members.
Set is a collection which is unordered, unchangeable*, and unindexed. No duplicate members.
Dictionary is a collection which is ordered** and changeable. No duplicate members.
 
=============
 
"""
 
# List items are ordered, changeable, and allow duplicate values.
 
mylist = ["apple", "banana", "cherry", "mellon", "apricot"]
 
list_length = len(mylist)
 
# list can contains any type of data
list1 = ["apple", "banana", "cherry"]
list2 = [1, 5, 7, 9, 3]
list3 = [True, False, False]
list1 = ["abc", 34, True, 40, "male"]
 
list_type = type(mylist) # <class 'list'>
 
# list constractor
# Uses double rounded brackets instead of single square brackets.
thislist = list(("apple", "banana", "cherry"))
 
 
# access list item
first_item = mylist[0]
second_item = mylist[1]
 
# negative index
# -1 refers to the last item, -2 refers to the second last item etc.
last_item = mylist[-1]
second_last_item = mylist[-2]
 
# access elements by range of indexes
# print(mylist[1:4])
# print(mylist[2:]) # from third element till end
# print(mylist[:4]) # from first till third element
 
# print(mylist[-4:-1]) # from 4th-last to 2nd-last
 
 
 
# Check if an element exist
if "apple" in thislist:
    # print("apple exist")
    pass
 
# Change list item
mylist[1] = "berry"
mylist[2:4] =["carrot", "python"]
 
# using insert()
mylist.insert(2, "apple")
 
# Add new elemnet
mylist.append("orange") # at the end
mylist.insert(0, "cherry2")
 
# Add the elements of tropical to thislist:
 
tropical = ["mango", "pineapple", "papaya"]
mylist.extend(tropical)
 
# Add Any Iterable
thistuple = ("kiwi", "orange")
mylist.extend(thistuple)
 
# Remove list item
mylist.remove("cherry2")
mylist.remove("apple") # remove the first occurrence
mylist.pop(1) # remove specified index
mylist.pop() # remove the list item
del mylist[2] # remove specified index using del
 
# del mylist # remove the entire list
#this will cause an error because you have succsesfully deleted "thislist".
 
# ============ Loop Lists ================
# using for loop
for x in mylist:
    # print(x)
    pass
 
# loop through the index numbers
for i in range(len(mylist)):
    # print(i, " ", mylist[i])
    pass
 
# Using while loop
# i = 0
# while i < len(mylist):
    # print(i, " ", mylist[i])
    i += 1
    pass
 
# ============ Lists Comperhension ================
# [print(x) for x in mylist] # loop
newlist = [x for x in mylist if "p" in x] # only items that contains "p"
newlist = [x for x in mylist if x != "kiwi"] # all items except "apple"
newlist = [x for x in range(10)] # array 0 - 9
newlist = [x for x in range(10) if x%2 ==0] # all even numbers from 0 to 10
 
 
# ============ Sorting List ================
thislist = ["orange", "mango", "kiwi", "pineapple", "banana"]
thislist.sort()
thislist.sort(reverse = True) # or thislist.reverse()
# print(thislist)
 
thislist = [100, 50, 65, 82, 23]
thislist.sort()
thislist.sort(reverse = True) # or thislist.reverse()
# print(thislist)
 
 
def myfunc(n):
    return abs(n - 50)
    pass
 
thislist = [100, 50, 65, 82, 23]
thislist.sort(key = myfunc)
# print(thislist)
 
 
thislist = ["banana", "Orange", "Kiwi", "cherry"]
thislist.sort()
# print(thislist)
 
 
thislist = ["banana", "Orange", "Kiwi", "cherry"]
thislist.sort(key = str.lower)
thislist.reverse()
# print(thislist)
 
 
# ============ Copy Lists ================
thislist = ["apple", "banana", "cherry"]
# mylist = thislist.copy() # using .copy()
# mylist = list(thislist) # using list
mylist = thislist[:] # using slice operator
# thislist.append("new")
# print(mylist) # ['apple', 'banana', 'cherry']
 
 
# ============ JOIN Lists ================
thatlist = ["orange"]
# mylist = thislist + thatlist
 
#using loop & append
# for x in thatlist:
#     thislist.append(x)
 
# Using extend
thislist.extend(thatlist)
 
print(thislist)
 
# summary
"""
.append()
.clear()
.copy()
.count()
.extend()
.index()
.insert()
.pop()
.remove()
.reverse()
.sort()
 
"""