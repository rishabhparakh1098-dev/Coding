from math import sqrt
length=float(input("Enter the length of the rectangle: "))
breadth=float(input("Enter the breadth of the rectangle: "))
perimeter=round((2*length)+(2*breadth),2)
diagonal=round(sqrt((length**2)+(breadth**2)),2)
print("The perimeter of a ",length," by ",breadth," rectangle is ",perimeter)
print("The diagonal of a ",length," by ",breadth," rectangle is ",diagonal)