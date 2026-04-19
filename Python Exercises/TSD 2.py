# Write a program to input your friends’ names and their Phone Numbers 
# and store them in the dictionary as the key-value pair.
# Perform the following operations on the dictionary: 
# a) Display the name and phone number of all your friends
# b) Add a new key-value pair in this dictionary and display the modified dictionary
# c) Delete a particular friend from the dictionary 
# d) Modify the phone number of an existing friend
# e) Check if a friend is present in the dictionary or not 
# f) Display the dictionary in sorted order of names

# a

N=int(input("Enter number of friends: "))
a=0
contacts={}
while a<N:
    names=(input("Enter name of friend: "))
    phone_no=(input("Enter phone number of friend: "))
    contacts[names]=phone_no
    a+=1
print(contacts)

# b

add_name=(input("Enter name of friend to be added: "))
add_phone=(input("Enter phone number of friend: "))
contacts[add_name]=add_phone
print(contacts)

# c

rem_name=(input("Enter name of friend to be removed: "))
contacts.pop(rem_name)
print(contacts)

# d

modifying_name=(input("Enter name of friend whose contact is to be modified: "))
contacts[modifying_name]=input("Enter the modified contact number: ")
print(contacts)

# e

check_name=(input("Enter name of friend you wish to know if included: "))
if check_name in contacts:
    print("This friend is present in your contacts.")
else:
    print("This friend is not present in your contacts.")

# f

contacts=dict(sorted(contacts.items()))
print(contacts)