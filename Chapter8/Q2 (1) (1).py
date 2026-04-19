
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
 
di={}

for word in words:
    word = word.lower()
    if word in di:
        di[word] = di[word] + 1
    else:
        di[word] = 1

print(di)

with open('./DataFiles/freqOfWords.txt', 'w') as f:
    for word,freq in di.items():
        f.write(word+":"+str(freq)+"\n")
        

        
        
    