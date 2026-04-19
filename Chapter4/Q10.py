word=str(input("Enter any word: "))
pos=0
vowels=0
while pos<=(len(word)-1):
    if word[pos]=="A" or word[pos]=="E" or word[pos]=="I" or word[pos]=="O" or word[pos]=="U" or word[pos]=="Y" or word[pos]=="a" or word[pos]=="e" or word[pos]=="i" or word[pos]=="o" or word[pos]=="u" or word[pos]=="y":
        vowels+=1
    pos+=1
print("The number of vowels is/are ",vowels,".",sep="")