def avnos(n1,n2,n3):
    average = (n1+n2+n3)/3
    return average
print()

n1 = int(input('Enter the first number: '))
n2 = int(input('Enter the second number: '))
n3 = int(input('Enter the third number: '))

av = avnos(n1,n2,n3)
print(f'The average of the three numbers entered is {av}')