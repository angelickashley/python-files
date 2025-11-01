#Angelic Kyle Ashley Batan
#28/11/24
#Cashback

cash = float(input('Total: '))
if cash <100:
    print('Your total is {cash}')
elif cash<500:
    print(f'Your total is €{cash-50}')
else:
    dc = cash*0.1
    print(f'Your total is €{cash-dc}')