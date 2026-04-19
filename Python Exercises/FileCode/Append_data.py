fruitList=[]
while True:
    fruit=input("Enter any fruit name: ")
    fruitList.append(fruit+'\n')
    ch=input("Press 'N' or 'n' to stop, and 'Y' or 'y' to continue: ")
    if ch in ('N','n'):
        break
fileName=input("Enter file name: ")
fileObject=open('../Python Exercises/DataFiles/'+fileName,'a+')
fileObject.writelines(fruitList)
fileObject.close()