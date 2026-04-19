input_value=input("Enter any value (Enter Q to Quit): ")
first=True
if input_value=="Q" and first==True:
    print("No input provided, hence no minimum can be found.")
else:
    while input_value!="Q":
        value=float(input_value)
        if first==True:
            minimum=value
            first=False
        elif value<minimum:
            minimum=value
        input_value=input("Enter any value (Enter Q to Quit): ")
    print("The minimum value is ",minimum,".",sep="")