# WAP to create a file called employee.txt, it contains emp_id, emp_name, address, mobileNum, email. 
# Write functions to add/append record in the file, read records from the file, 
# remove record from the file by using emp_id, search record from the file by entering employee id, 
# Update the record of an employee by entering an emp_id.


# 	1. Add/append 
# 	2. Display all records
# 	3. Remove a record
# 	4. Search a record
# 	5. Update a record
# 	0. Exit
# Enter your choice: 

def add_employee():
    employeeList=[]
    while True:
        emp_id=input("Enter employee's identification number: ")
        emp_name=input("Enter the employee's name: ")
        email=input("Enter the employee's e-mail address: ")
        mobileNum=input("Enter the employee's mobile number: ")
        address=input("Enter the employee's address: ")
        employeeList.append(emp_id+" "+emp_name+" "+email+" "+mobileNum+" "+address+"\n")
        ch=input("Press 'N' or 'n' to stop, and 'Y' or 'y' to continue: ")
        if ch in ('N','n'):
            break
    fileName=input("Enter file name: ")
    fileObject=open('../Python Exercises/DataFiles/'+fileName,'a+')
    fileObject.writelines(employeeList)
    fileObject.close()

def display_employees():
    fileName=input("Enter file name: ")
    fileObject=open('../Python Exercises/DataFiles/'+fileName,'r')
    employeeList=fileObject.readlines()
    for employee in employeeList:
        employeeli=employee.split()
        print("Identification Number:",employeeli[0])
        print("Name:",employeeli[1])
        print("E-mail:",employeeli[2])
        print("Mobile No.:",employeeli[3])
        print("Address:",employeeli[4])
    fileObject.close()

def remove_employee():
    fileName=input("Enter file name: ")
    fileObject=open('../Python Exercises/DataFiles/'+fileName,'r')
    employeeList=fileObject.readlines()
    remove_id=input("Enter the employee's identification number whose records you wish to remove: ")
    found=False
    index=0
    for employee in employeeList:
        employeeli=employee.split()
        if remove_id==employeeli[0]:
            print("Deleted Record: ",employeeList.pop(index))
            found=True
            break
        index+=1    
    fileObject.close()
    if not found:
        print("The employee is not present in the records.")
    else:
        fileObject=open('../Python Exercises/DataFiles/'+fileName,'w')
        fileObject.writelines(employeeList)
        fileObject.close()

def search_employee():
    fileName=input("Enter file name: ")
    fileObject=open('../Python Exercises/DataFiles/'+fileName,'r')
    employeeList=fileObject.readlines()
    search_id=input("Enter the employee's identification number whose records you wish to search: ")
    found=False
    for employee in employeeList:
        employeeli=employee.split()
        if search_id==employeeli[0]:
            print("Identification Number:",employeeli[0])
            print("Name:",employeeli[1])
            print("E-mail:",employeeli[2])
            print("Mobile No.:",employeeli[3])
            print("Address:",employeeli[4])
            found=True
            break
    if not found:
        print("The employee is not present in the records.")
    fileObject.close()

def update_employee():
    fileName=input("Enter file name: ")
    fileObject=open('../Python Exercises/DataFiles/'+fileName,'r')
    employeeList=fileObject.readlines()
    update_id=input("Enter the employee's identification number whose records you wish to update: ")
    found=False
    index=0
    for employee in employeeList:
        employeeli=employee.split()
        if update_id==employeeli[0]:
            employeeList.pop(index)
            update_field=input("Enter the field to be updated (Employee ID, Employee Name, Employee E-mail, Employee Mobile Number, or Employee Address): ")
            if update_field=="Employee ID":
                employeeli[0]=input("Enter New Employee Identification Number: ")
            elif update_field=="Employee Name":
                employeeli[1]=input("Enter New Employee Name: ")
            elif update_field=="Employee E-mail":
                employeeli[2]=input("Enter New Employee E-Mail: ")
            elif update_field=="Employee Mobile Number":
                employeeli[3]=input("Enter New Employee Mobile Number: ")
            elif update_field=="Employee Address":
                employeeli[4]=input("Enter New Employee Address: ")
            else:
                print("Invalid Field input")
            print(employeeli)
            employeeList.append(' '.join(employeeli))
            found=True
            break
        index+=1
    fileObject.close()
    if not found:
        print("The employee is not present in the records.")
    else:
        fileObject=open('../Python Exercises/DataFiles/'+fileName,'w')
        fileObject.writelines(employeeList)
        fileObject.close()

def menu():
    print("Enter 1 to Add an Employee Record")
    print("Enter 2 to Display All Records")
    print("Enter 3 to Remove an Employee Record")
    print("Enter 4 to Search for an Employee Record")
    print("Enter 5 to Update an Employee Record")
    print("Enter 0 to Exit the menu")
    
def main():
    while True:
        menu()
        ch=int(input("\nEnter your choice: "))

        match(ch):
            case 1:
                add_employee()
            case 2:
                display_employees()
            case 3:
                remove_employee()
            case 4:
                search_employee()
            case 5:
                update_employee()
            case 0:
                print("Thank you for using the Employee Mangement System.")
                return
            case _:
                print("Wrong Choice")

main()