pf=float(input("Enter the power factor: "))
R=10
Vt=120
P=260
Vs=(((Vt+((2*R*P)/Vt))**2)+(((2*R*P)/(pf*Vt))**2)*(1-(pf**2)))**(0.5)
print("The source voltage is %.2f"%Vs,"Vrms.")