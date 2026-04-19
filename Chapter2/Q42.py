from math import pi
f=float(input("Enter the frequency: "))*((10)**(6))
CMax=float(input("Enter the Maximum Capacitance: "))*((10)**(-12))
CMin=float(input("Enter the Minimum Capacitance: "))*((10)**(-12))
C=(CMax*CMin)**(0.5)
L=(((2*pi)/f)**2)/C
fmin=(2*pi)/((L*CMax)**0.5)
fmax=(2*pi)/((L*CMin)**0.5)
print("This circuit can be turned by varying the capacitance using an induction value of %.2f"%L,"between %.2f"%fmin,"Hz and %.2f"%fmax,"Hz.")