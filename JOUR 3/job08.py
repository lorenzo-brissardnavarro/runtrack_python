def est_equilateral(tableau):
    if tableau[0] == tableau[1] and tableau[1] == tableau[2]:
        print(f"Ce triangle est équilatéral")

def est_isocele(tableau):
    if tableau[0] == tableau[1] or tableau[1] == tableau[2] or tableau[0] == tableau[2]:
        print(f"Ce triangle est isocèle")

def est_rectangle(tableau):
    if round(tableau[2]**2) == round(tableau[0]**2 + tableau[1]**2):
        print(f"Ce triangle est rectangle")

def est_quelconque(tableau):
    if (tableau[0] != tableau[1] and tableau[1] != tableau[2] and tableau[0] != tableau[2]) and round(tableau[2]**2) != round(tableau[0]**2 + tableau[1]**2):
        print(f"Ce triangle est quelconque")

liste_longueurs = []
for i in range(1,4):
    valeur = float(input(f"Choisissez la longueur {i} : "))
    liste_longueurs.append(valeur)
liste_longueurs.sort()
if liste_longueurs[0] + liste_longueurs[1] > liste_longueurs[2]:
    print(f"Il est possible de construire ce triangle")
    est_isocele(liste_longueurs)
    est_equilateral(liste_longueurs)
    est_rectangle(liste_longueurs)
    est_quelconque(liste_longueurs)
else:
    print(f"Aucun triangle ne peut être construit avec ces mesures")



