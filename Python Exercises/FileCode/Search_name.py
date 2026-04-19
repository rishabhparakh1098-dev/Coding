fileName=input("Enter file name: ")
fileObject=open('../Python Exercises/DataFiles/'+fileName,'r')
studentList=fileObject.readlines()
search_name=input("Enter the student's name whose mobile number you wish to search: ")
found=False
for student in studentList:
    studentli=student.split()
    if search_name==studentli[1]:
        print("Mobile No.:",studentli[3])
        found=True
        break
if not found:
    print("The student is not present in the file.")
fileObject.close()