import random

couleurs = ["R", "V", "B", "J", "M", "O"]

def choix_combinaison_ordi():
    combinaison_ordi = []
    for i in range(3):
        combinaison_ordi.append(random.choice(couleurs))
    return combinaison_ordi

def choix_combinaison_joueur(liste_ordi):
    saisie_valide = False

    while not saisie_valide:
        combinaison_joueur = input("Choisissez 3 couleurs (séparées par un espace) : ").upper().split()

        if len(combinaison_joueur) != len(liste_ordi):
            print(f"Il faut exactement {len(liste_ordi)} couleurs.")
            continue

        saisie_valide = True
        for element in combinaison_joueur:
            if element not in couleurs:
                print(f"Merci de choisir parmi {couleurs}")
                saisie_valide = False 
                break

    print(f"Votre proposition : {combinaison_joueur}")
    return combinaison_joueur

def verification(liste_ordi, liste_joueur):
    placement_correct = 0
    mauvais_placement = 0

    copie_ordi = liste_ordi.copy()
    copie_joueur = liste_joueur.copy()

    for i in range(len(liste_ordi)):
        if copie_joueur[i] == copie_ordi[i]:
            placement_correct += 1
            copie_ordi[i] = None
            copie_joueur[i] = None

    for couleur in copie_joueur:
        if couleur != None and couleur in copie_ordi:
            mauvais_placement += 1
            copie_ordi[copie_ordi.index(couleur)] = None

    print(f"Pions bien placés : {placement_correct}")
    print(f"Pions mal placés : {mauvais_placement}")

    return placement_correct == len(liste_ordi)

def fonctionnement_jeu():
    print("Bienvenue dans le jeu du Mastermind !")
    combinaison_ordi = choix_combinaison_ordi()
    nb_essais = 1
    while nb_essais <= 10:
        print(f"\nEssai n°{nb_essais}")
        combinaison_joueur = choix_combinaison_joueur(combinaison_ordi)
        gagne = verification(combinaison_ordi, combinaison_joueur)
        if gagne:
            print(f"Bravo ! Vous avez gagné en {nb_essais} essai(s) !")
            break
        nb_essais += 1
    else:
        print(f"Malheureusement vous n'avez pas trouvé la bonne combinaison qui était : {combinaison_ordi}")

fonctionnement_jeu()