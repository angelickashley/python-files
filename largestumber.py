#Angelic Kyle Ashley
#07.11.24
#Largest Number

Number1 = int(input('Enter the first number: '))
Number2 = int(input('Enter the second number: '))
Number3 = int(input('Enter the third number: '))

largest = 0

if (Number2<Number1) and (Number3<Number1):
    largest = Number1
elif (Number1<Number2) and (Number3<Number2):
    largest = Number2
else:
    largest = Number3

print(f'The largest out of all the numbers is {largest}')