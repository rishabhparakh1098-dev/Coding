taxable_income=float(input("Enter your taxable income (in $): "))
if taxable_income<=50000:
    tax=(taxable_income*0.01)
elif 50000<taxable_income<=75000:
    tax=((taxable_income-50000)*0.02)+(50000*0.01)
elif 75000<taxable_income<=100000:
    tax=((taxable_income-75000)*0.03)+((75000-50000)*0.02)+(50000*0.01)
elif 100000<taxable_income<=250000:
    tax=((taxable_income-100000)*0.04)+((100000-75000)*0.03)+((75000-50000)*0.02)+(50000*0.01)
elif 250000<taxable_income<=500000:
    tax=((taxable_income-250000)*0.05)+((250000-100000)*0.04)+((100000-75000)*0.03)+((75000-50000)*0.02)+(50000*0.01)
elif taxable_income>500000:
    tax=((taxable_income-500000)*0.06)+((500000-250000)*0.05)+((250000-100000)*0.04)+((100000-75000)*0.03)+((75000-50000)*0.02)+(50000*0.01)
print("The tax payable is $%.2f"%tax,".",sep="")