L = [8, 24, 27, 48, 2,16, 9, 102, 7, 84, 91]

def min_et_max(liste):
    min = liste[0]
    max = liste[0]
    for nb in liste:
        if nb > max:
            max = nb
        if nb < min:
            min = nb
    print(f"La valeur max est : {max}")
    print(f"La valeur min est : {min}")

min_et_max(L)

