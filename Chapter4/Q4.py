n=1
print("Enter the temperature in Month",n,end=" ")
t_n=float(input("(in degree Celcius): "))
t_max=t_n
n_max=n
while n<12:
    n+=1
    print("Enter the temperature in Month",n,end=" ")
    t_n=float(input("(in degree Celcius): "))
    if t_n>t_max:
        t_max=t_n
        n_max=n
print("With a temperature of ",t_max," degree Celcius, Month ",n_max," has the highest temperature.",sep="")