name=input("Enter your name: ")
hourly_wage=float(input("Enter your hourly wage (in $): "))
number_of_hours=float(input("Enter the number of hours worked in a week: "))
if 0<number_of_hours<=40:
    wage=hourly_wage*number_of_hours
elif number_of_hours>40:
    wage=hourly_wage*(((number_of_hours-40)*1.5)+40)
print(name," will get a paycheck of $%.2f"%wage,".",sep="")