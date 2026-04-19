due=int(input("Enter the amount due from the customer in pennies: "))
received=int(input("Enter the amount received from the customer in pennies: "))
change=received-due
dollars=change//100
quarters=(change%100)//25
dimes=((change%100)%25)//10
nickels=(((change%100)%25)%10)//5
pennies=(((change%100)%25)%10)%5
print("A change of",dollars,"dollar(s),",quarters,"quarter(s),",dimes,"dime(s),",nickels,"nickel(s), and",pennies,"penny(ies) should be received")