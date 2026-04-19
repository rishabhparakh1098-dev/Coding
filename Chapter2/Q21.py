y=int(input("Enter an year: "))
a=y%19
b=y//100
c=y%100
d=b//4
e=b%4
g=((8*b)+13)//25
h=((19*a)+b-d-g+15)%30
j=c//4
k=c%4
m=(a+(11*h))//319
r=((2*e)+(2*j)-k-h+m+32)%7
n=(h-m+r+90)//25
p=(h-m+r+n+19)%32
if n==1:
    z="January"
elif n==2:
    z="February"
elif n==3:
    z="March"
elif n==4:
    z="April"
elif n==5:
    z="May"
elif n==6:
    z="June"
elif n==7:
    z="July"
elif n==8:
    z="August"
elif n==9:
    z="September"
elif n==10:
    z="October"
elif n==11:
    z="November"
elif n==12:
    z="December"
print("Easter falls on",str(p),z,str(y))