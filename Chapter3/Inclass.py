# # Write a program in python, Input the percentage and print the grade as per given condition:

# 	Percentage marks	Grade
# 	Marks >= 85	          A
# 	Marks >= 75	          B
# 	Marks >= 60	          C
# 	Marks >= 45	          D
# 	Otherwise	          F
	
# Your program will print the appropriate messages.
x=float(input("Enter your mark as a percentage: "))
if x>=85:
    print("Your Grade is A")
elif x>=75:
    print("Your Grade is B")
elif x>=60:
    print("Your Grade is C")
elif x>=45:
    print("Your Grade is D")
else:
    print("Your Grade is F")