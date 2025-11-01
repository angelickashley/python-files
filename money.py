def currency(euros):
    pounds = (euros*0.85)
    pounds = format(pounds,'.2f')
    dollars = (euros*1.12)
    dollars = format(dollars,'.2f')
    euros = format(euros,'.2f')
    print(f'{euros} euros is equivalent to {pounds} pounds sterling')
    print(f'{euros} euros is equivalent to {dollars} US dollars')
    
euros = float(input('Enter the number of euros you want to convert: '))
currency(euros)