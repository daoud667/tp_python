prix = 10000
personne = []
reduction = 0
nvPrix = []
n = int(input("Combien de personnes y a t il dans votre groupe ? "))
for i in range(n):
    personne.append(int(input(f"Quel est l'age de la personne {i+1} ?")))

for j in range(n):
    if personne[j] < 18:
        reduction = 0.5
        nvPrix.append (reduction * prix)
    elif personne[j] >= 18 and personne[j] < 26:
        reduction = 0.3
        nvPrix.append (reduction * prix)
    elif personne[j] >= 26 and personne[j] < 65:
        reduction = 0.1
        nvPrix.append (reduction * prix)
    else:
        reduction = 0.4
        nvPrix.append (reduction * prix)

prTotal = sum(nvPrix)

print(f"Le prix total pour votre groupe est : {prTotal}")
