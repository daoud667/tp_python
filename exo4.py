import sys

solde = 1000000.0
op = True

while op:
    print("-----Bienvenue sur le Distributeur-----")
    print("1- Verifier le solde")
    print("2- Depot d'argent")
    print("3- Retrait d'argent")
    print("4- Quitter")
    choix = int(input("Quelle action souhaitez-vous effectuer ? : "))
    match choix:
        case 1:
            print(f"Votre solde est de {solde} UM")
        case 2:
            depot = float(input("Combien souhaitez-vous deposer ? : "))
            solde += depot
            print(f"Merci! votre nouveau solde est de {solde} UM")
        case 3:
            retrait = float(input("Combien souhaitez-vous retirer ? : "))
            if solde >= retrait:
                solde -= retrait
                print(f"Retrait accorde ! Votre nouveau solde est {solde} UM")
            else:
                print(f"Retrait non accorde ! Votre solde est insuffisant.")

        case 4:
            print("Merci a la prochaine ; ) ... Deconnexion")
            sys.exit()

        case _:
            print("Choix invalide: ")