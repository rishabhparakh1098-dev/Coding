birthday=input("Enter your birthday (DD/MM): ")
day=(int(birthday[0])*10)+(int(birthday[1])*1)
month=(int(birthday[3])*10)+(int(birthday[4]*1))
if (month==3 and 21<=day<=31) or (month==4 and 1<=day<=19):
    astrological_sign="Aries"
elif (month==4 and 20<=day<=30) or (month==5 and 1<=day<=20):
    astrological_sign="Taurus"
elif (month==5 and 21<=day<=31) or (month==6 and 1<=day<=21):
    astrological_sign="Gemini"
elif (month==6 and 22<=day<=30) or (month==7 and 1<=day<=22):
    astrological_sign="Cancer"
elif (month==7 and 23<=day<=31) or (month==8 and 1<=day<=22):
    astrological_sign="Leo"
elif (month==8 and 23<=day<=31) or (month==9 and 1<=day<=22):
    astrological_sign="Virgo"
elif (month==9 and 23<=day<=30) or (month==10 and 1<=day<=23):
    astrological_sign="Libra"
elif (month==10 and 24<=day<=31) or (month==11 and 1<=day<=21):
    astrological_sign="Scorpius"
elif (month==11 and 22<=day<=30) or (month==12 and 1<=day<=21):
    astrological_sign="Sagittarius"
elif (month==12 and 22<=day<=31) or (month==1 and 1<=day<=19):
    astrological_sign="Capricornus"
elif (month==1 and 20<=day<=31) or (month==2 and 1<=day<=18):
    astrological_sign="Aquarius"
elif (month==2 and 19<=day<=29) or (month==3 and 1<=day<=20):
    astrological_sign="Pisces"
print("Your Astrological Sign is ",astrological_sign,".",sep="")