value=float(input("Enter a numeric value: "))
if value==4.0:
    grade="A+"
elif 4.00>value>=3.85:
    grade="A"
elif 3.85>value>=3.5:
    grade="A-"
elif 3.5>value>=3.15:
    grade="B+"
elif 3.15>value>=2.85:
    grade="B"
elif 2.85>value>=2.5:
    grade="B-"
elif 2.5>value>=2.15:
    grade="C+"
elif 2.15>value>=1.85:
    grade="C"
elif 1.85>value>=1.5:
    grade="C-"
elif 1.5>value>=1.15:
    grade="D+"
elif 1.15>value>=0.85:
    grade="D"
elif 0.85>value>=0.35:
    grade="D-"
elif value<0.35:
    grade="F"
print("The letter grade is ",grade,".",sep="")