x=input("Enter a temperature value in Celcius or Farhenheit: ")
if x[-1] == "C":
    if float(x[:-1])<=0:
        print("Water is solid at this temperature.")
    elif float(x[:-1])>=100:
        print("Water is gaseous at this temperature.")
    else:
        print("Water is liquid at this temperature.")
elif x[-1] == "F":
    if float(x[:-1])<=32:
        print("Water is solid at this temperature.")
    elif float(x[:-1])>=212:
        print("Water is gaseous at this temperature.")
    else:
        print("Water is liquid at this temperature.")
else:
    print("invalid input")