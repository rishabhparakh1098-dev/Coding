from tabulate import tabulate
phrases = [
    ['Good Morning.', 'Suprabhat.'],
    ['It is a pleasure to meet you.','Aapse milke achcha laga.'],
    ['Please call me tommorow.', 'Kal hume call kar dijiyega.'],
    ['Have a nice day!', 'Aapka din mangalmaye ho!']
]
head=['List of Phrases to Translate', 'Translated Phrases']
print(tabulate(phrases,headers=head,tablefmt="grid"))