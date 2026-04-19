Vm=float(input("Enter the value of voltage across the sensor (in V): "))
if Vm<12 or Vm>18:
    print("Invalid Input")
elif 12<=Vm<=18:
    Rs=75
    Vs=20
    R0=100
    k=0.5
    Temperature=((Rs/k)*(Vm/(Vs-Vm)))-(R0/k)
    
    print("The temperature is %.1f"%Temperature," degrees Celcius.",sep="")