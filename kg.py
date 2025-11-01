#This program accepts any number of pounds and converts to kg

#25.09.24

#Angelic Kyle Ashley Batan

pounds = int(input("enter any number of pounds: "))

kg = pounds*0.454

kg = format(kg, '.2f')

print("Answer= " + str(kg))