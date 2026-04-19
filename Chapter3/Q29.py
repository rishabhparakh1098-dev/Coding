month=int(input("Enter the month as a number: "))
if (1<=month<=7 and month%2==1) or (8<=month<=12 and month%2==0):
    days="31"
elif ((1<=month<=7 and month%2==0) or (8<=month<=12 and month%2==1)) and month!=2:
    days="30"
elif month==2:
    days="28 or 29"
print("The month has",days,"days.")