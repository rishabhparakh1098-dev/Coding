usermonth=input("Enter the Month : ")
day=int(input("Enter the Day: "))
if usermonth=="January" or usermonth=="Jan" or usermonth=="1":
    month=1
    monthday=31
elif usermonth=="February" or usermonth=="Feb" or usermonth=="2":
    month=2
    monthday=28
elif usermonth=="March" or usermonth=="Mar" or usermonth=="3":
    month=3
    monthday=31
elif usermonth=="April" or usermonth=="Apr" or usermonth=="4":
    month=4
    monthday=30
elif usermonth=="May" or usermonth=="5":
    month=5
    monthday=31
elif usermonth=="June" or usermonth=="Jun" or usermonth=="6":
    month=6
    monthday=30
elif usermonth=="July" or usermonth=="Jul" or usermonth=="7":
    month=7
    monthday=31
elif usermonth=="August" or usermonth=="Aug" or usermonth=="8":
    month=8
    monthday=31
elif usermonth=="September" or usermonth=="Sep" or usermonth=="9":
    month=9
    monthday=30
elif usermonth=="October" or usermonth=="Oct" or usermonth=="10":
    month=10
    monthday=31
elif usermonth=="November" or usermonth=="Nov" or usermonth=="11":
    month=11
    monthday=30
elif usermonth=="December" or usermonth=="Dec" or usermonth=="12":
    month=12
    monthday=31
if (day>=round(0.7*monthday) and month==12) or (day<round(0.7*monthday) and month==3) or month==1 or month==2:
    season="Winter"
elif (day>=round(0.7*monthday) and month==3) or (day<round(0.7*monthday) and month==6) or month==4 or month==5:
    season="Spring"
elif (day>=round(0.7*monthday) and month==6) or (day<round(0.7*monthday) and month==9) or month==7 or month==8:
    season="Summer"
elif (day>=round(0.7*monthday) and month==9) or (day<round(0.7*monthday) and month==12) or month==10 or month==11:
    season="Fall"
print("The season is ",season,".",sep="")