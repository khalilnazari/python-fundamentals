# Truthy values 
is_true = True 
is_true = 10 > 2
is_true = 100 == 100
is_true = bool([1, 2])
is_true = bool("a string")
is_true = bool(1)
is_true = bool(1200)

print(is_true)


# falsy values 
is_false = False 
is_false = 10 == 2
is_false = 100 > 100
is_false = bool(False)
is_false = bool(None)
is_false = bool(0)
is_false = bool("")
is_false = bool(())
is_false = bool([])
is_false = bool({})

print(is_false)
