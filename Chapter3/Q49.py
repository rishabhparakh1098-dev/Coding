from math import exp
temperature=float(input("Enter the temperature (in degrees Farhenheit): "))
T=((temperature-32)/1.8)+273
R0=33192
T0=40+273
B=3310
R=(R0)*exp(B*((1/T)-(1/T0)))
R2=156300
R3=156300
R4=156300
if (R2/(R+R2))<(R4/(R3+R4)):
    print("The alarm will sound at this temperature.")
else:
    print("The alarm will not sound at this temperature.")