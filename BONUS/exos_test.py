liste_test = [1,2,3,4,5,6,7]

def inverser_liste(liste):
    extremite = len(liste)-1
    for i in range(len(liste)//2):
        liste[i], liste[extremite] = liste[extremite], liste[i]
        extremite -=1
print(inverser_liste(liste_test))

def grains_riz():
    nb_grains = 1
    for i in range(1,65):
        print(f"Nombre de grains de riz au jour {i} : {nb_grains} soit {nb_grains:.2e} en notation scientifique")
        nb_grains *=2

print(grains_riz())