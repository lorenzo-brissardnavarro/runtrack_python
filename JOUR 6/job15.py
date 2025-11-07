L = [22.4, 4.0, 16.22, 9.10, 11.00, 12.22, 14.20, 5.20, 17.50]

len_liste = 0
for nb in L:
    len_liste+=1

def convertir(liste):
    for i in range(len_liste):
        liste[i] = int(liste[i])
    return liste

def ordre_croissant(liste):
    for i in range (1 , len_liste):
        for k in range(i , 0 , -1) :
            if liste[k] < liste[k-1]:
                nb = liste[k]
                liste[k] = liste[k-1]
                liste[k-1] = nb
    return liste

print(ordre_croissant(convertir(L)))

