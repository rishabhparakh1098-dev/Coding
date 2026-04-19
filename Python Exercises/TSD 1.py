# Q1. Write a program to read email ID of N number of students and store them in a tuple.
# Create two new tuples, one to store the user name from the email id. 
# And second to store the domain name from the email id. 
# Print all 3 tuples at the end of the program.

N=int(input("Enter the number of students: "))
a=0
email=[]
user_name=[]
domain_name=[]
while a<N:
    email.append(input("Enter your e-mail: "))
    user_name.append(email[a][:email[a].index("@")])
    domain_name.append(email[a][(email[a].index("@"))+1:])
    a+=1
email=tuple(email)
user_name=tuple(user_name)
domain_name=tuple(domain_name)
print("Emails:",email)
print("User names:",user_name)
print("Domain names:",domain_name)