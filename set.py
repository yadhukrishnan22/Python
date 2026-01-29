#unordered collection of data
#unindexed
#duplication not allowed
#denoted by curly bracket

s = {'a', 'b', 'c'}
# print(s)
# print(type(s))

#set is used to convert to set

#add - to add new element to set
# s.add('d')
# print(s)

#usig set method remove remove duplication of the given set

# li = ['a', 'b', 'a', 'b', 'c']
# s = set(li)
# li = list(s)
# li.sort()
# print(li)

#create a set of data input by user
# s = set()
# n = int(input("enter the number of elements"))
# for i in range(n):
#     num = input("Enter the element")
#     s.add(num)
# print(s)

#pop() - removes last element
# li.pop()
# print(li)

#remove() - removes a particular element
# li.remove('a')
# print(li)

#discard() - discard is used if an element is not present in the set it doesnt raises an error but remove function will raise an error if the element is not found

#update() - used to add a set of elements
# s.update({'f', 'g', 2})
# print(s)
# s.update(['y', 'x'])
# print(s)

#intersection_update() - It is used to take common elements from the given sets
x = {'a', 'b', 'c'}
y = {'a', 'd', 'e'}
# x.intersection_update(y)
# print(x)

#symetric_difference_update()
# x.symmetric_difference_update(y)
# print(x)

#union
# a = {'a', 'b', 'c'}
# b = {'d', 'e', 'c', 'f'}
# c = a.union(b)
# print(c)

#python functions

#what is python function?
#block of code to do a particular task

#what are buildin function and user defined funtion?
#user defined functions are block of code that is written by the user and have a particular purpose

#syntax of function in python?
#def function name:
  #//function body

#what is global and local variable in function
#global variable - a variable that is declared outside the funtion
#local variable - a variable that is declared inside the function and can be only accessed inside the function










