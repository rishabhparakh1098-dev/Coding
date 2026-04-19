n1=float(input("Enter the first number: "))
n2=float(input("Enter the second number: "))
n3=float(input("Enter the third number: "))
if n1>n2 and n1>n3:
    hn=n1
elif n2>n1 and n2>n3:
    hn=n2
elif n3>n1 and n3>n2:
    hn=n3
print("The highest number is",hn)