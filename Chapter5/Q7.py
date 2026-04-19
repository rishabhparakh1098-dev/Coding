def countWords(string):
    if string=="":
        words=0
    else:
        pos=0
        words=1
        while pos<=(len(string)-1):
            if string[pos]==" ":
                words+=1
            pos+=1
    return words
string=input("Enter any string: ")
no_of_words=countWords(string)
if no_of_words==1:
    print("There is",no_of_words,"word in this string.")
else:
    print("There are",no_of_words,"words in this string.")