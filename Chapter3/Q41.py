price=float(input("Enter the cost of your meal (in $): "))
satisfaction_level=int(input("How satisfied were you with our service? (1 = Totally Satisfied, 2 = Satified, 3 = Dissatisfied): "))
if satisfaction_level==1:
    tip=0.20*price
elif satisfaction_level==2:
    tip=0.15*price
elif satisfaction_level==3:
    tip=0.10*price
print("We reccommend a tip of $%.2f"%tip,".",sep="")