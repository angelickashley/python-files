#Angelic Kyle Ashley
#16.10.24
#Monthly Savings

SavingsTarget = float(input('Enter Savings Target: '))
TimeLength = int(input('Enter Length of Time in Months: '))

Goal = SavingsTarget/TimeLength
Goal = format(Goal,'.2f')
print(f'To reach the target of €{SavingsTarget} you need to save {Goal} per month')