# Exception handling

# what is exception handling?
# to prevent the program from terminating due to errors

# what is exception?
# Exception is an error that happens during the execution of a program

# what is try in exception handling?
# lets you to check a block of code for errors

# what is except in exception handling?
# raises an exception if there is any error in try block

# what are the type of exception in exception handling?

# _____________________________________________________________________________________________________________________________

# syntax
#
# try:
#     # code to be executed
# except:
#     # code to be executed when error occurs

# errors are classified into two types
# logic errors - errors created by the programmer (eg:syntax error, indentation, name error etc)
# runtime errors - errors that occur during runtime (eg: value error, file not found, index error, zerodivision)

#zero division error

# try:
#     a = int(input("Enter the first number"))
#     b = int(input("Enter the second number"))
#     c = a / b
#     print(c)
# except:
#     print("The number cannot divide by zero")


# try:
#     num = int(input('enter the number'))
#     print(num)
# except:
#     print("value error")

# try:
#     a = int(input("Enter the first number"))
#     b = int(input("Enter the second number"))
#     c = a / b
#     print(c)
#
# except ZeroDivisionError:
#     print("The number cannot divide by zero")
#
# except ValueError:
#     print("Enter a valid data")

# try:
#     b = int(input("Enter b"))
#     a = int(input("Enter a"))
#     c = int(input("Enter c"))
#     d = (b ** 2 - 4 * a * c)** 1 / 2
#     root1 = (-b + d) / 2 * a
#     root2 = (-b - d) / 2 * a
#     print(root1, root2)
#
# except:
#     print("value of a cannot be zero")


# exception with arguments

# in except block arguments are being used to gain additional information about the error encountered

# try:
#     a = int(input("Enter the first number"))
#     b = int(input("Enter the second number"))
#     c = a / b
#     print(a)
#
# except ZeroDivisionError as e:
#     print(e)
#
# except ValueError as v:
#     print(v)
#
# finally:
#     print("Executed sucessfully")


# else block in exception handling

# order
# try
# except
# else
# finally

# exception handing raise keyword?

->it is used to raise exception or errors
->it raises an error and stops the control flow of the program






















































