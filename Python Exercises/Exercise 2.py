M=int(input("M= "))
N=int(input("N= "))
if (M<0 or M>10) or (N<2 or N>6):
    print("Invalid Input")
else:
    row_no=0
    A=[]
    D=[]
    while row_no<M:
        print("Enter elements for Row",row_no+1,":")
        n=eval(input())
        if len(n)==N:
            A.append(n)
            dec=0
            for p in range(N):
                dec+=(A[row_no][p]*(8**(N-p-1)))
            D.append(dec)
            row_no+=1
        else:
            print("Invalid Input")
            break
    else:
        print("Filled Matrix \t Decimal Equivalent")
        i=0
        for row in A:
            print(row,"\t",D[i])
            i+=1