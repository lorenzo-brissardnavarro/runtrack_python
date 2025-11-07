L = []
for i in range(1,6):
    L.append(i)
print(L)

def echange(liste):
    dern_valeur = liste[-1]
    liste[-1] = liste[0]
    liste[0] = dern_valeur
    print(liste)

echange(L)

