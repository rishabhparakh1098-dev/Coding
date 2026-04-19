x=int(input("Enter the number of books purchased: "))
y=float(input("Enter the total price of the books: "))
tax=y*0.075
shipping=2*x
z=str(y+tax+shipping)
print("The total price of the order is",z)