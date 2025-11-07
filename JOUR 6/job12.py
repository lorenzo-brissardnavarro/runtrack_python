L = [5, 8, 2, 4, 10, 1]
len_liste = 0
for nb in L:
    len_liste+=1

def ordre_croissant(liste):
    for i in range (1 , len_liste):
        for k in range(i , 0 , -1) :
            if liste[k] < liste[k-1]:
                nb = liste[k]
                liste[k] = liste[k-1]
                liste[k-1] = nb
    return liste

print(ordre_croissant(L))

def ordre_croissant2(liste):
    for i in range(len_liste-1):
        for k in range(len_liste-1):
            if liste[k] > liste[k+1]:
                nb = liste[k]
                liste[k] = liste[k+1]
                liste[k+1] = nb
    return liste

print(ordre_croissant2(L))

