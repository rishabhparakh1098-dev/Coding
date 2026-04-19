value=2
total=0
while 2<=value<=100:
    total=total+value
    value=value+2
print("The sum of all even numbers between 2 and 100 is ",total,".",sep="")
from math import sqrt
value=1
total=0
while 1<=value<=100:
    if sqrt(value)==int(sqrt(value)):
        total=total+value
    value=value+1
print("The sum of all squares between 1 and 100 is ",total,".",sep="")
power=0
while power<=20:
    value=2**power
    print("The value of 2 raised to the power of ",power," is ",value,".",sep="")
    power=power+1
a=int(input("Enter a number: "))
b=int(input("Enter a number: "))
value=min(a,b)
total=0
while value<=max(a,b):
    if value%2!=0:
        total=total+value
    value=value+1
print("The sum of odd numbers between ",a," and ",b," is ",total,".",sep="")
number=input("Enter a number: ")
value=0
total=0
while value<=(len(number)-1):
    if int(number[value])%2!=0:
        total=total+int(number[value])
    value=value+1
print("The sum of odd digits in ",number," is ",total,".",sep="")