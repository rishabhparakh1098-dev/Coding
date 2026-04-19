def scramble(word):
    from random import randint
    x=randint(1,(len(word)-3))
    y=x+1
    word.insert(y+1,word[x])
    word.pop(x)
word=input("Enter any word: ")
scrambled_word=scramble(word)
print(scrambled_word)