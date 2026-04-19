fileName=input("Enter file name: ")
fileObject=open('../Python Exercises/DataFiles/'+fileName,'r')
fruitList=fileObject.readlines()
search_fruit=input("Enter the fruit you wish to search: ")
if search_fruit+'\n' in fruitList:
    print("The fruit is present in the file.")
else:
    print("The fruit is not present in the file.")
fileObject.close()