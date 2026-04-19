n1=int(input("Enter the first number: "))
n2=int(input("Enter the second number: "))
n3=int(input("Enter the third number: "))
n4=int(input("Enter the fourth number: "))
if n1==n4 and n2==n3:
    print(n1,n2,n3,n4,'  two pairs')
elif n1==n3 and n2==n4:
    print(n1,n2,n3,n4,'  two pairs')
elif n1==n2 and n3==n4:
    print(n1,n2,n3,n4,'  two pairs')
else:
    print(n1,n2,n3,n4,'  not two pairs')