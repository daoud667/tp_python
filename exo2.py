nEmploye = int(input("Entrer le nombre d'employes : "))
employes = []

for i in range(nEmploye):
    nom = input(f"Entrer le nom de l'employe {i+1} : ")
    prenom = input(f"Entrer le prenom de l'employe {i+1} : ")
    anc = int(input(f"Entrer l'anciennete de l'employe {i+1} : "))
    salaire = float(input(f"Entrez le salaire de l'employe {i+1} : "))
    
    if anc < 2:
        prime = 0
    elif 2 <= anc < 6:
        prime = salaire * 0.05
    elif 6 <= anc < 11:
        prime = salaire * 0.1
    else:
        prime = salaire * 0.15

    salaireFinal = salaire + prime

    employes.append({
        "nom": nom,
        "prenom": prenom,
        "anciennete": anc,
        "salaire": salaire,
        "prime": prime,
        "salaire_final": salaireFinal
    })


for e in employes:
    print(f"{e['nom']} {e['prenom']} - Salaire final : {e['salaire_final']} FCFA (Prime : {e['prime']})")
