# filter
# filter that takes a sequence of arguments this will filter out all the elements in a sequence
# filter does not need looping
# x = list(filter(lambda argument: expression , li)

#write a program to filter out even numbers from the given list
# li = [1, 2, 3, 4, 5, 6, 7, 8, 9, 10]
# x = list(filter(lambda i:i % 2 == 0, li))
# print(x)

# filter out alphabets from above list
# li = ['a', 'b', 1, 2]
# x = list(filter(lambda i:str(i).isalpha(), li))
# print(x)

#filter out vowels
# li = ['a', 'b', 'e', 'f']
# x = list(filter(lambda i:i in "aeiouAEIOU", li))
# print(x)


#filter out vowels that are divisible by 2 and not divisible by 3
# li = [1, 2, 3, 4, 5, 6, 7]
# x = list(filter(lambda i:i % 2 == 0 and i % 3 != 0, li))
# print(x)

#map
#it is an inbuilt function that allows to process and transform data in an iterable without using a for loop
#the expression that we used in map is applied to every elements
# variable = list(map(lambda argument:expression, li))
