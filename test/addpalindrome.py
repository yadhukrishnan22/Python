def palindrome(number):
    org = number
    rev = 0
    while(number != 0):

        digit = number % 10
        rev = rev*10 + digit
        number = number // 10



    if org == rev:
        return rev
    else:
        new = org + rev
        return palindrome(new)





number = int(input("Enter the number"))

result = palindrome(number)

print(result)

