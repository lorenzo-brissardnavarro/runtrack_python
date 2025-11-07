L = [10, 20, 30, 20, 10, 50, 60, 40, 80, 50, 40]
liste_sans_doublons = []

def doublons(liste):
    for nb in L:
        if not nb in liste_sans_doublons:
            liste_sans_doublons.append(nb)
    return liste_sans_doublons

print(doublons(L))

L = list(set(L))
print(L)