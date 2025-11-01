#Angelic Kyle Ashley
#07.11.24
#ApplePrices

Apple = int(input('How many apples to be purchased: '))

if Apple <= 6:
    print(f'The apples cost is {Apple*.50}')
elif Apple >= 6 and <= 12:
    print(f'The apples cost is {Apple*.40}')
else:
    print(f'The apples cost is {Apple*.30}')
    