L = [8, 24,48,2,16]

def compte_multiple(liste):
    compteur = 0
    for nb in liste:
        if nb % 3 == 0:
            compteur+=1
    return compteur

print(f"Il y a {compte_multiple(L)} multiples de 3 dans la liste")
