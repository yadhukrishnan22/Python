# function with arguments or parameters

# arguments are values that are passed into a function during a function call

# ######################################position arguments#########################################
# They are values passing into a function based on position
# def sum(a, b):
#     print(a + b)
#
# sum(1, 4)


# write a program to create a function circle and pass radious as argument and find area?

# def circle(r):
#     area = 3.14 * r**2
#     print(area)
#
#
# circle()

# create a function multiplication with a single positional argument and generate multiplication table of the number
# def multi(a):
#     for i in range(1, 11):
#         print(a, "*", i, "=", a * i)
#
#
# multi(5)


# find the factorial of a number passing into a function
#
# def fact(num):
#     f = 1
#     for i in range(1, num+1):
#         f *= i
#     print(f)
#
# fact(5)


# find the largest of three numbers passing into a function
#
# def largest(a, b, c):
#     if a > b and a > c:
#         print(a, " is the largest")
#     elif b > c:
#         print(b, "is the largest")
#     else:
#         print(c, "is the largest")
#
#
# largest(5, 1, 8)


# find reverse of a string passing into a function
# def rev(abc):
#     reverse = ''
#     for i in abc:
#         reverse = i + reverse
#     print(reverse)
#
#
# rev('hello')


# create a function to check a number is palindrome or not?
# def palindrome(num):
#     a = num
#     rev = 0
#     while num != 0:
#         rem = num % 10
#         rev = rev * 10 + rem
#         num //= 10
#     print(rev)
#
#     if rev == a:
#         print("The string is palindrome")
#     else:
#         print("The string is not palindrome")
#
# palindrome(343)


# remove wovels from a string passing into a function?

# def wovel(str):
#     wow = 'aeiou'
#     new = ''
#     for i in str:
#         if i not in wow:
#             new += i
#     print(new)
#
# wovel('hello')


# arbitrary arguments
# if you dont know how many arguments that are passed into a function add star before the argument
# values of arguments is stored as touple


def add(*num):
    a = 0
    for i in num:
        a += i
    print(a)

add(1, 2)


# create a function product with arbitrary arguments?

# def product(*num):
#     pro = 1
#     for i in num:
#         pro *= i
#     print(pro)
#
# product(1, 2, 3)


# create a function min_value?

# def mini(*num):
#     smallest = num[0]
#     for i in num:
#         if i < smallest:
#             smallest = i
#     print(smallest)
#
# mini(7, 4)


# max value
# def maxi(*num):
#     maximum = num[0]
#     for i in num:
#         if i > maximum:
#             maximum = i
#     print(maximum)
#
# maxi(4, 9, 2)

# rev str
# def rev(*str):
#     for i in str:
#         print(i[::-1])
#
# rev('hello', 'hai')


# def reverse(*str):
#     for i in str:
#         rev = ''
#         for j in i:
#             rev = j + rev
#         print(rev)
#
#
# reverse('halfi', 'hello')

# ##################################--default arguments--#####################################################
# are values that will be used if no arguments pass into function during function call

# def add(a, b, c=0):
#     print(a + b + c)
#
#
# add(1, 2)
# add(3, 5, 6)


# create a function  largest using default arguments method
# def largest(a, b=0, c=0):
#     if a > b and a > c:
#         print(a, "is the largest")
#     elif b > c:
#         print(b, "is the largest")
#     else:
#         print(c, "is the largest")
#
# largest(1, 2, 3)
# largest(1, 2)
# largest(3)
# largest(2)


# keyword arguments
# are values that are passed into a function are identifiable by specific parameter names
# def name(fname, lname, mname):
#     print("first name:", fname, "middlename:", mname, "lastname:", lname)
#
#
# name(fname='allen', lname='raj', mname='k')

















# arbitrary keyword arguments


