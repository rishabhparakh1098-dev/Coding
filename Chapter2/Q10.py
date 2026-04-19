#Define variables and constants
#Evaluate using given variables and constants
#Print answer
carcost=float(input("Enter the cost of the new car: "))
miles=float(input("Enter the estimated miles driven per year: "))
gasprice=float(input("Enter the estimated gas price per gallon: "))
efficiency=float(input("Enter the estimated miles driven per gallon: "))
resalevalue=float(input("Enter the resale value of the car after 5 years: "))
YEARS=5
runningcost=((miles/efficiency)*gasprice)*YEARS
totalcost=carcost+runningcost-resalevalue
print("The total cost of owning a car for 5 years is %.2f" % totalcost)