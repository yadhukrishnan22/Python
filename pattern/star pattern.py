# *
# **
# ***

# for i in range(3):
#     for j in range(i+1):
#         print("*", end='')
#     print('\n')  #used to create a break after j loop

#end is an attribute that is used to print loops in a straight line

#square pattern

# for i in range(3):
#     for j in range(3):
#         print("*", end=' ')
#     print("")

#reverse right angle triangle

# for i in range(3):
#     for j in range(3, i, -1):
#         print("*", end=' ')
#     print("")

#
# for i in range(3):
#     for j in range(3-i):
#         print("*", end=' ')
#     print("")

# for i in range(4):
#     for j in range(i+1):
#         print("*", end=' ')
#     print('')  #used to create a break after j loop
#
# for i in range(3):
#     for j in range(3, i, -1):
#         print("*", end=' ')
#     print("")
#-----------------------------------------------------------------------------------------------------------------------

# i = row
# j = colomn
# k = space

# i = 3
# k = 2 - i
# j = i + 1

for i in range(3):
    for k in range(2 - i):
        print(" ", end="")
    for j in range(i + 1):
        print("*", end= " ")


    print("")

# i = 3
# k = i
# j = 3 , i , -1

# for i in range(3):
#     for k in range(i):
#         print(' ', end="")
#     for j in range(3, i, -1):
#         print('*', end=' ')
#
#     print()

#task 1
#   *
#  **
# ***

# for i in range(3):
#     for k in range(3, i, -1):
#         print(" ", end=' ')
#
#     for j in range(i+1):
#         print("*", end=" ")
#
#     print()

#task 2
# ***
#  **
#   *

# for i in range(3):
#     for k in range(i):
#         print(" ", end=" ")
#
#     for j in range(3, i,-1):
#         print("*", end=' ')
#
#     print()

# task 3
# diamond

# for i in range(3):
#     for k in range(3, i, -1):
#         print(" ", end='')
#     for j in range(i+1):
#         print("*", end=' ')
#     print()
#
# for i in range(4):
#     for k in range(i):
#         print(" ", end="")
#
#     for j in range(4, i,-1):
#         print("*", end=' ')
#
#     print()

#task 4

# for i in range(3):
#     for k in range(i):
#         print(" ", end="")
#
#     for j in range(4, i,-1):
#         print("*", end=' ')
#
#     print()
#
# for i in range(4):
#     for k in range(3, i, -1):
#         print(" ", end='')
#     for j in range(i+1):
#         print("*", end=' ')
#     print()


#task 5

# for i in range(2):
#     for k in range(2, i, -1):
#         print(" ", end=' ')
#
#     for j in range(i+1):
#         print("*", end=" ")
#
#     print()
#
# for i in range(3):
#     for k in range(i):
#         print(" ", end=" ")
#
#     for j in range(3, i,-1):
#         print("*", end=' ')
#     print()