#3a
input_string=input("Enter any string (Type '1' to exit the program): ")
if input_string=="1":
    print("")
else:
    p=0
    uppercase=""
    while p<=(len(input_string)-1):
        if input_string[p].isupper()==True:
            uppercase+=(", "+str(input_string[p]))
        p+=1
    print("The uppercase letters in the string are",uppercase,".",sep="")
#3b
input_string=input("Enter any string (Type '1' to exit the program): ")
if input_string=="1":
    print("")
else:
    p=0
    second=""
    while p<=(len(input_string)-1):
        if p%2==1:
            second+=(", "+str(input_string[p]))
        p+=1
    print("Every second letter in the string are",second,".",sep="")
#3c
input_string=input("Enter any string (Type '1' to exit the program): ")
if input_string=="1":
    print("")
else:
    p=0
    while p<=(len(input_string)-1):
        if input_string[p]=="A":
            input_string=input_string.replace("A","_")
        elif input_string[p]=="E":
            input_string=input_string.replace("E","_")
        elif input_string[p]=="I":
            input_string=input_string.replace("I","_")
        elif input_string[p]=="O":
            input_string=input_string.replace("O","_")
        elif input_string[p]=="U":
            input_string=input_string.replace("U","_")
        elif input_string[p]=="a":
            input_string=input_string.replace("a","_")
        elif input_string[p]=="e":
            input_string=input_string.replace("e","_")
        elif input_string[p]=="i":
            input_string==input_string.replace("i","_")
        elif input_string[p]=="o":
            input_string=input_string.replace("o","_")
        elif input_string[p]=="u":
            input_string=input_string.replace("u","_")
        p+=1
    print(input_string)
#3d
input_string=input("Enter any string (Type 'Q' to exit the program): ")
if input_string=="Q":
    print("")
else:
    p=0
    digits=0
    while p<=(len(input_string)-1):
        if input_string[p].isdigit()==True:
            digits+=1
        p+=1
    print("The number of digits in the string are ",digits,".",sep="")
#3e
input_string=input("Enter any string (Type '1' to exit the program): ")
if input_string=="1":
    print("")
else:
    p=0
    position=""
    while p<=(len(input_string)-1):
        if input_string[p]=="A":
            position+=(", "+str(p+1))
        elif input_string[p]=="E":
            position+=(", "+str(p+1))
        elif input_string[p]=="I":
            position+=(", "+str(p+1))
        elif input_string[p]=="O":
            position+=(", "+str(p+1))
        elif input_string[p]=="U":
            position+=(", "+str(p+1))
        elif input_string[p]=="a":
            position+=(", "+str(p+1))
        elif input_string[p]=="e":
            position+=(", "+str(p+1))
        elif input_string[p]=="i":
            position+=(", "+str(p+1))
        elif input_string[p]=="o":
            position+=(", "+str(p+1))
        elif input_string[p]=="u":
            position+=(", "+str(p+1))
        p+=1
    print("The position of all vowels in the string are",position,".",sep="")