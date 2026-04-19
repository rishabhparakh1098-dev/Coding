#2a
min_value=0
max_value=0
value=0
input_value=input("Enter any number (Type 'Q' to exit the program - inputs are 0 by default): ")
while input_value!="Q":
    value=int(input_value)
    if value<min_value:
        min_value=value
    if value>max_value:
        max_value=value
    input_value=input("Enter any number (Type 'Q' to exit the program): ")
print("The smallest input is ",min_value," and the largest input is ",max_value,".",sep="")
#2b
odd_no=0
even_no=0
value=0
input_value=input("Enter any number (Type 'Q' to exit the program - counts are 0 by default): ")
while input_value!="Q":
    value=int(input_value)
    if value%2==0:
        even_no=even_no+1
    elif value%2!=0:
        odd_no=odd_no+1
    input_value=input("Enter any number (Type 'Q' to exit the program): ")
print("The number of odd inputs are ",odd_no," and the number of even inputs are ",even_no,".",sep="")
#2c
value=0
output=0
input_value=input("Enter any number (Type 'Q' to exit the program - output is 0 by default): ")
while input_value!="Q" and int(input_value)>0:
    value=int(input_value)
    output=output+(value//(10**(len(input_value)-1)))
    print(output,end=" ")
    value=(value%(10**(len
    (input_value)-1)))
    input_value=str(value)
#2d
value=0
output=0
input_value=input("\nEnter any number (Type 'Q' to exit the program - output is 0 by default): ")
value=int(input_value)
position=0
digit=input_value[position]
count=0
while input_value!="Q" and position<=(len(input_value)-2):
    previous=digit
    position=position+1
    digit=input_value[position]
    if previous==digit and count==0:
        print(digit,end=" ")
        count+=1
    elif previous==digit and count>0:
        count+=1
    else:
        count=0