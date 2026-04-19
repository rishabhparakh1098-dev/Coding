initial_balance_savings=float(input("Enter the Initial Balance in your Savings Account (in $): "))
initial_balance_checking=float(input("Enter the Initial Balance in you Checking Account (in $): "))
if initial_balance_savings<0 or initial_balance_checking<0:
    print("Invalid Input.")
else:
    transaction=input("Enter Type of Transaction (Deposit, Withdrawal, or Transfer): ")
    account=input("Enter Type of Account (Savings or Checking): ")
    amount=float(input("Enter the Amount for the Transaction (in $): "))
    if transaction=="Deposit":
        if account=="Savings":
            final_balance_savings=initial_balance_savings+amount
            if final_balance_savings<0:
                print("Invalid Input.")
            else:
                print("The Final Balance in your Savings Account is $%.2f"%final_balance_savings,".",sep="")
        elif account=="Checking":
            final_balance_checking=initial_balance_checking+amount
            if final_balance_checking<0:
                print("Invalid Input.")
            else:
                print("The Final Balance in your Checking Account is $%.2f"%final_balance_checking,".",sep="")
    elif transaction=="Withdrawal":
        if account=="Savings":
            final_balance_savings=initial_balance_savings-amount
            if final_balance_savings<0:
                print("Invalid Input.")
            else:
                print("The Final Balance in your Savings Account is $%.2f"%final_balance_savings,".",sep="")
        elif account=="Checking":
            final_balance_checking=initial_balance_checking-amount
            if final_balance_checking<0:
                print("Invalid Input.")
            else:
                print("The Final Balance in your Checking Account is $%.2f"%final_balance_checking,".",sep="")
    elif transaction=="Transfer":
        if account=="Savings":
            final_balance_savings=initial_balance_savings-amount
            if final_balance_savings<0:
                print("Invalid Input.")
            else:
                print("The Final Balance in your Savings Account is $%.2f"%final_balance_savings,".",sep="")
        elif account=="Checking":
            final_balance_checking=initial_balance_checking-amount
            if final_balance_checking<0:
                print("Invalid Input.")
            else:
                print("The Final Balance in your Checking Account is $%.2f"%final_balance_checking,".",sep="")