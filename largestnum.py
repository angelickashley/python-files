#Angelic Kyle Ashley
#13/11/24
#largest number from ten inputs

BiggestSoFar = int(input('Enter any number: '))
print()

i = 1

while i<=10:
    i=i+1
    NextNumber = int(input('Enter next number: '))
    if NextNumber>BiggestSoFar:
        BiggestSoFar = NextNumber
   
    
print()
print(f'The largest number entered was {BiggestSoFar}')