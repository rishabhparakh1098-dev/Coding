# Write a program that reads an integer and prints how many digits the number has, by 
# checking whether the number is ≥ 10, ≥ 100, and so on. (Assume that all integers are 
# less than ten billion.) If the number is negative, first multiply it by –1.
x=int(input("Enter any number: "))
if x<0:
    x=x*-1
if x<10:
    print("The number has 1 digit")
elif x<100:
    print("The number has 2 digits")
elif x<1000:
    print("The number has 3 digits")
elif x<10000:
    print("The number has 4 digits")
elif x<100000:
    print("The number has 5 digits")
elif x<1000000:
    print("The number has 6 digits")
elif x<10000000:
    print("The number has 7 digits")
elif x<100000000:
    print("The number has 8 digits")
elif x<1000000000:
    print("The number has 9 digits")
elif x<10000000000:
    print("The number has 10 digits")
else:
    print("The number has more than 10 digits")