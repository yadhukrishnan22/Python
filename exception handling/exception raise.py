# exception handing raise keyword?

# ->it is used to raise exception or errors
# ->it raises an error and stops the control flow of the program

# exception raise

# try:
#     num = int(input("Enter the number"))
#     if (num == 1) and (num <= 10):
#         print("Success")
#
#     else:
#         raise Exception
# except Exception:
#     print("The number should be in range 1 and 10")

# take a name input from the user if the name only contains only alphabets print welcome else it should raise and error
# "plz input a valid name"
# try:
#     string = input("Enter the name:")
#     if string.isalpha():
#         print("Welcome")
#     else:
#         raise Exception
# except Exception:
#     print("Plz enter a valid name")

# user defined exception classes
# in python users can define custom exception by creating a new class
# this exception class has to be either directly or indirectly from the builtin exception class

# class NegativeError(Exception):
#     pass
#
# class ZeroError(Exception):
#     pass

#     try:
#     num = int(input("Enter the number"))
#     if num == 0:
#         raise ZeroError
#
#     elif num < 0:
#         raise NegativeError
#
#     else:
#         print("Sucess")
#
# except NegativeError:
#
#
#
#     print("negative error raised")
#
# except ZeroError:
#     print("Zero error raised")


# 21 and 50 :sucessfully registered
# too young exeption
# too old exception
class TooYoung(Exception):
    pass
class TooOld(Exception):
    pass



try:
    age = int(input("Enter the age:"))
    if age < 21:
        raise TooYoung
    elif age > 50:
        raise TooOld
    else:
        print("Registered")

except TooOld:
    print("Too old to Register")

except TooYoung:
    print("Too young to Register")










