#Angelic Kyle Ashley
#CashTill
#14/11/24

Items = int(input('How many items do you want to buy?: '))
TotalCost = 0
i = Items

while Items <= 0:
    TotalCost = TotalCost + int(input('What is the cost: '))
    i= i-1
if TotalCost>100:
    print(f'The total is {TotalCost}')
    print(f'The total cost is {TotalCost*0.05}')