word=str(input("Enter any word: "))
pos=0
new_word=""
while pos<=(len(word)-1):
    new_word+=word[(len(word)-1)-pos]
    pos+=1
print(new_word)