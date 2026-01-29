#len
word = "hello world!"
# print(len(word))                 #returns the length of string
#
# print(word.upper())
# print(word.lower())

# #title
# print(word.title())

# #capitalize
# print(word.capitalize())

# #swapcase
# print(word.swapcase())          #used to convert uppercase to lowercase and lowercase to uppercase

# #find
# print(word.find('o'))           #it returns the index position of an element, returns -1 if element is not found

#index
# print(word.index("x"))           #raises an exception if the element not found

#strip
# print(word.strip())                #it is used to remove white space from starting and ending of a string

# rstrip                          #used to remove space from right side of a string
# lstrip                          #used to remove space from left side of a string

#split
# print(word.split())

#replace
# print(word.replace('world', 'welcome'))

#checking methods

# isalnum()
# isalpha()
# isdigit()
# istitle()
# islower()
# isupper()

# word1 = input("Enter a string")
# print(word1.isalnum())
# print(word1.isalpha())
# print(word1.isdigit())
# print(word1.isupper())
# print(word1.islower())
# print(word1.istitle())

# for i in word:
#     print(i, end=' ')

#write a program to find the length of a string input by the user without using len function
# word2 = input("Enter the string")
# count = 0
# for i in word2:
#     count += 1
# print(count)


#write a program to remove whitespace from input without using inbuilt function

# str = input("Enter the string")
# for i in str:
#     if i != " ":
#         print(i, end='')

# method 2
# str1 = 0
# str = input("Enter the string")
# for i in str:
#     if i != " ":
#         str1 += i
# print(str1)

#write a program to reverse a string input by the user

# str = input("Enter the string")
# rev = " "
# for i in str:
#     rev = i + rev
#
# print(rev)


#check a string input by the string is palindrome or not

# str = input("Enter the string")
# rev = ''
# for i in str:
#     rev = i + rev
#
# if rev == str:
#     print("palindrome")
# else:
#     print("not palindrome")






# string slicing - its the method of accessing a part of sequence
#                - slicing is done using index position

# str = "hello world"
# print(str[0:5])
# print(str[2:])
# print(str[:4])
# print(str[:])
# print(str[::-1])

#reverse a string using index position

# str = input("Enter the string")
# rev = ''
# for i in range(len(str)-1, -1, -1):
#     rev += str[i]
# print(rev)


#write a program to remove duplicate elements from a string input by the user

# str = input("Enter the string")
# emp = ''
#
# for i in str:
#     if i not in emp:
#         emp += i
# print(emp)

#write a program to input a string from user and display only characters with even index values

# str = input("Enter the string")
# length = len(str)
# for i in range(1, length):
#     if i % 2 == 0:
#         print(str[i], end='')


# print(str[::2])












































































































