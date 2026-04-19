converting_unit=input("Enter the unit to be converted from: ")
converted_unit=input("Enter the unit to be converted to: ")
converting_value=float(input("Enter the value: "))
if ((converting_unit=="ml" or converting_unit=="l" or converting_unit=="fl.oz" or converting_unit=="gal") and (converted_unit=="ml" or converted_unit=="l" or converted_unit=="fl.oz" or converted_unit=="gal")) or ((converting_unit=="g" or converting_unit=="kg" or converting_unit=="oz" or converting_unit=="lb") and (converted_unit=="g" or converted_unit=="kg" or converted_unit=="oz" or converted_unit=="lb")) or ((converting_unit=="mm" or converting_unit=="cm" or converting_unit=="m" or converting_unit=="km" or converting_unit=="in" or converting_unit=="ft" or converting_unit=="mi") and (converted_unit=="mm" or converted_unit=="cm" or converted_unit=="m" or converted_unit=="km" or converted_unit=="in" or converted_unit=="ft" or converted_unit=="mi")):
    if converting_unit=="l" and converted_unit=="ml":
        converted_value=converting_value*1000
    elif converting_unit=="ml" and converted_unit=="l":
        converted_value=converting_value/1000
    elif converting_unit=="fl. oz" and converted_unit=="gal":
        converted_value=converting_value/128
    elif converting_unit=="gal" and converted_unit=="fl. oz":
        converted_value=converting_value*128
    elif converting_unit=="ml" and converted_unit=="fl.oz":
        converted_value=converting_value/29.574
    elif converting_unit=="fl. oz" and converted_unit=="ml":
        converted_value=converting_value*29.574
    elif converting_unit=="l" and converted_unit=="fl. oz":
        converted_value=converting_value/0.029574
    elif converting_unit=="fl. oz" and converted_unit=="l":
        converted_value=converting_value*0.029574
    elif converting_unit=="ml" and converted_unit=="gal":
        converted_value=converting_value/3785.412
    elif converting_unit=="gal" and converted_unit=="ml":
        converted_value=converting_value*3785.412
    elif converting_unit=="l" and converted_unit=="gal":
        converted_value=converting_value/3.875412
    elif converting_unit=="gal" and converted_unit=="l":
        converted_value=converting_value*3.875412
    elif converting_unit=="kg" and converted_unit=="g":
        converted_value=converting_value/1000
    elif converting_unit=="g" and converted_unit=="kg":
        converted_value=converting_value*1000
    elif converting_unit=="lb" and converted_unit=="oz":
        converted_value=converting_value*16
    elif converting_unit=="oz" and converted_unit=="lb":
        converted_value=converting_value/16
    elif converting_unit=="kg" and converted_unit=="oz":
        converted_value=converting_value*35.274
    elif converting_unit=="oz" and converted_unit=="kg":
        converted_value=converting_value/35.274
    elif converting_unit=="g" and converted_unit=="oz":
        converted_value=converting_value*0.035274
    elif converting_unit=="oz" and converted_unit=="g":
        converted_value=converting_value/0.035274
    elif converting_unit=="kg" and converted_unit=="lb":
        converted_value=converting_value**2.205
    elif converting_unit=="lb" and converted_unit=="kg":
        converted_value=converting_value/2.205
    elif converting_unit=="g" and converted_unit=="lb":
        converted_value=converting_value*0.002205
    elif converting_unit=="lb" and converted_unit=="g":
        converted_value=converting_value/0.002205
    elif converting_unit=="mm" and converted_unit=="cm":
        converted_value=converting_value/10
    elif converting_unit=="cm" and converted_unit=="mm":
        converted_value=converting_value*10
    elif converting_unit=="cm" and converted_unit=="m":
        converted_value=converting_value/100
    elif converting_unit=="m" and converted_unit=="cm":
        converted_value=converting_value*100
    elif converting_unit=="m" and converted_unit=="km":
        converted_value=converting_value/1000
    elif converting_unit=="km" and converted_unit=="m":
        converted_value=converting_value*1000
    elif converting_unit=="mm" and converted_unit=="m":
        converted_value=converting_value/1000
    elif converting_unit=="m" and converted_unit=="mm":
        converted_value=converting_value*1000
    elif converting_unit=="mm" and converted_unit=="km":
        converted_value=converting_value/1000000
    elif converting_unit=="km" and converted_unit=="mm":
        converted_value=converting_value*1000000
    elif converting_unit=="cm" and converted_unit=="km":
        converted_value=converting_value/100000
    elif converting_unit=="km" and converted_unit=="cm":
        converted_value=converting_value*100000
    elif converting_unit=="in" and converted_unit=="ft":
        converted_value=converting_value/12
    elif converting_unit=="ft" and converted_unit=="in":
        converted_value=converting_value*12
    elif converting_unit=="ft" and converted_unit=="mi":
        converted_value=converting_value/5280
    elif converting_unit=="mi" and converted_unit=="ft":
        converted_value=converting_value*5280
    elif converting_unit=="in" and converted_unit=="mi":
        converted_value=converting_value/63360
    elif converting_unit=="mi" and converted_unit=="in":
        converted_value=converting_value*63360
    elif converting_unit=="in" and converted_unit=="mm":
        converted_value=converting_value*25.4
    elif converting_unit=="mm" and converted_unit=="in":
        converted_value=converting_value/25.4
    elif converting_unit=="in" and converted_unit=="cm":
        converted_value=converting_value*2.54
    elif converting_unit=="cm" and converted_unit=="in":
        converted_value=converting_value/2.54
    elif converting_unit=="in" and converted_unit=="m":
        converted_value=converting_value*0.0254
    elif converting_unit=="m" and converted_unit=="in":
        converted_value=converting_value/0.0254
    elif converting_unit=="in" and converted_unit=="km":
        converted_value=converting_value*0.0000254
    elif converting_unit=="km" and converted_unit=="in":
        converted_value=converting_value/0.0000254
    elif converting_unit=="ft" and converted_unit=="mm":
        converted_value=converting_value*304.8
    elif converting_unit=="mm" and converted_unit=="ft":
        converted_value=converting_value/304.8
    elif converting_unit=="ft" and converted_unit=="cm":
        converted_value=converting_value*30.48
    elif converting_unit=="cm" and converted_unit=="ft":
        converted_value=converting_value/30.48
    elif converting_unit=="ft" and converted_unit=="m":
        converted_value=converting_value*0.3048
    elif converting_unit=="m" and converted_unit=="ft":
        converted_value=converting_value/0.3048
    elif converting_unit=="ft" and converted_unit=="km":
        converted_value=converting_value*0.0003048
    elif converting_unit=="km" and converted_unit=="ft":
        converted_value=converting_value/0.0003048
    elif converting_unit=="mi" and converted_unit=="mm":
        converted_value=converting_value*1609344
    elif converting_unit=="mm" and converted_unit=="mi":
        converted_value=converting_value/1609344
    elif converting_unit=="mi" and converted_unit=="cm":
        converted_value=converting_value*160934.4
    elif converting_unit=="cm" and converted_unit=="mi":
        converted_value=converting_value/160934.4
    elif converting_unit=="mi" and converted_unit=="m":
        converted_value=converting_value*1609.344
    elif converting_unit=="m" and converted_unit=="mi":
        converted_value=converting_value/1609.344
    elif converting_unit=="mi" and converted_unit=="km":
        converted_value=converting_value*1.609344
    elif converting_unit=="km" and converted_unit=="mi":
        converted_value=converting_value/1.609344
    print(converting_value,converting_unit,"=",converted_value,converted_unit)
else:
    print("Invalid Input")