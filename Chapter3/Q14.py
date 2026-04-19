card=input("Enter the card notation: ")
if card[-1]=="S":
    suit="Spades"
elif card[-1]=="C":
    suit="Clubs"
elif card[-1]=="H":
    suit="Hearts"
elif card[-1]=="D":
    suit="Diamonds"
if card[:-1]=="A":
    value="Ace"
elif card[:1]=="2":
    value="2"
elif card[:1]=="3":
    value="3"
elif card[:1]=="4":
    value="4"
elif card[:1]=="5":
    value="5"
elif card[:1]=="6":
    value="6"
elif card[:1]=="7":
    value="7"
elif card[:1]=="8":
    value="8"
elif card[:1]=="9":
    value="9"
elif card[:1]=="10":
    value="10"
elif card[:1]=="J":
    value="Jack"
elif card[:1]=="Q":
    value="Queen"
elif card[:1]=="K":
    value="King"
print("The card is",value,"of",suit)