last = int(input('Enter a number: '))
no = 1
factorial = 1
while no<=last:
    factorial = factorial*no
    no = no*1
    print(f'The factorial of {last} is {factorial}')