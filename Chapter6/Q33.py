def nameofBestCustomer(sales,customers):
    best_sale=sales.index(max(sales))
    best_customer=customers[best_sale]
    return best_customer

sales=[]
customers=[]
while True:
    S=float(input("Enter your sales value (in $): "))
    if S==0:
        break
    cust_name=input("Enter the customer's name: ")
    sales.append(S)
    customers.append(cust_name)

name=nameofBestCustomer(sales,customers)
print(name)