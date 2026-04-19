PENNIES_PER_DOLLAR=100
PENNIES_PER_QUARTER=25
billValue=float(input("Enter bill value: "))
itemPrice=float(input("Enter item price: "))
changeDue=(billValue-itemPrice)*PENNIES_PER_DOLLAR
dollarCoins=changeDue//PENNIES_PER_DOLLAR
quarters=(changeDue%PENNIES_PER_DOLLAR)//PENNIES_PER_QUARTER
print("Dollar Coins: %6d" % dollarCoins)
print("Quarters: %6d" % quarters)