# while (condition):
#     #body of while loop

#write a program to print first 10 natural numbers using while

# i = 1
# while i <= 10:
#     print(i)
#     i += 1

#write a program to print first 10 even numbers using while loop

# i = 1
# while i <= 20:
#     if i % 2 == 0:
#         print(i)
#     i += 1

#1.write a program to print first 20 natural number by skipping the multiple of 3

# i = 1
# while i < 21:
#     if i % 3 != 0:
#         print(i)
#     i += 1

#2.write a program to print reverse of 10 to 0

# i = 10
# while i >= 0:
#     print(i)
#     i -= 1

#3.write a program to print the series 10,20,30,40,50

# i = 10
# while i < 51:
#     print(i)
#     i += 10


#4.write series in reverse pattern 500,400,300...

# i = 500
# while i >= 0:
#     print(i)
#     i -= 100

#5.write a program to find the sum of odd numbers and even numbers fall in the range(1,20)

# i = 1
# even = 0
# odd = 0
# while i <= 20:
#     if i % 2 == 0:
#         even += i
#     else:
#         odd += i
#     i += 1
# print("the sum of odd numbers is:", odd)
# print("The sum of even numbers is:", even)



#6.find factorial of a number input by the user using while loop

# num = int(input("Enter the number"))
# fact = 1
# i = 1
# while i <= num:
#     fact *= i
#     i += 1
# print("The factorial of the number is:", fact)

#7.write a program to find the count of numbers which are the multiple of 11 fall in the range(1,100)

# i = 1
# count = 0
# while i <= 100:
#     if i % 11 == 0:
#         count += 1
#     i += 1
# print("The count is:", count)

#here continue skips the conditions and break the loop and jump to the next loop

#8.write a program to enter numbers till the user input 0 at the end it should display the count of even and odd numbers
#entered by the user

# i = 1
# odd = 0
# even = 0
# while i != 0:
#     i = int(input("Enter the number"))
#     if i % 2 == 0 and i != 0:
#         even += 1
#     elif i % 2 != 0:
#         odd += 1
#
# print("The count of even numbers is:", even)
# print("The count of odd numbers is:", odd)

#write a program to enter numbers till the user input 0 or negative value and at the end it should display the sum of
#even numbers and odd numbers

# even = 0
# odd = 0
# i = 1
# while i > 0:
#     i = int(input("Enter the number"))
#     if i % 2 == 0:
#         even += i
#     else:
#         odd += i
#
# print("The sum of even numbers is :", even)
# print("The sum of odd numbers is:", odd)

#write a program to find the sum of digits of a number input by the user

# num = abs(int(input("Enter the number")))
# Sum = 0
# while num != 0:
#     rem = num % 10  #used to get the last digit of number
#     Sum += rem
#     num //= 10
#
# print("The sum of digit of numbers is:", Sum)

#to convert a negative value to absolute value we use abs()

#write a program to find the product of digit of a number input by the user

# num = int(input("Enter the number"))
# product = 1
# while num != 0:
#     rem = num % 10
#     product *= rem
#     num //= 10
#
# print("The product of the digits of number is:", product)

#write a program to find the reverse of a number

# num = int(input("Enter the number"))
# rev = 0
# while num != 0:
#     rem = num % 10
#     rev = rev * 10 + rem
#     num //= 10
#
# print("The reverse of the number is", rev)

#write a program to check a number input by the user is palindrome or not

# num = int(input("Enter the number"))
# a = num
# rev = 0
# while num != 0:
#     rem = num % 10
#     rev = rev * 10 + rem
#     num //= 10
#
#
# if a == rev:
#     print("the number is a palindrome")
# else:
#     print("the number is not a palindrome")

#write a program to check a number is amstrong or not
#1634 is armstrong n=4, 1^4+6^4+3^4+4^4=1634

# num = int(input("Enter the number"))
# copy = num
# n = len(str(num))
# arm = 0
# while num != 0:
#     rem = num % 10
#     arm += rem ** n
#     num //= 10
#
# if arm == copy:
#     print("The number is armstrong")
# else:
#     print("The number is not armstrong")































