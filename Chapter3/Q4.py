n1=float(input("Enter the first number: "))
n2=float(input("Enter the second number: "))
n3=float(input("Enter the third number: "))
if n1==n2 and n2==n3 and n1==n3:
    print("all the same")
elif n1!=n2 and n2!=n3 and n1!=n3:
    print("all different")
else:
    print("neither")