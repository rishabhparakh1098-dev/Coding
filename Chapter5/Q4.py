def middle(x):
    if len(x)%2!=0:
        return x[int((len(x)-1)/2)]
    elif len(x)%2==0:
        return x[int((len(x)/2)-1)]+x[int(len(x)/2)]
string=input("Enter any string:")
mid=middle(string)
print(mid)