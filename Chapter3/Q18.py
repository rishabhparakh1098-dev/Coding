time1=input("Enter a time: ")
time2=input("Enter a time: ")
hour1=(int(time1[0])*10)+(int(time1[1])*1)
minute1=(int(time1[2])*10)+(int(time1[3])*1)
hour2=(int(time2[0])*10)+(int(time2[1])*1)
minute2=(int(time2[2])*10)+(int(time2[3])*1)
if hour1<hour2:
    print(time1," comes first, followed by ",time2,".",sep="")
elif hour1==hour2:
    if minute1<minute2:
        print(time1," comes first, followed by ",time2,".",sep="")
    elif minute1==minute2:
        print(time1," and ",time2," are the same.",sep="")
    else:
        print(time2," comes first, followed by ",time1,".",sep="")
else:
    print(time2," comes first, followed by ",time1,".",sep="")