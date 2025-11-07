liste_pair = []
liste_impair = []
for i in range(1,31):
    if i % 2 == 0:
        liste_pair.append(i)
    else:
        liste_impair.append(i)
print(f"Liste des nombres pairs : {liste_pair}\n Liste des nombres impairs : {liste_impair}")
