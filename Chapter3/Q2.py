# Write a program that reads a floating-point number and prints “zero” if the number 
# is zero. Otherwise, print “positive” or “negative”. Add “small” if the absolute value 
# of the number is less than 1, or “large” if it exceeds 1,000,000.
x=float(input("Enter any integer: "))
if x>0:
    y="positive"
    z=""
    if x<1:
        z="and small"
    elif x>1000000:
        z="and large"
    print("The number is",y,z)
elif x<0:
    print("The number is negative")
else:
   print("The number is zero")