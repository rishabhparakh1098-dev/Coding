from math import log
a=17.27
b=237.7
T=float(input("Enter the Temperature: "))
RH=float(input("Enter the Relative Humidity: "))
f=((a*T)/(b+T))+log(RH)
Td=(b*f)/(a-f)
print("The dew-point temperature is %.2f"%Td,"degrees Celcius")