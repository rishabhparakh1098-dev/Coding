string1=input("Enter the first string: ")
string2=input("Enter the second string: ")
string3=input("Enter the third string: ")
if string1>string2>string3:
    earlystring=string3
    middlestring=string2
    latestring=string1
elif string1>string3>string2:
    earlystring=string2
    middlestring=string3
    latestring=string1
elif string2>string3>string1:
    earlystring=string1
    middlestring=string3
    latestring=string2
elif string2>string1>string3:
    earlystring=string3
    middlestring=string1
    latestring=string2
elif string3>string1>string2:
    earlystring=string2
    middlestring=string1
    latestring=string3
elif string3>string2>string1:
    earlystring=string1
    middlestring=string2
    latestring=string3
print(earlystring)
print(middlestring)
print(latestring)