#Abstraction
# it is one of the fundamental concept in oops that involves reducing complexity by focusing on the esssentials of an object
# or ignoring irrelevant detail

# from abc import ABC
# what is abc in abstraction?
# abstract base class
# this package provides the infrastructure for defining abstract base class

# module ABC
# it is a module called abstract base class that offers the nessesary tools for crafting an abstract base class

# decorator
# in python a decorator is a design pattern that allows you to modify the behaviour of a function or a class. they are typically
# used to add functionality to your functions without modifying their actual code
# @abstrct method

# __________________________________________________________________________________________________________________________________
# abstraction program

from abc import ABC, abstractmethod

# pass keyword?
# in python the pass keyword is a null operation, it is a place holder that do nothing then execute these are mainly used
# when u need to create empty classes or empty function

#rule 1- should inherit ABC

#rule 2 abstraction - body of abstract functions are empty

#rule 3 - cannot object for ABC class

#rule 4 - should declare abstractmethod above the function


# 1-c f
# 2-c t
# 4-b t
# 5-b t
# 6-a f
# 7-d t
# 3-a t
# 9-d t
# 10-b t

# class Vehicle(ABC):
#     @abstractmethod
#     def wheel(self):
#         pass
#     @abstractmethod
#     def mirror(self):
#         pass
#
# class Car(Vehicle):
#     def airbag(self):
#         print("Car has airbag")
#
#     def wheel(self):
#         print("Car has wheel")
#
#     def mirror(self):
#         print("Car has mirror")
#
# class Bike(Vehicle):
#
#     def stand(self):
#         print("Bike has stand")
#
#     def wheel(self):
#         print("Bike has wheel")
#
#     def mirror(self):
#         print("bike has mirror")
#
# obj = Car()
# obj.airbag()
# obj.wheel()
# obj.mirror()
# print()
# o2 = Bike()
# o2.stand()
# o2.mirror()
# o2.wheel()

# create an abstraction base class payment with abstract method pay

class Payment(ABC):
    @abstractmethod
    def pay(self, amount):
        pass

# create class credit card payment
# constructer, card number, holder, cvv, expiry and display
# pay - processing credit card payment of amount

# paypal
# constructor - email and password
# pay function - processing paypal payment of amount
# details


#credit card object and paypal object


class Creditcard(Payment):
    def __init__(self, card_number, card_holder, cvv, expiry):
        self.card_number = card_number
        self.holder = card_holder
        self.cvv = cvv
        self.expiry = expiry

    def pay(self, amount):
        print("Processing credit card payment of:", amount)

    def display_credit(self):
        print("Card holder:", self.holder)
        print("Card number:", self.card_number)
        print("CVV:", self.cvv)
        print("expiry:", self.expiry)


class Paypal(Payment):
    def __init__(self, email, password):
        self.email = email
        self.password = password

    def display(self):
        print("Email:", self.email)
        print("Password", self.password)

    def pay(self, amount):
        print("Processing paypal payment of:", amount)


obj = Creditcard('7474 8484 8484 8484', 'YADU', '555', '24 - june')
obj.pay(500)
obj.display_credit()
print()
obj2 = Paypal('yadu@gmail.com', 'fsfsf')
obj2.display()
obj2.pay(100)


























