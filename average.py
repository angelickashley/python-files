number1 = int(input('enter first number: '))
number2 = int(input('enter second number: '))
number3 = int(input('enter third number: '))

average = (number1 + number2 + number3)/3
average = format(average, '.0f')

answer = print(f'the average of the numbers {number1}, {number2} and {number3} is {average}')