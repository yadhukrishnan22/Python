# N = int(input("Enter the number of operations to be performed"))
# li = []
# for i in range(N):
#     cmd = input("Enter the command").split()
#     if cmd[0] == 'insert':
#         li.insert(int(cmd[1]), int(cmd[2]))
#     elif cmd[0] == 'print':
#         print(li)
#     elif cmd[0] == 'remove':
#         li.pop()
#     elif cmd[0] == 'append':
#         li.append(int(cmd[1]))
#     elif cmd[0] == 'sort':
#         li.sort()
#     else:
#         li.reverse()
#
#
#-----------------------------------------------------------------------------------------------------------------------

# n = int(input("Enter the number of element in tuple"))
# integer = map(int, input("Enter the elements").split())
# t = tuple(integer)
# print(t)

#-----------------------------------------------------------------------------------------------------------------------
# def mutate_string(string, pos, character):
#     li = []
#     li = list(string)
#     li[pos-1] = character
#     result = "".join(li)
#     return result
#
#
# s = input("Enter the string")
# i, c = input("Enter the position and character").split()
# s_new = mutate_string(s, int(i), c)
# print(s_new)
#-----------------------------------------------------------------------------------------------------------------------

# def count_string(string1, sub_string1):
#     total = 0
#     for i in range(len(string)):
#         if string[i:len(string1)].startswith(sub_string1):
#             total += 1
#
#     return total
#
#
# string = input("Enter the string")
# sub_string = input("Enter the sub string")
# count = count_string(string, sub_string)
# print("The number of occurence of substring is:", count)



# thickness = int(input("Enter the thickness")) #This must be an odd number
# c = 'H'
# for i in range(thickness):
#     print((c*i).rjust(thickness-1)+c+(c*i).ljust(thickness-1))
#
# for i in range(thickness+1):
#     print((c*thickness).center(thickness*2)+(c*thickness).center(thickness*6))
#
# for i in range((thickness+1)//2):
#     print((c*thickness*5).center(thickness*6))
#
# for i in range(thickness+1): print((c*thickness).center(thickness*2)+(c*thickness).center(thickness*6))
#
# for i in range(thickness):  print(((c*(thickness-i-1)).rjust(thickness)+c+(c*(thickness-i-1)).ljust(thickness)).rjust(thickness*6))
#
# for i in range(thickness):
#     print((c*i).rjust(thickness-1))



n = int(input("Enter the number of Items"))

li = {}

for i in range(n):

    key = input("Enter the key")

    value = input("Enter the Value")

    li.update({key : int(value)})

print(li)





















