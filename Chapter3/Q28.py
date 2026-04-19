positive_integer=input("Enter a positive integer between 1 to 3999: ")
if int(positive_integer[len(positive_integer)-1])==0:
    roman_ones=""
elif int(positive_integer[len(positive_integer)-1])==1:
    roman_ones="I"
elif int(positive_integer[len(positive_integer)-1])==2:
    roman_ones="II"
elif int(positive_integer[len(positive_integer)-1])==3:
    roman_ones="III"
elif int(positive_integer[len(positive_integer)-1])==4:
    roman_ones="VI"
elif int(positive_integer[len(positive_integer)-1])==5:
    roman_ones="V"
elif int(positive_integer[len(positive_integer)-1])==6:
    roman_ones="VI"
elif int(positive_integer[len(positive_integer)-1])==7:
    roman_ones="VII"
elif int(positive_integer[len(positive_integer)-1])==8:
    roman_ones="VIII"
elif int(positive_integer[len(positive_integer)-1])==9:
    roman_ones="IX"
if int(positive_integer[len(positive_integer)-2])==0:
    roman_tens=""
elif int(positive_integer[len(positive_integer)-2])==1:
    roman_tens="X"
elif int(positive_integer[len(positive_integer)-2])==2:
    roman_tens="XX"
elif int(positive_integer[len(positive_integer)-2])==3:
    roman_tens="XXX"
elif int(positive_integer[len(positive_integer)-2])==4:
    roman_tens="XL"
elif int(positive_integer[len(positive_integer)-2])==5:
    roman_tens="L"
elif int(positive_integer[len(positive_integer)-2])==6:
    roman_tens="LX"
elif int(positive_integer[len(positive_integer)-2])==7:
    roman_tens="LXX"
elif int(positive_integer[len(positive_integer)-2])==8:
    roman_tens="LXXX"
elif int(positive_integer[len(positive_integer)-2])==9:
    roman_tens="XC"
if int(positive_integer[len(positive_integer)-3])==0:
    roman_hundreds=""
elif int(positive_integer[len(positive_integer)-3])==1:
    roman_hundreds="C"
elif int(positive_integer[len(positive_integer)-3])==2:
    roman_hundreds="CC"
elif int(positive_integer[len(positive_integer)-3])==3:
    roman_hundreds="CCC"
elif int(positive_integer[len(positive_integer)-3])==4:
    roman_hundreds="CD"
elif int(positive_integer[len(positive_integer)-3])==5:
    roman_hundreds="D"
elif int(positive_integer[len(positive_integer)-3])==6:
    roman_hundreds="DC"
elif int(positive_integer[len(positive_integer)-3])==7:
    roman_hundreds="DCC"
elif int(positive_integer[len(positive_integer)-3])==8:
    roman_hundreds="DCCC"
elif int(positive_integer[len(positive_integer)-3])==9:
    roman_hundreds="CM"
if int(positive_integer[len(positive_integer)-4])==0:
    roman_thousands=""
elif int(positive_integer[len(positive_integer)-4])==1:
    roman_thousands="M"
elif int(positive_integer[len(positive_integer)-4])==2:
    roman_thousands="MM"
elif int(positive_integer[len(positive_integer)-4])==3:
    roman_thousands="MMM"
roman_numeral=roman_thousands+roman_hundreds+roman_tens+roman_ones
print("The number in Roman Numerals is ",roman_numeral,".",sep="")