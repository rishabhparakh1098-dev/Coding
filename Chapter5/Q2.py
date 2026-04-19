x=int(input("Enter any integer:"))
y=int(input("Enter any integer:"))
z=int(input("Enter any integer:"))
#a
def allTheSame(x,y,z):
    if x==y==z:
        return True
    else:
        return False
#b
def allDifferent(x,y,z):
    if (x!=y and y!=z and x!=z):
        return True
    else:
        return False
#c
def allSorted(x,y,z):
    if x<y<z:
        return True
    else:
        return False
same_no=allTheSame(x,y,z)
if same_no==True:
    print("All numbers are the same.")
else:
    print("All numbers are not the same.")
different_no=allDifferent(x,y,z)
if different_no==True:
    print("All numbers are different.")
else:
    print("All numbers are not different.")
sorted_nos=allSorted(x,y,z)
if sorted_nos==True:
    print("All numbers are sorted in ascending order.")
elif (x==y or y==z):
    print("Invalid Input, all inputs must be different.")
else:
    print("All numbers are not sorted in ascending order.")