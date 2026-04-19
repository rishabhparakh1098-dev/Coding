from tabulate import tabulate
birthdays=[
    ["Ram","20 March"],
    ["Naman","4 March"],
    ["Vardhamaan","11 April"]
    ]
head = ["Name","Birthday"]
print(tabulate(birthdays,headers=head,tablefmt="grid"))