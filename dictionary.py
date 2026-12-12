# Dictionaries are used to store data values in key:value pairs.
# Ordered
# changeable
# no duplicated allowed
 
thisdict = {
    "brand": "Ford",
    "model": "Mustang",
    "year": 1968,
    "year": 1965
}
# {'barnd': 'Ford', 'model': 'Mustang', 'year': 1965}
 
singlevalue = thisdict["brand"] # Ford
 
dict_leng = len(thisdict) # 3
 
# The values in dictionary items can be of any data type:
thisdict = {
  "brand": "Ford",
  "electric": False,
  "year": 1964,
  "colors": ["red", "white", "blue"]
}
# {'brand': 'Ford', 'electric': False, 'year': 1964, 'colors': ['red', 'white', 'blue']}
 
 
 
# print(type(thisdict)) # <class 'dict'>
 
# create dictionary using dict() constractor
thisdict = dict(name='John', age=12, country="Malaysia", isActive=True)
 
 
 
 
# ==================== Access Dictionary Items ====================
# using key
thisdict = {
  "brand": "Ford",
  "model": "Mustang",
  "year": 1964
}
result = thisdict["model"]
 
# using .get()
result = thisdict.get("model")
 
# get all keys
result = thisdict.keys()
# for r in result:
#     print(thisdict[r])
 
# get all values
result = thisdict.values()
# for r in result:
#     print(r)
 
 
 
# ==================== Change Dictionary Items ====================
# using key
thisdict["year"] = 2010
 
# using .update
thisdict.update({"year": 2020})
 
 
# ==================== Add Dictionary Items ====================
thisdict["color"] = "red"
 
# using .update()
thisdict.update({"country": "USA"})
 
 
# ==================== Remove Dictionary Items ====================
# using pop
thisdict.pop("country")
 
# using popitem(), it removes the last inserted item
thisdict.popitem()
 
 
# using del
# del thisdict["year"]
 
# remove the whole dict
# del thisdict
# print(thisdict) #this will cause an error because "thisdict" no longer exists.
 
# empty a dict using clear()
# thisdict.clear()
 
# print(thisdict) # {}
 
 
# ==================== Loop Dictionaries ====================
# print keys
for x in thisdict:
    # print(x)
    pass
 
for x in thisdict.keys():
    # print(x)
    pass
 
# print values
for x in thisdict:
    # print(thisdict[x])
    pass
 
for x in thisdict.values():
    # print(x)
    pass
 
 
# print both keys and values
for x, y in thisdict.items():
    # print(x, y)
    pass
 
 
# ==================== Copy Dictionary ====================
# using .copy()
mydict = thisdict.copy()
 
# using dict constractor
mydict = dict(thisdict)
 
thisdict.update({"country": "UAT2", "color": "black"})
print(mydict)