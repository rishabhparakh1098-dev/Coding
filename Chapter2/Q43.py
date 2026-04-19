from math import pi
Q1=float(input("Enter Charge on first particle: "))
Q2=float(input("Enter Charge on second particle: "))
r=float(input("Enter Distance between particles: "))
e=8.854*(10**(-12))
F=(Q1*Q2)/(4*pi*e*(r)**2)
print("The force between the particles is %.2f"%F,"Newtons.")