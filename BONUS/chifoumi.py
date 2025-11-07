import random
choix = ["pierre", "feuille", "ciseaux"]
score_joueur = 0
score_ordi = 0
nb_points = int(input("Score à obtenir pour gagner : "))

while score_joueur < nb_points and score_ordi < nb_points:
    choix_joueur = input("Quel coup choisissez-vous ? ")
    choix_ordi = random.choice(choix)
    while choix_joueur not in choix:
        print("Coup invalide ! Merci de saisir un autre coup")
    print(f"Choix de l'ordi : {choix_ordi}\nVotre choix : {choix_joueur}")
    if choix_joueur == choix_ordi:
        print("Egalité sur cette manche")
    elif (choix_joueur == "pierre" and choix_ordi =="ciseaux") or (choix_joueur == "feuille" and choix_ordi =="pierre") or (choix_joueur == "ciseaux" and choix_ordi =="feuille"):
        score_joueur+=1
        print("Vous avez remporté la manche !")
    else:
        score_ordi+=1
        print("L'ordinateur a remporté la manche !")

if score_joueur == nb_points:
    print(f"\033[1;32mBravo, vous avez gagné la partie !\nScore final : {score_joueur} à {score_ordi}\033[0m")
else:
    print(f"\033[1;31mL'ordinateur vous a battu !\nScore final : {score_joueur} à {score_ordi}\033[0m")
