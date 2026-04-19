syllables=("A","E","I","O","U","Y","a","e","i","o","u","y")
word=input("Enter any word: ")
count=0
ch=0
while ch<len(word)-1:
    if word[ch] in syllables and word[ch+1] in syllables:
        count+=1
        ch+=1
    elif word[ch] in syllables:
        count+=1
    ch+=1
if not (word[-1] in ("E","e")) and (word[-1] in syllables):
    count+=1
if count==0:
    count+=1
print("Number of Syllables: ",count)