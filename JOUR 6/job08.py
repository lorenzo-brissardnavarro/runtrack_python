L = [8, 24, 27, 48, 2,16, 9, 7, 84, 91]

def somme(liste):
    total = 0
    for nb in liste:
        if nb % 2 == 0:
            total += nb
    return total

print(f"Le total des nombres pairs est {somme(L)}")
