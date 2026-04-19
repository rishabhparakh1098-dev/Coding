import math
x=int(input("Provide Integer 1: "))
y=int(input("Provide Integer 2: "))
sum=x+y
difference=x-y
product=x*y
average=sum/2
distance=abs(difference)
maximum=max(x,y)
minimum=min(x,y)
print("%-34s %10.2f"%("The sum of the integers is ", sum))
print("%-34s %10.2f"%("The difference of the integers is ", difference))
print("%-34s %10.2f"%("The product of the integers is ",product))
print("%-34s %10.2f"%("The average of the integers is ", average))
print("%-34s %10.2f"%("The distance of the integers is ", distance))
print("%-34s %10.2f"%("The maximum of the integers is ", maximum))
print("%-34s %10.2f"%("The minimum of the integers is ", minimum))