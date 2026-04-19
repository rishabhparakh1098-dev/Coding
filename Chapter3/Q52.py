from math import sqrt
v=float(input("Enter the launch velocity (in m/s): "))
G=6.67*(10**(-11))
M=2.2*(10**(14))
R=9.4*(10**(3))
v_escape=sqrt(2*((G*M)/R))
if v<v_escape:
    print("The jumper will return to the surface.")
elif v>=v_escape:
    print("The jumper will not return to the surface.")
    M_diff=(((v**2)*R)/(2*G))-M
    print("The comet must be %.2f"%M_diff,"kg more in order for the jumper to return to the surface at the launch velocity input.")