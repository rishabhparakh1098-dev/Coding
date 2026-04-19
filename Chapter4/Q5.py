n=0
value=0
total_value=value
average_value=0
max_value=value
min_value=value
range_value=max_value-min_value
input_value=input("Enter a floating point value (Enter Q to quit): ")
while input_value!="Q":
    n+=1
    value=float(input_value)
    total_value+=value
    average_value=total_value/n
    if value>max_value:
        max_value=value
    if min_value==0 or value<min_value:
        min_value=value
    range_value=max_value-min_value
    input_value=input("Enter a floating point value (Enter Q to quit): ")
print("The average value is %.2f"%average_value,".",sep="")
print("The maximum value is ",max_value,".",sep="")
print("The minimum value is ",min_value,".",sep="")
print("The range of values is %.2f"%range_value,".",sep="")