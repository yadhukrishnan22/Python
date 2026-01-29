# write a program to count words in a string
# input hello world

# def count_word(str):
#     count = 0
#     for i in str:
#         if i == " ":
#             count += 1
#     return count+1
#
# s = input("Enter the string")
# print(count_word(s))

# write a program to find the amstrong numbers in an interval

# def armstrong_interval(a, b):
#     li = []
#     for i in range(a, b):
#         length = len(str(i))
#         arm = 0
#         num = i
#         while i != 0:
#             rem = i % 10
#             arm += rem ** length
#             i = i // 10
#         if arm == num:
#             li.append(num)
#
#     return li
#
#
# print(armstrong_interval(0, 2000))

#check a number is harshad number or not

# def harshad(num):
#     temp = num
#     sum = 0
#     while num != 0:
#         rem = num % 10
#         sum += rem
#         num //= 10
#
#     if temp % sum == 0:
#         return "The number is harshad number"
#     else:
#         return "The number is not harshad number"
#
#
#
# print(harshad(18))

# checks a number is diserium or not


# def desarium(num):
#     des = 0
#     length = len(str(num))
#     temp = num
#     while num != 0:
#         rem = num % 10
#         des += rem ** length
#         length -= 1
#         num //= 10
#
#     if des == temp:
#         return "desarium number"
#     else:
#         return "not desarium number"
#
#
# print(desarium(89))


# find duplicate elements in a list passing into a function
# li = [1, 2, 3, 3, 2, 1]
# li1 = []
# li2 = []
# for i in li:
#     if i not in li1:
#         li1.append(i)
#     else:
#         li2.append(i)
# print(li2)

# find the highest common factor of two numbers

# a = int(input("Enter the first number"))
# b = int(input("Enter the second number"))
#
# hcf = 0
#
# if a > b:
#     smallest = b
# else:
#     smallest = a
#
# for i in range(1, smallest+1):
#     if a % i == 0 and b % i == 0:
#         hcf = i
# print("The highest common factor of the numbers is", hcf)


#find the lcm of two numbers

# a = int(input("Enter the first number"))
# b = int(input("Enter the second number"))
#
# if a > b:
#     greater = a
# else:
#     greater = b
#
# while(True):
#

# number = int(input("Enter the number"))
# li = [2, 8, 16]
# n = number

# for i in li:
#     temp = number
#     rem = 0
#     q = i
#     binary = ''
#     while (q >= i):
#         q = number // i
#         rem = number % i
#         binary += str(rem)
#         number = q
#         if q < i:
#             binary += str(q)
#     number = temp
#
#
#     print(binary[::-1], end=' ')

# for j in range(0, n + 1):
#     number = j
#     for i in li:
#         temp = number
#         rem = 0
#         q = i
#         binary = ''
#
#         if j < i:
#             binary = str(j)
#             print(binary, end='      ')
#
#         else:
#             while (q >= i):
#                 q = number // i
#                 rem = number % i
#                 binary += str(rem)
#                 number = q
#                 if q < i:
#                     binary += str(q)
#             number = temp
#
#
#         print(binary[::-1], end='     ')
#
#     print()































