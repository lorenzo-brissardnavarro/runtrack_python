import random
liste_tri = []
for i in range(7):
    liste_tri.append(random.randint(0, 100))
print(f"Liste avant tri : {liste_tri}")

def tri_adjacent(liste):
    compteur = 0
    for k in range(len(liste)):
        for i in range(1,len(liste)-k):
            if liste[i] < liste[i-1]:
                liste[i], liste[i-1] = liste[i-1], liste[i]
            compteur +=1
    print(f"Liste après le tri :{liste}\nNombre total de coups nécessaires : {compteur}")

tri_adjacent(liste_tri)