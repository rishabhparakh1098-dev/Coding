fileName=input("Enter the name of the file: ")
fileObject=open('../Python Exercises/DataFiles/'+fileName,'r')
data=fileObject.read()
print(data)
fileObject.close()
# n=0
# while n<=-1:
#     if n+4==" " or n+4=="." or n+4==""