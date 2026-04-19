n1=float(input("Enter the first number: "))
n2=float(input("Enter the second number: "))
n3=float(input("Enter the third number: "))
condition=int(input("Should conditions be strict or lenient (Enter 0 for Strict and 1 for Lenient): "))
if condition==0:
    if n1<n2<n3:
        print("increasing")
    elif n1>n2>n3:
        print("decreasing")
    else:
        print("neither")
elif condition==1:
    if n1<=n2<=n3:
        print("increasing")
    elif n1>=n2>=n3:
        print("decreasing")
    else:
        print("neither")