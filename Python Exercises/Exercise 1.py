M=int(input("M= "))
N=int(input("N= "))
if (M<100 or M>10000) or N>=100:
    print("Invalid Input")
else:
    x=M
    while x<=10000:
        a=0
        total=0
        while a<=len(str(x))-1:
            total+=int(str(x)[a])
            a+=1
        if total==N:
            print("The required number:",x)
            print("Total number of digits:",len(str(x)))
            break
        x+=1