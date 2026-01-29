# Polymorphism

# polymorphism means same function name being used for different types

# example
# print function
# len fucntion

# function overloading - same function name diffent function parameters or arguments
# example - we have a function add
# class Maths:
#     def add(self, a, b):
#         print(a + b)
#
#     def add(self, a, b, c):
#         print(a + b + c)
#
# obj = Maths()
# obj.add(1, 2)
# obj.add(2, 4, 5)
#in python we cannot achieve method overloading directly but we can implement a method multiple dispactch to achieve
# overloading
# multiple dispatch
# install multiple dispatch package - pip install multipledispatch

from multipledispatch import dispatch

# class Maths:
#     @dispatch(int, int)
#     def add(self, a, b):
#         print(a + b)
#
#     @dispatch(int, int, int)
#     def add(self, a, b, c):
#         print(a + b + c)
#
#
# obj = Maths()
# obj.add(1, 2)
# obj.add(2, 4, 5)

#create an overloading function len then call and pass a string , touple, list,

# class Length:
#     @dispatch(str)
#     def length(self, str):
#         count = 0
#         for i in str:
#             count += 1
#         print(count)
#
#     @dispatch(list)
#     def length(self, l1):
#         print(len(l1))
#
#     @dispatch(tuple)
#     def length(self, t1):
#         print(len(t1))
#
#     @dispatch(set)
#     def length(self, s1):
#         print(len(s1))
#
# obj = Length()
# obj.length('hello')
# obj.length([1,2,3])
# obj.length((1, 2, 3, 4))
# obj.length({7,2})





# function overriding - same name with same arguments
# it is used to change the behaviour of existing methods, and
# there is not need for at least two classes for method overriding
# in method overriding, inheritance always required as it is
# done between parent class (superclass) and child class (base class)


# class Maths:
#     def calculate(self, a, b):
#         print(a + b)
#
# class Maths2(Maths):
#     def calculate(self, a, b):
#         print(a * b)
#
#
# obj = Maths2()
# obj.calculate(6, 2)

# here Maths2 calculate override the Maths calculate method

# create a vehicle class with two derived classes car and bike
# vehicle - brand, model
# car - no of doors
# bike - seating capacity

# class Vehicle:
#     def __init__(self, brand, model):
#         self.brand = brand
#         self.model = model
#
#     def display_details(self):
#         print("Brand name:", self.brand)
#         print("Model name:", self.model)
#
# class Car(Vehicle):
#
#     def __init__(self,brand, model, no_of_doors):
#         super().__init__(brand, model)
#         self.door = no_of_doors
#
#     def display_details(self):
#         print("Brand name", self.brand)
#         print("Model name", self.model)
#         print("No of doors:", self.door)
#
# class Bike(Vehicle):
#
#     def __init__(self,brand, model, seating_capacity):
#         super().__init__(brand, model)
#         self.seating = seating_capacity
#
#     def display_details(self):
#         print("Brand name:", self.brand)
#         print("Model name:", self.model)
#         print("Seating capacity:", self.seating)
#
# obj = Car('Maruthi', 'Brezza', 5)
# obj.display_details()
# print()
# obj2 = Bike('Royal Enfield', 'Hunter', 2)
# obj2.display_details()



























































