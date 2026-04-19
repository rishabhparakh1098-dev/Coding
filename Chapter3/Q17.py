string=input("Enter a string: ")
if string.isdigit()==True:
    print("This string contains only digits.")
elif string.isalpha()==True:
    print("This string contains only letters.")
elif string.isupper()==True:
    print("This string contains only uppercase letters.")
elif string.islower()==True:
    print("This string contains only lowercase letters.")
elif string.isalnum()==True:
    print("This string contains only letters and digits.")
if string[0].isupper()==True:
    print("This string starts with an uppercase letter.")
if string.endswith(".")==True:
    print("This string ends with a period.")