#reduce
#it takes a sequence of elements it returns only one value after reducing the list
#reduce function that belonging to function tool package
#from functools import reduce

from functools import reduce
#
# # x = reduce(lambda argument:expresion, li)
#
# #write a program to find the sum of elements in the given list using lambda reduce
#
# li = [1, 2, 3]
# x = reduce(lambda a, b: a + b, li)
# print(x)

# Q1. li = [100, 50, 200, 10]
# find the min value and maximum value
li = [100, 50, 200, 10]
x = reduce(lambda a,b:a if a < b else b, li )
print(x)