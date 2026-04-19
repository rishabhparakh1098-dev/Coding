#a
def firstDigit(n):
    if str(n).isdigit():
        return str(n)[0]
    else:
        print(f'{n} is not an integer value.')
        return None
#b
def lastDigit(n):
    if str(n).isdigit:
        return str(n)[-1]
    else:
        print(f'{n} is not an integer value.')
        return None
#c
def digits(n):
    if str(n).isdigit:
        return len(str(n))
    else:
        print(f'{n} is not an integer value.')
        return None
n=int(input("Enter any integer: "))
first=firstDigit(n)
last=lastDigit(n)
no_of_digits=digits(n)
print("The first digit is",first)
print("The last digit is",last)
print("The number of digits is",no_of_digits)