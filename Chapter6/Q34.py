def nameofBestCustomer(sales,customers):
    best_sale=sales.index(max(sales))
    best_customer=customers[best_sale]
    return best_customer

def nameofBestCustomers(sales,customers,topN):
    top_customer=[]
    i=0
    for sale in sales:
        if sale==topN:
            top_customer.append(customers[i])
        i+=1
    return top_customer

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
topN=sales[customers.index(name)]
top_customers=nameofBestCustomers(sales,customers,topN)
print(top_customers)