# variable = lambda arguments: expression
# x = lambda a, b:a + b
# print(x(1,3))

# find the square root of a number passing into a lambda function
# x = lambda a:(a)**0.5
# print(x(25))

# find cube of a number passing into a lambda function
# x = lambda a:a*a*a
# print(x(3))

# find the area of a circle
# x = lambda r:r * 3.14 * r
# print(x(5))

# find the area of a triangle
# x = lambda b, h: 1/2 * b * h
# print(x(3, 5))


# lambda conditional statement

# find the largest of two numbers using lambda

# x = lambda a, b: a if a > b else b
# print(x(2,3))

#using lambda find a numbers is odd or even ?
# x = lambda a:"%d is even"%a if a % 2 == 0 else "The %d is odd"%a
# print(x(3))

#find absolute value of a number using lambda function?
# x = lambda a: a if a >= 0 else a * -1
# print(x(-2))

#check a character passing into lambda is vowel or not?
# x = lambda a:"The character is a vowel" if a in 'aeiouAEIOU' else "The character is not a vowel"
# print(x('x'))

#convert a positive data to negative and negative to positive
# x = lambda a: a * -1 if a >= 0 else a * -1
# print(x(5))

#largest of 3 numbers
# x = lambda a,b,c:a if a > b and a > c else(b if b > c else c)
# print(x(4, 6, 1))

# check a number passing into lambda function is positive negative or zero
# x = lambda a:"positive" if a > 0 else("negative" if a < 0 else "zero")
# print(x(0))


# write a program to find the smallest value of 4 numbers passing into lambda
# x = lambda a, b, c, d: a if a < b and a < c and a < d else(b if b < c and b < d else (c if c < d else d))
# print(x(7, 2, 4, 1))

#filter
# filter that takes a sequence of arguments this will filter out all the elements in a sequence
# filter does not need looping
# x = list(filter(lambda argument: expression , li)








