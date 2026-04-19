number1=float(input("Enter a floating-point number: "))
number2=float(input("Enter a floating-point number: "))
if round(number1,2)==round(number2,2):
    print("They are the same up to two decimal places.")
else:
    print("They are different.")