sequence=input("Enter the input for the control software: ")
if sequence[3]=="1" and sequence[8]=="P":
    if (sequence[0]=="1" and sequence[1]=="1") or (sequence[6]=="1"and sequence[7]=="1") or (sequence[2]=="0" and sequence[4]=="1" and sequence[5]=="1"):
        print("Both doors will open.")
    elif (sequence[0]=="1" and sequence[1]=="0") or (sequence[6]=="1" and sequence[7]=="0") or (sequence[2]=="0" and sequence[4]=="1" and sequence[5]=="0"):
        print("Left door will open.")
    elif (sequence[0]=="0" and sequence[1]=="1") or (sequence[6]=="0" and sequence[7]=="1") or (sequence[2]=="0" and sequence[4]=="0" and sequence[5]=="1"):
        print("Right door will open.")
    else:
        print("Both doors will stay closed.")
else:
    print("Both doors will stay closed.")