price=float(input("Enter any price: "))
dollars=int(price)
cents=int(((price-dollars)*100)+0.5)
print("The price is",dollars,"dollars and",cents,"cents")