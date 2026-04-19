price=float(input("Please enter the cost of your groceries (in $): "))
if 0<=price<10:
    coupon=price*0.00
elif 10<=price<=60:
    coupon=price*0.08
elif 60<price<=150:
    coupon=price*0.10
elif 150<price<=210:
    coupon=price*0.12
elif price>210:
    coupon=price*0.14
print("You win a discount coupon of $%.2f"%coupon,".",sep="")