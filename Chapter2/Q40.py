from math import log
R=float(input("Enter the resistance of the thermistor: "))
R0=1075
T0=85+273.15
B=3969
T=((B*T0)/((T0*log(R/R0))+B))-273
print("The temperature of the liquid in the pipes is %.2f"%T,"degrees Celcius")