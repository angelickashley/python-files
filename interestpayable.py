#Angelic Kyle Ashley
#06.11.24

deposit = int(input('Enter deposit: '))


if deposit <1000:
    total = deposit*0.02
    total = format(total,'.2f')
    total = print(f'Your total balance is €{total}')
    
    
elif deposit <5000:
    total = deposit*0.03
    total = format(total,'.2f')
    total = print(f'Your total balance is €{total}')
    
    
elif deposit <10000:
    total = deposit*0.04
    total = format(total,'.2f')    
    total = print(f'Your total balance is €{total}')
    
    
else:
    total = deposit*0.05
    total = format(total,'.2f')    
    total = print(f'Your total balance is €{total}')
    
