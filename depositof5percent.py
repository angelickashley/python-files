#Angelic Kyle Ashley
#Compound Interest
#13/11/24

Principal = int(input('Enter the amount of money you wish to deposit: '))

i = 1
while (i<=5):
    Interest = Principal*0.05
    Principal = format(Principal,'.2f')
    Interest = format(Interest,'.2f')
    print()
    print(f'Year {i}: Principal = €{Principal} | Interest = €{Interest}')
    print()
    
    Principal = float(Principal)
    Interest = float(Interest)
    
    Principal = Principal + Interest
    i = i+1
    
print()
print('Thank you for using my program')