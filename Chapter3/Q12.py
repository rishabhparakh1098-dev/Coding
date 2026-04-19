grade=input("Enter a letter grade: ")
if grade=="A+":
    value=4.0
elif grade=="A":
    value=4.0
elif grade=="A-":
    value=3.7
elif grade=="B+":
    value=3.3
elif grade=="B":
    value=3.0
elif grade=="B-":
    value=2.7
elif grade=="C+":
    value=2.3
elif grade=="C":
    value=2.0
elif grade=="C-":
    value=1.7
elif grade=="D+":
    value=1.3
elif grade=="D":
    value=1.0
elif grade=="D-":
    value=0.7
elif grade=="F":
    value=0
print("The numeric value is ",value,".",sep="")