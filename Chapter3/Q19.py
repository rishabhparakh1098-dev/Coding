letter=input("Enter any letter: ")
if letter.isalpha()==True and len(letter)==1:
    if ("a" in letter or "e" in letter or "i" in letter or "o" in letter or "u" in letter or "A" in letter or "E" in letter or "I" in letter or "O" in letter or "U" in letter):
        print("The letter is a vowel.")
    else:
        print("The letter is a consonant.")
else:
    print("Invalid input")