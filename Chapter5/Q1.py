#a
def smallest(x,y,z):
    return min(x,y,z)
#b
def average(x,y,z):
    return sum((x,y,z))/3

x=int(input("Enter any integer:"))
y=int(input("Enter any integer:"))
z=int(input("Enter any integer:"))
small=smallest(x,y,z)
mean=average(x,y,z)
print("The smallest number is",small)
print("The average of the numbers is",mean)