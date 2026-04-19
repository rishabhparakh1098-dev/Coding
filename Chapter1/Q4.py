y=input("Number of years after deposit: ")
x=1000*(1.05**int(y))
if int(y)==1:
    print("The account balance after ",y," year is ",x)
else:
    print("The account balance after ",y," years is ",x)