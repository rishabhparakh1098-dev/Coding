from random import randint
word=str(input("Enter any string: "))
pos=0
while pos<=(len(word)-1):
    i=randint(0,(len(word)-3))
    j=randint((i+1),(len(word)-2))
    pos+=1
new_word=word[0:i]+word[j]+word[(i+1):j]+word[i]+word[j+1:]
print(new_word)