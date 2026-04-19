import math
r=float(input("Enter the radius of the circle/sphere: "))
circumference=math.pi*2*r
area=math.pi*(r**2)
surfacearea=4*math.pi*(r**2)
volume=(4/3)*math.pi*(r**3)
print("The cicumference and area of a circle with the radius ",r," would be ",circumference," and ",area," respectively.")
print("The surface area and volume of a circle with the radius ",r," would be ",surfacearea," and ",volume," respectively.")