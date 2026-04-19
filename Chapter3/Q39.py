attempt1=int(input("Welcome to our ATM, Please enter your PIN: "))
if attempt1==1234:
    print("Your PIN is correct.")
else:
    print("Your PIN is incorrect. Please try again.")
    attempt2=int(input("Please enter your PIN: "))
    if attempt2==1234:
        print("Your PIN is correct.")
    else:
        print("Your PIN is incorrect. Please try again.")
        attempt3=int(input("Please enter your PIN: "))
        if attempt3==1234:
            print("Your PIN is correct.")
        else:
            print("Your bank card is blocked. Please approach our branches for further assistance.")