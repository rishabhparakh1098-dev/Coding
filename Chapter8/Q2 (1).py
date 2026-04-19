
filename = input('Enter any file name: ')

with open(filename,'r') as f:
    content = f.read()    
    
# print(content)
listOfWords = content.split()

# print(listOfWords)

delimiter = ':.,()-'

words=[]

for word in listOfWords:
    if "'" in word:
        word = word[:word.find("'")]
    if word[0] in delimiter:
        word = word[1:] # remove the first delimiter
    if word[-1] in delimiter:
        word = word[:-1] # remove the last delimiter
    if '-' in word:
        wl = word.split('-')
        for w in wl:
            if w.isalpha():
                words.append(w)
    elif word.isalpha():
            words.append(word)
ref=0
pos=0
count=0
while pos<=(len(words)-1):
    if words[pos]==words[ref]:
        count+=1
        words[pos].remove()
    pos+=1