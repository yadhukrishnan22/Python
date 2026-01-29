#map
#it is an inbuilt function that allows to process and transform data in an iterable without using a for loop
#the expression that we used in map is applied to every elements
# variable = list(map(lambda argument:expression, li))

# li = [1, 2, 3]
#find the square of each element in the list using map

# x = list(map(lambda i:i*i, li))
# print(x)

#find the reverse of each string in a given list using lambda
# str = ['hello', 'hai', 'welcome']
# x = list(map(lambda i:i[::-1], str))
# print(x)

#mapping two list
# li1 = [1, 3, 4, 5]
# li2 = [7, 9, 6, 8]
# x = list(map(lambda x1, x2:x1 + x2, li1,li2))
# print(x)

#reduce
#it takes a sequence of elements it returns only one value after reducing the list
#reduce function that belonging to function tool package
#from functools import reduce