taxable_income=float(input("Enter your taxable income (in $): "))
marital_status=input("Enter your marital status (Single / Married filling Separately / Head of Household / Married filling Jointly): ")
if marital_status=="Single":
    if taxable_income<=11000:
        tax=(taxable_income*0.1)
    elif 11000<taxable_income<=44725:
        tax=((taxable_income-11000)*0.12)+(11000*0.1)
    elif 44725<taxable_income<=95375:
        tax=((taxable_income-44725)*0.22)+((44725-11000)*0.12)+(11000*0.1)
    elif 95375<taxable_income<=182100:
        tax=((taxable_income-95375)*0.24)+((95375-44725)*0.22)+((44725-11000)*0.12)+(11000*0.1)    
    elif 182100<taxable_income<=231250:
        tax=((taxable_income-182100)*0.32)+((182100-95375)*0.24)+((95375-44725)*0.22)+((44725-11000)*0.12)+(11000*0.1) 
    elif 231250<taxable_income<=578125:
        tax=((taxable_income-231250)*0.35)+((231250-182100)*0.32)+((182100-95375)*0.24)+((95375-44725)*0.22)+((44725-11000)*0.12)+(11000*0.1) 
    elif taxable_income>578125:
        tax=((taxable_income-578125)*0.37)+((578125-231250)*0.35)+((231250-182100)*0.32)+((182100-95375)*0.24)+((95375-44725)*0.22)+((44725-11000)*0.12)+(11000*0.1) 
elif marital_status=="Married filling Separately":
    if taxable_income<=11000:
        tax=(taxable_income*0.1)
    elif 11000<taxable_income<=44725:
        tax=((taxable_income-11000)*0.12)+(11000*0.1)
    elif 44725<taxable_income<=95375:
        tax=((taxable_income-44725)*0.22)+((44725-11000)*0.12)+(11000*0.1)
    elif 95375<taxable_income<=182100:
        tax=((taxable_income-95375)*0.24)+((95375-44725)*0.22)+((44725-11000)*0.12)+(11000*0.1)    
    elif 182100<taxable_income<=231250:
        tax=((taxable_income-182100)*0.32)+((182100-95375)*0.24)+((95375-44725)*0.22)+((44725-11000)*0.12)+(11000*0.1) 
    elif 231250<taxable_income<=346875:
        tax=((taxable_income-231250)*0.35)+((231250-182100)*0.32)+((182100-95375)*0.24)+((95375-44725)*0.22)+((44725-11000)*0.12)+(11000*0.1) 
    elif taxable_income>346875:
        tax=((taxable_income-346875)*0.37)+((346875-231250)*0.35)+((231250-182100)*0.32)+((182100-95375)*0.24)+((95375-44725)*0.22)+((44725-11000)*0.12)+(11000*0.1) 
elif marital_status=="Head of Household":
    if taxable_income<=15700:
        tax=(taxable_income*0.1)
    elif 15700<taxable_income<=59850:
        tax=((taxable_income-15700)*0.12)+(15700*0.1)
    elif 59850<taxable_income<=95350:
        tax=((taxable_income-59850)*0.22)+((59850-15700)*0.12)+(15700*0.1)
    elif 95350<taxable_income<=182100:
        tax=((taxable_income-95350)*0.24)+((95350-59850)*0.22)+((59850-15700)*0.12)+(15700*0.1)    
    elif 182100<taxable_income<=231250:
        tax=((taxable_income-182100)*0.32)+((182100-95350)*0.24)+((95350-59850)*0.22)+((59850-15700)*0.12)+(15700*0.1) 
    elif 231250<taxable_income<=578100:
        tax=((taxable_income-231250)*0.35)+((231250-182100)*0.32)+((182100-95350)*0.24)+((95350-59850)*0.22)+((59850-15700)*0.12)+(15700*0.1) 
    elif taxable_income>578100:
        tax=((taxable_income-578100)*0.37)+((578100-231250)*0.35)+((231250-182100)*0.32)+((182100-95350)*0.24)+((95350-59850)*0.22)+((59850-15700)*0.12)+(15700*0.1) 
elif marital_status=="Married filling Jointly":
    if taxable_income<=22000:
        tax=(taxable_income*0.1)
    elif 22000<taxable_income<=89450:
        tax=((taxable_income-22000)*0.12)+(22000*0.1)
    elif 89450<taxable_income<=190750:
        tax=((taxable_income-89450)*0.22)+((89450-22000)*0.12)+(22000*0.1)
    elif 190750<taxable_income<=364200:
        tax=((taxable_income-190750)*0.24)+((190750-89450)*0.22)+((89450-22000)*0.12)+(22000*0.1)    
    elif 364200<taxable_income<=462500:
        tax=((taxable_income-364200)*0.32)+((364200-190750)*0.24)+((190750-89450)*0.22)+((89450-22000)*0.12)+(22000*0.1) 
    elif 462500<taxable_income<=693750:
        tax=((taxable_income-462500)*0.35)+((462500-364200)*0.32)+((364200-190750)*0.24)+((190750-89450)*0.22)+((89450-22000)*0.12)+(22000*0.1) 
    elif taxable_income>693750:
        tax=((taxable_income-693750)*0.37)+((693750-462500)*0.35)+((462500-364200)*0.32)+((364200-190750)*0.24)+((190750-89450)*0.22)+((89450-22000)*0.12)+(22000*0.1) 
print("The tax payable is $%.2f"%tax,".",sep="")