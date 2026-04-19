taxable_income=float(input("Enter your taxable income (in $): "))
marital_status=input("Enter your marital status (Single or Married): ")
if marital_status=="Single":
    if taxable_income<=8000:
        tax=(taxable_income*0.1)
    elif 32000<taxable_income<=8000:
        tax=((taxable_income-8000)*0.15)+800
    elif taxable_income>32000:
        tax=((taxable_income-32000)*0.25)+4400
if marital_status=="Married":
    if taxable_income<=16000:
        tax=(taxable_income*0.1)
    elif 16000<taxable_income<=64000:
        tax=((taxable_income-16000)*0.15)+1600
    elif taxable_income>64000:
        tax=((taxable_income-64000)*0.25)+8800
print("The tax payable is $%.2f"%tax,".",sep="")