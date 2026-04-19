x=input("Enter a temperature value in Celcius or Farhenheit: ")
y=input("Enter the altitude in metres or feet: ")
if y[-4:] != "feet" or y[-4:] != "foot" or y[-6:] != "metres" or y[-5:] != "metre":
    print("invalid input")
else:
    if x[-1] == "C":
        if y[-4:] == "feet" or y[-4:] == "foot":
            z=float(y[:-4])/1000
        elif y[-6:] == "metres" or y[-5:] == "metre":
            z=float(y[:-6])/300
        if float(x[:-1])<=0:
            print("Water is solid at this temperature.")
        elif float(x[:-1])>=(100-z):
            print("Water is gaseous at this temperature.")
        else:
            print("Water is liquid at this temperature.")
    elif x[-1] == "F":
        if y[-4:] == "feet" or y[-4:] == "foot":
            z=(float(y[:-4])/1000)*1.8
        elif y[-6:] == "metres" or y[-5:] == "metre":
            z=(float(y[:-6])/300)*1.8
        if float(x[:-1])<=32:
            print("Water is solid at this temperature.")
        elif float(x[:-1])>=(212-z):
            print("Water is gaseous at this temperature.")
        else:
            print("Water is liquid at this temperature.")
    else:
        print("invalid input")