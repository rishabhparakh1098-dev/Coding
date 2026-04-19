userno=input("Enter a number between 1,000 and 999,999: ")
firstdigit=userno[len(userno)-7]
seconddigit=userno[len(userno)-6]
thirddigit=userno[len(userno)-5]
fourthdigit=userno[len(userno)-3]
fifthdigit=userno[len(userno)-2]
sixthdigit=userno[len(userno)-1]
result=(int(firstdigit)*100000)+(int(seconddigit)*10000)+(int(thirddigit)*1000)+(int(fourthdigit)*100)+(int(fifthdigit)*10)+(int(sixthdigit)*1)
print("The number is ", result)