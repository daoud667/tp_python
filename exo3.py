print("-----------CREATION DE MOT DE PASSE------------")

cpt = 0
verif = False

while cpt < 3 and verif == False:
    motDePasse = input("Entrer un mot de passe : ")

    erreurs = 0

    if len(motDePasse) < 8:
        print("ERREUR : Le mot de passe doit contenir au moins 8 caracteres.")
        erreurs += 1

    if not any(c.isdigit() for c in motDePasse):
        print("ERREUR : Le mot de passe doit contenir au moins un chiffre.")
        erreurs += 1

    if not any(c.isupper for c in motDePasse):
        print("ERREUR : Le mot de passe doit contenir au moins une majuscule.")
        erreurs += 1

    if erreurs == 0:
        verif = True
        print("Mot de passe accepté !")
    else:
        cpt += 1
        print(f"Tentative ratée. Il vous reste {3 - cpt} tentative(s).")
        print()

if cpt == 3:
    print("Nombre de tentatives dépassé. Déconnexion.")
