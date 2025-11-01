#Angelic Kyle Ashley
#07.11.24
#Calculator

Number1 = int(input('Enter first number: '))
Operator = input('Enter arithmethic operation needed +,-,*, or /: ')
Number2 = int(input('Enter second number: '))
if Operator == ('+'):
    total = Number1+Number2
    total = format(total,'.0f')
    print(f'Total: {Number1+Number2}')
elif Operator == ('-'):
    total = Number1-Number2
    total = format(total,'.0f')
    print(f'Total: {Number1-Number2}')
elif Operator == ('*'):
    total = Number1*Number2
    total = format(total,'.0f')
    print(f'Total: {Number1*Number2}')
elif Operator == ('/'):
    total = Number1-Number2
    total = format(total,'.0f')
    print(f'Total: {Number1/Number2}')
else:
    print('ERROR')