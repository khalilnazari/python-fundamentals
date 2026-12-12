# JSON 


import json 

# some JSON:
data =  '{ "name":"John", "age":30, "city":"New York"}'

# parse json:
parsed_json = json.loads(data)

# dict data 
dict_data = {
  "name": "John",
  "age": 30,
  "city": "New York"
}
# convert into json 
json_data = json.dumps(dict_data)

print(json_data)

# convert a big object into json 
x = {
  "name": "John",
  "age": 30,
  "married": True,
  "divorced": False,
  "children": ("Ann","Billy"),
  "pets": None,
  "cars": [
    {"model": "BMW 230", "mpg": 27.5},
    {"model": "Ford Edge", "mpg": 24.1}
  ]
}

# print(json.dumps(x))
print(json.dumps(x, indent=2, sort_keys=True)) # print json beautifuly

# somore example 
print(json.dumps({"name": "John", "age": 30}))
print(json.dumps(["apple", "bananas"]))
print(json.dumps(("apple", "bananas")))
print(json.dumps("hello"))
print(json.dumps(42))
print(json.dumps(31.76))
print(json.dumps(True))
print(json.dumps(False))
print(json.dumps(None))