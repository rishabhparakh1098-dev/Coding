def repeat(string,n,delim):
    return (((string+delim)*(n-1))+string)
string=str(input("Enter the string object: "))
n=int(input("Enter the number of repititions: "))
delim=str(input("Enter the separating variable: "))
repitition=repeat(string,n,delim)
print(repitition)