twentyBelow ={
    1:"one",2:"two",
    3:"three",4:"four",
    5:"five",6:"six",
    7:"seven",8:"eight",
    9:"nine",10:"ten",
    11:"eleven",12:"twelve",
    13:"thirteen",14:"fourteen",
    15:"fifteen",16:"sixteen",
    17:"seventeen",18:"eighteen",
    19:"nineteen",0:""
}
tens={
2: "Twenty", 3: "Thirty",
4: "Forty", 5: "Fifty",
6: "Sixty", 7: "Seventy",
8: "Eighty", 9: "Ninety",
0:""
}

hundred = {
    100:'hundred'
}

number = 721

result = ''

if number == 0:
    print('zero')

if number > 100:
    digit = number // 100
    result += twentyBelow[digit] + ' ' + 'hundred' + ' '
    number = number % 100

if number >= 20:
    digit = number // 10
    result += tens[digit] + ' '
    number = number % 10

if number < 20:
    result += twentyBelow[number]


print(result)










