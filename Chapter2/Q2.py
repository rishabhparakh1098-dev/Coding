from math import sqrt #imports the squre root function
inch=float(25.4) #No. of millimetres in an inch
length=round(8.5*inch,2) #length in millimetres
breadth=round(11*inch,2) #breadth in millimetres
perimeter=round((2*length)+(2*breadth),2) #derives perimeter of a rectangle
diagonal=round(sqrt((length**2)+(breadth**2)),2) #Uses Pythagoras' Theorem to find diagonal
print("The perimeter of a letter-sized sheet of paper is ",perimeter," millimetres")
print("The diagonal of a letter-sized sheet of paper is ",diagonal," millimetres")