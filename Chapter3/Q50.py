v=float(input("Enter the rotational speed (in m/s): "))
m=2
r=3
T_MAX=60
if ((m*(v**2))/r)>T_MAX:
    print("The rope will break at this speed.")
else:
    print("The rope will not break at this speed.")