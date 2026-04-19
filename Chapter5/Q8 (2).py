from random import randint
def scramble(word):
    x=randint(1,(len(word)-2))
    y=x+1
    return word[:x]+word[y]+word[x]+word[y+1:]
    



word=input("Enter any word: ")
scrambled_word=scramble(word)
print(scrambled_word)