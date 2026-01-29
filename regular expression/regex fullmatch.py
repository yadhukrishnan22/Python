import re

#regrex rule to validate a string

# word = input("Enter the string")
#
# rule = "[A-Za-z]+"
#
# match = re.fullmatch(rule, word)
#
# if match:
#     print("Valid")
#
# else:
#     print("invalid")
#
# write a rule for validating a name only in range 5 - 10

# word = input("Enter the string")
#
# rule = "[A-Za-z]{5,10}"
#
# match = re.fullmatch(rule, word)
#
# if match:
#     print("Valid")
# else:
#     print("Invalid")

#names should start with uppercase followed by lowercaseletters limit is between 5, 10

# word = input("Enter the string")
# rule = "[A-Z][a-z]{4,9}"
# match = re.fullmatch(rule, word)
#
# if match:
#     print("Valid")
# else:
#     print("Invalid")
#

#names should start only with 'A,D, or F' followed by lower case total limit 5, 10

# word = input("Enter the name")
# rule = "[ADF][a-z]{4,9}"
# match = re.fullmatch(rule, word)
# if match:
#     print("Valid")
# else:
#     print("Invalid")
#

# the name should only start with uppercase a b or c
# the numbers can be included or not included

# word = input("Enter the name")
# rule = "[ABC][a-z0-9]*"
# rul2 = "([ABC][a-z0-9]+)|([ABC][a-z]*)"
# rule3 = "[ABC]"
# match = re.fullmatch(rule3, word)
# if match:
#     print("Valid")
# else:
#     print("Invalid")

#number validation

#user can input a number if the range is 10 else not valid

# number = input("Enter the number")
#
# rule = "[0-9]{10}"
#
# match = re.fullmatch(rule, number)
#
# if match:
#     print("Valid")
# else:
#     print("Invalid")
#
#phone number validation
# it should only start with 9876 total limit is 10

# number = input("Enter the number")
# rule = "[9876][0-9]{9}"
# match = re.fullmatch(rule, number)
# if match:
#     print("Valid phone number")
# else:
#     print("Invalid phone number")

#it should only start with the country code +91 follwed by phone number 9876 total limit 10

number = input("Enter the number")
rule = "[+][9][1][6-9][0-9]{9}"
match = re.fullmatch(rule, number)
if match:
    print("Valid phone number")
else:
    print("Invalid phone number")





































