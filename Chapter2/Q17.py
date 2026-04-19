a=input("Please enter the first time: ")
b=input("Please enter the second time: ")
a_min=(((int(a[len(a)-4])*10)+(int(a[len(a)-3])*1))*60)+((int(a[len(a)-2])*10)+(int(a[len(a)-1])*1))
b_min=(((int(b[len(b)-4])*10)+(int(b[len(b)-3])*1))*60)+((int(b[len(b)-2])*10)+(int(b[len(b)-1])*1))
x=b_min-a_min
if x<0:
    x=(24*60)+x
hours=str(x//60)
mins=str(x%60)
print(hours,"hours",mins,"minutes")