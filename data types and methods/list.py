# li = ['yadu', 'abc', 123, 12.5]

# print(li)
# print(type(li))

#append
# print(li)
# li.append("abe")
# print(li)

# insert  #to insert element at a particular index postition
# li.insert(1, "abe")
# print(li)

# extend  #to add another list to a list
# li2 = [1, 2, 3]
# li.extend(li2)
# print(li)

# pop     #remove last element and remove element from a particular position
# li.pop()
# print(li)
# li.pop(1)
# print(li)

# remove   #delete element using element name
# li.remove('yadu')
# print(li)

# reverse
# li.reverse()
# print(li)

# count   #count the number to occurence of a particular element
# print(li.count('yadu'))

# sort
# name = ['c', 'b', 'a']
# name.sort()
# print(name)
# name.sort(reverse=True)
# print(name)

# slicing
# print(li[::-1])

#list iteration

# for i in li:
#     print(i, end='')

# find the length of list without using len function
# count = 0
# for i in range(len(li)):
#     count += 1
# print(count)

# find the sum of elements in the given list ?
# li1 = [100, 200, 300, 400]
# sum = 0
# for i in li1:
#     sum += i
# print("The sum of elements in the list is", sum)

#write a program to find the count of numbers and alphabets in the given list?
# a, b, 1, 2, c, d, 3, 4
# li2 = ['a', 'b', 1, 2, 'c', 'd', 3, 4]
# alpha = 0
# num = 0
# for i in li2:
#     if str(i).isalpha():
#         alpha += 1
#     else:
#         num += 1
# print(alpha)
# print(num)


# li = []
# num = int(input("Enter the number of elements in the list"))
#
# for i in range(num):
#     element = input("Enter the element")
#     if element.isdigit():
#         li.append(int(element))
#     elif element.isalpha():
#         li.append(element)
#     elif isinstance(float(element), float):
#         li.append(float(element))
# print(li)

#isinstance used to check if the element is float

#write a program to find the largest and smallest element in the given list
# li = [5, 1, 3, 2, 4]
#
# li.sort()
#
# print("The smallest", li[0])
# li.sort(reverse=True)
# print("the largest", li[0])


# write a program to remove duplicate elements in the given list?
# li = ['a', 'b', 'a', 'b', 'c']
# li2 = []
# for i in li:
#     if i not in li2:
#         li2.append(i)
# print(li2)


#2 write a program to print words and their length
names = ['akhil', 'arun', 'akshay']
# for i in names:
#     print(i, ":", len(i))


#3 find the largest string from names
# largest = ''
# for i in names:
#     if len(i) > len(largest):
#         largest = i
# print(largest)

#find the largest without using builtin function
li = [5, 1, 3, 4, 6]
# value = li[0]
# for i in li:
#     if i > value:
#         value = i
#
# print(value)

# touple programs



































































































