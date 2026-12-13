# Python is an object oriented programming language.
# Almost everything in Python is an object, with its properties and methods.
# A Class is like an object constructor, or a "blueprint" for creating objects.


# create class
class MyClass:
    x = 100


# create object
p1 = MyClass()

# delete object
# del p1

# print(p1.x) # NameError: name 'p1' is not defined


# create multiple objects
p1 = MyClass()
p2 = MyClass()
p3 = MyClass()

# print(p1.x)
# print(p2.x)
# print(p3.x)

# class definitions cannot be empty, but if you for some reason have a class definition with no content, put in the pass statement to avoid getting an error.
# class Person:
#   pass


class Person:
    def __init__(self, name, age=20):
        self.name = name
        self.age = age

    def greet(self):
        print(f"Hello, my name is {self.name}, {self.age} years old")


# p2 = Person("kahlil")
# p2.greet()


# without __init__
class Person:
    def greet(self):
        print(self.name, self.age)


p = Person()
p.name = "khaliil2"
p.age = 120
# p.greet()
# print(p.age, p.name)


class Person:
    def __init__(self, name, age, city, country):
        self.name = name
        self.age = age
        self.city = city
        self.country = country


p1 = Person("Linus", 30, "Oslo", "Norway")

# print(p1.name)
# print(p1.age)
# print(p1.city)
# print(p1.country)


# ================= self parameter =================
# The self parameter is a reference to the current instance of the class.
class Person:
    def __init__(self, name):
        self.name = name

    def printname(self, age):
        print(self.name, age)


p1 = Person("Tobias")
p2 = Person("Linus")

# p1.printname(12)
# p2.printname(120)


# all methods with self
class Person:
    def __init__(self, name):
        self.name = name

    def greet(self):
        return "Hello, " + self.name

    def welcome(self):
        message = self.greet()
        print(message + "! Welcome to our website.")


# p1 = Person("Tobias")
# p1.welcome()


# =================== Class Properties ===================
# Properties are variables that belong to a class. They store data for each object created from the class.
class Person:
    def __init__(self, name, age):
        self.name = name
        self.age = age


p1 = Person("Tobias", 25)
# print(p1.age)

# modify property
p1.age = 26

# delete property
# del p1.age
# print(p1.age)


# class properties vs object properties
class Person:
    species = "Human"  # Class property

    def __init__(self, name):
        self.name = name  # Instance/Object property

    def greet():
        greetStr = "hello"  # object properties


p1 = Person("Emil")
p2 = Person("Tobias")

# modify class properties
p1.species = "Animals"
# add new class properties
p1.subClass = "Fishies"


# =================== Class Methods ===================
# method access class property
class Fruits:
    name = "apple"

    # init method
    def __init__(self, name=""):
        self.name = name if name != "" else self.name

    # custom method that print only
    def getName(self):
        print(f"this is default fruit: {self.name}")

    # custom method that add
    def add(self, name, count):
        pass

    # trigger when class instance is called
    def __str__(self):
        return f"This is {self.name}"


f = Fruits()

# delete a method
# del f.__str__ # AttributeError: 'Fruits' object has no attribute '__str__'

# f.getName()
# print(f)


# ====================== Magic Methods ========================
class Person:
    def __init__(self, name, age):
        self.name = name
        self.age = age

    def __str__(self):
        return f"Person: {self.name}"

    def __repr__(self):  # fallback for __str__
        return f"Person {self.name}, {self.age}"

    def __eq__(self, other):
        return self.name == other.name and self.age == other.age

    def __add__(self, other):
        return self.age + other.age

    def __len__(self):
        return len(self.name)

    def __lt__(self, other):
        return self.age > other.age


p1 = Person("kahlil", 25)
p2 = Person("kahlil", 23)
# print(p1) # trigger __str__ or __repr__ as fallback
# print(p1 == p2) # trigger __eq__
# print(p1+p2)
# print(len(p1)) # trigger __len__
# print(p1 < p2) # trigger __lt__


# ====================== Inheritance ========================
# Inheritance allows us to define a class that inherits all the methods and properties from another class.
# Parent class is the class being inherited from, also called base class.
# Child class is the class that inherits from another class, also called derived class.
class Person:
    def __init__(self, fname, lname):
        self.firstname = fname
        self.lastname = lname

    def printname(self):
        print(self.firstname, self.lastname)


# x = Person("John", "Doe")
# x.printname()


class Student(Person):
    def __init__(self, fname, lname, year):
        # Person.__init__(self, fname, lname)
        super().__init__(fname, lname)
        self.graduationyear = year

    def welcome(self):
        print(
            "Welcome",
            self.firstname,
            self.lastname,
            "to the class of",
            self.graduationyear,
        )


# s = Student("Mike", "John")
# s.printname()
# s = Student("Mike", "John", 2020)
# s.welcome()


# ====================== Polymorphism ==========================
# Polymorphism is often used in Class methods, where we can have multiple classes with the same method name.
# ref: https://www.w3schools.com/python/python_polymorphism.asp


class Car:
    def __init__(self, brand, model):
        self.brand = brand
        self.model = model

    def move(self):
        print("Drive")


class Boat:
    def __init__(self, brand, model):
        self.brand = brand
        self.model = model

    def move(self):
        print("Sail")


class Plane:
    def __init__(self, brand, model):
        self.brand = brand
        self.model = model

    def move(self):
        print("fly")


# as you can see in the above three class, we've repeated brand, model, __init__ and move methods.
# Using polymophism, we can simplify it.
class Vechicle:
    def __init__(self, brand, model):
        self.brand = brand
        self.model = model

    def move(self):
        print("Movie")


class Car(Vechicle):
    pass


class Boat(Vechicle):
    def move(self):
        print("sail")


class Plane(Vechicle):
    def move(self):
        print("fly")


c = Car("ford", "Mustang")
b = Boat("Ibiza", "Touring 30")
p = Plane("Boeing", "404")

# for x in (c, b, p):
#   print(x.brand, x.model, x.move())


# ================= Encapsulation ====================
# Encapsulation is about protecting data inside a class.
class Person:
    def __init__(self, name, age, salary):
        self.name = name
        self.__age = age  # private propertiy
        self._salary = salary  # protected property

    # exponse private properity
    def getAge(self):
        return self.__age

    # set value to private property
    def setAge(self, age):
        self.__age = age


p1 = Person("Khalil", 23, 200000)
print(p1.name)
# print(p1.__age) ## no access : AttributeError: 'Person' object has no attribute '__age'

# p1.setAge(30)
# print(p1.getAge()) # print age
print(p1._salary)  # Can access, but shouldn't


# Check instance of Class
class Person:
    name = "khalil"


p = Person()
print(isinstance(p, Person))
