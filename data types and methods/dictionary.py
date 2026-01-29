# dictionary = {key:value, key:value, key:value}

person = {'name':'yadu', 'age':26, 'phone':8301956975}

# print(person)
# print(type(person))
# print(person.keys())
# print(person.values())
# print(person.items())

#get - to acess values using key

# print(person.get('name'))
# print(person.get('age'))
# print(person.get('phone'))

#len

# print(len(person))

#update #new key value pair

# person.update({'email':'yadukrishnan@gmail.com'})
# print(person)

########  dictionary is unindexed

# update an existing key value pair
# person.update({'phone':9446985975})
# print(person)

#without using update function

# person['name'] = 'murali'
# person['job'] = 'trainer'
# print(person)

#pop() - remove key value pair from the dictionary
# person.pop('age')
# print(person)

#popitem - deletes the last key value pair from the dictionary

# person.popitem()
# print(person)

# person['fullname'] = person.pop('name') #key name changing
# print(person)

#dictionary iteration

# for i in person.values():
#     print(i)
#
# for i in person:
#     print(i)

# for i,j in person.items():
#     print(i, j)

#write a program to create a dictionary using userinput
# di = {}
# n = int(input("Enter the number of pairs"))
#
# for i in range(n):
#     key = input("Enter the key")
#     value = input("Enter the value")
#     if value.isdigit():
#         di.update({key: int(value)})
#     elif value.isalpha():
#         di.update({key: value})
#     elif isinstance(float(value), float):
#         di.update({key: float(value)})
#
# print(di)


#create a dictionary of items input by the user

# n = int(input("Enter the number of pairs"))
# di = {}
#
# for i in range(n):
#     element = input("Enter the element:")
#     di.update({element:len(element)})
#
# print(di)

#create a dictionary input by the user

# n = int(input("Enter the number of pairs"))
# di = {}
# for i in range(n):
#     key = int(input("Enter the element"))
#     if key % 2 == 0:
#         di.update({key: "even"})
#     else:
#         di.update({key: "odd"})
#
# print(di)

#task?????????????????????????????????????????????????

name = {'b': 2, 'a': 1, 'd': 4, 'c': 3}
# li = list(name.items())
# li.sort()
# name = dict(li)
# print(name)
#
#method 2
# d = {}
# li = list(name)
# li.sort()
# for i in li:
#     d.update({i: name.get(i)})
# print(d)
#method 3
# d = dict(sorted(name.items()))
# print(d)















































