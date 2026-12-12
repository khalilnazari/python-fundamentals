fruits = ["apple", "banana", "cherry", "orange", "melon"]

for fruit in fruits: 
  print(fruit)

# break and contineu 
for fruit in fruits: 
  if fruit == "cherry": 
    continue
  if fruit == "orange": 
    break
  print(fruit)


for i in range(8): # 0-7
  print(i)
for i in range(2, 8): # 2-7
  print(i) # 2 - 8 

for i in range(2, 30, 3): 
  # 2-30, 2+3=5, 5+3=8
  print(i)
  

# using else 
for x in range(7):
  print
else:
  print("Finally finished!")



