def validate_pin(pin):

    is_valid = True

    number = pin

    length = 0

    while(number != 0):

        digit = number % 10

        if digit % 2 == 0:

            is_valid = False

            break

        length += 1

        number = number // 10

    if length == 0:

        is_valid = False

        return is_valid


    if length == 4 or length == 6:

        print('The Pin is Valid')

    else:
        is_valid = False

    return is_valid



number = int(input("Enter the number"))

result = validate_pin(number)

if result == False:

    print('Invalid')