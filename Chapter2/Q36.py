p=float(input("Enter the initial balance: "))
r=float(input("Enter the interest rate: "))
n=float(input("Enter number of months after deposit is made: "))
a=p*(1+((r/12)/100))**n
print("The total amount after",n,"months is %.2f" % a)