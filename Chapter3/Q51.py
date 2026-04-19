from math import sqrt
m=float(input("Enter the mass at the end of the rope (in kg): "))
T=60
r=3
v=sqrt((T*r)/m)
if v>40:
    print("The rope will break using this mass for the given maximum speed values.")
else:
    if v<=1:
        v_max=1
    elif 1<v<=10:
        v_max=10
    elif 10<v<=20:
        v_max=20
    elif 20<v<=40:
        v_max=40
    print("The greatest speed at which the mass can be whirled without breaking the rope is",v_max,"m/s.")