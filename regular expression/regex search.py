import re

str = "My number is 8301956975"

rule = "[a-zA-Z]+"
y = re.search(rule, str)

if y:
    print("Search object found ")
else:
    print("Search object not found")