Deposit = int(input('Enter the Deposit: '))
Years = int (input('Enter the Number of Years: '))
InterestRate = 5
Interest = Deposit*Years*InterestRate/100
Interest = format(Interest,'.2f')
print(f'The Interest is €{Interest}')