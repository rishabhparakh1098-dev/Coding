# Write a program that reads an integer and prints whether it is negative, zero, or 
# positive.
x=int(input("Enter any integer: "))
if x>0:
    y="positive"
elif x<0:
    y="negative"
else:
    y="0"
print("The number is",y)