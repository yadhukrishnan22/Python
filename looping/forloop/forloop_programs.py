# for i in range(100):
#     print("Hello")

#to print your name as per the limit input by the user

# n = int(input("Enter the limit"))
# name = input("Enter your name")
# for i in range(n):
#     print(name)

# for i in range(5):
#     print(i)

#write a program to print natural numbers in the limit input by the user

#method 1

# n = int(input("Enter the limit"))
# for i in range(n):
#     print(i+1)

#method 2

# n = int(input("Enter the limit"))
# for i in range(1, n+1):
#     print(i)


#write a program to print even numbers for in the range 1,21

# for i in range(1, 21):
#     if(i % 2 == 0):
#         print(i)

#write a program to print odd numbers for in the range 100,500

# for i in range(100, 500):
#     if i % 2 == 1:
#         print(i)


#write a program to print first ten even numbers

# for i in range(1, 21):
#     if i % 2 == 0:
#         print(i)

#write a program to print numbers divisible by 7 falling in the range 1,100

# for i in range(1, 100):
#     if i % 7 == 0:
#         print(i)

#write a program to print numbers that are divisible by 2 but not by 11 in the range of 50,100

# for i in range(50, 100):
#     if(i % 2 == 0) and (i % 11 != 0):
#         print(i)

#generate multiplication table of a number input by the user

# n = int(input("Enter the number"))
#
# for i in range(1, 11):
#     mul = n * i
#     print(n, "*", i, "=", mul)

#write a program to find the sum of first 10 natural numbers
# sum = 0
# for i in range(1, 11):
#     sum += i
# print(sum)

#write a program to find the product of first 5 natural numbers

# mul = 1
# for i in range(1, 6):
#     mul *= i
# print(mul)

#write a program to count the total number of even values fall in range(100,150)

count = 0
for i in range(100, 150):
    if i % 2 == 0:
        count += 1

print(count)































































