word=str(input("Enter any word: "))
f=0
d=1
s=f+d
while d<=(len(word)):
    while s<=(len(word)):
        print(word[f:s])
        f+=1
        s=f+d
    d+=1
    f=0
    s=f+d