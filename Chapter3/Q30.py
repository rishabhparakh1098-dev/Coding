country_name=input("Enter the name of the country: ")
if country_name=="Etats-Unis" or country_name=="Pays-Bas":
    French_name="les "+country_name
elif country_name.startswith("A")==True or country_name.startswith("E")==True or country_name.startswith("I")==True or country_name.startswith("O")==True or country_name.startswith("U")==True:
    French_name="l'"+country_name
elif country_name.endswith("e")==True and country_name!="Bezile" and country_name!="Cambodge" and country_name!="Mexique" and country_name!="Mozambique" and country_name!="Zaire" and country_name!="Zimbabwe":
    French_name="la "+country_name
else:
    French_name="le "+country_name
print("The French name is ",French_name,".",sep="")