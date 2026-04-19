def countVowels(string):
    pos=0
    vowel=0
    while pos<=(len(string)-1):
        if string[pos]=="a" or string[pos]=="e" or string[pos]=="i" or string[pos]=="o" or string[pos]=="u" or string[pos]=="A" or string[pos]=="E" or string[pos]=="I" or string[pos]=="O" or string[pos]=="U":
            vowel+=1
        pos+=1
    return vowel
string=input("Enter any string: ")
no_of_vowels=countVowels(string)
if no_of_vowels==1:
    print("There is",no_of_vowels,"vowel in this string.")
else:
    print("There are",no_of_vowels,"vowel(s) in this string.")