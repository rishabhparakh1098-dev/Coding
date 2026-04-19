gas=float(input("Enter the number of gallons in the gas tank: "))
efficiency=float(input("Enter the estimated miles driven per gallon: "))
gasprice=float(input("Enter the estimated gas price per gallon: "))
costper100miles=(gasprice/efficiency)*100
distance=gas*efficiency
print("The cost incurred for gas is %.2f" % costper100miles," for 100 miles.")
print("The car can travel %.2f" % distance," miles with a full gas tank.")