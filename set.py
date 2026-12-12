# Set in Python 

# Sets are used to store multiple items in a single variable.

# A set is a collection which is unordered, unchangeable, and unindexed.

# use set constractor 
thisset = set(("apple", "banana", "cherry"))

# or curly braces 
thisset = {"apple", "banana", "cherry", "apple", True, 1, False, 0}
print(thisset) # {False, True, 'banana', 'apple', 'cherry'}
# True & 1 / False & 0 are treated as duplicated and only one of them will be there. 

# get length 
set_length = len(thisset)


# Set items can be of any data type:
set1 = {"apple", "banana", "cherry"}
set2 = {1, 5, 7, 9, 3}
set3 = {True, False, False}
set4 = {"abc", 34, True, 40, "male"}


# set type 
# print(type(set_length)) # <class 'int'>

# ================ Access Set item =================
for x in thisset: 
    # print(x)
    pass 

print("banana" in thisset) # True
print("banana" not in thisset) # False


# ================ Add set item =================
thisset.add("orange")

# Add items from another set into the current set, use the update() method.
tropical = {"pineapple", "mango", "papaya"}
thisset.update(tropical)

# Add Any Iterable
mylist = ["kiwi", "orange"]
thisset.update(mylist)

# ================ Remove set item =================
# remove()
thisset.remove("banana")
# thisset.remove("mangosss") # It will raise error as the item doesnot exist 

# discard()
thisset.discard("mango")
thisset.discard("mangosss") # this doesn't raise error 


# clear set 
# thisset.clear()


# delete set completely 
# del thisset
# print(thisset)

# ================= Loop ==========

for x in thisset:
  # print(x)
  pass 

# ================= Join Sets =========
set1 = {"a", "b", "c"}
set2 = {1, 2, 3, "c"}

set3 = set1.union(set2) # join both, keep only unique vlaues 

# join multiple 
set1 = {"a", "b", "c"}
set2 = {1, 2, 3}
set3 = {"John", "Elena"}
set4 = {"apple", "bananas", "cherry"}

# myset = set1.union(set2, set3, set4)
myset = set1 | set2 | set3 | set4 # only sets allwoed 


# join set and tuple 
x = {"a", "b", "c"}
y = (1, 2, 3)

z = x.union(y)
# print(z)


set1 = {"a", "b" , "c"}
set2 = {1, 2, 3}

set1.update(set2)
print(set1)

