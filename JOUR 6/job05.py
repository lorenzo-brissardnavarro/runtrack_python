L = []
for i in range(1,6):
    L.append(i)
print(L)

def affiche_valeur(liste):
    print(liste[1])

def remplacer_valeur(liste):
    liste[3] = liste[2]+liste[4]
    print(liste)

def derniere_valeur(liste):
    print(liste[len(liste)-1]) #ou print(liste[-1])

affiche_valeur(L)
remplacer_valeur(L)
derniere_valeur(L)

