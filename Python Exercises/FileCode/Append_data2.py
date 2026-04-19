# WAP in Python to create a txt file which store roll number, name, email, mobile number, 
# address of students.
# WAP in Python to input name of student and print the mobile number of the student.

studentList=[]
while True:
    roll_no=input("Enter any student's roll number: ")
    name=input("Enter the student's name: ")
    email=input("Enter the student's e-mail address: ")
    mobile_no=input("Entere the student's mobile number: ")
    address=input("Enter the student's address: ")
    studentList.append(roll_no+" "+name+" "+email+" "+mobile_no+" "+address+"\n")
    ch=input("Press 'N' or 'n' to stop, and 'Y' or 'y' to continue: ")
    if ch in ('N','n'):
        break
fileName=input("Enter file name: ")
fileObject=open('../Python Exercises/DataFiles/'+fileName,'a+')
fileObject.writelines(studentList)
fileObject.close()