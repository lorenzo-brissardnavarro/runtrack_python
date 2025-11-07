L = [8, 24, 27, 48, 2,16, 9, 102, 7, 84, 91]

def produit(liste):
    total = 1
    for nb in liste:
        if 25 <= nb <= 90:
            total *= nb
    print(f"le produit de toutes les valeurs comprises entre 25 et 90 est : {total}.")

produit(L)

