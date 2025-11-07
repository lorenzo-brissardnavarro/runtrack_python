nom = "poignée de porte"
prix = 9.90
quantite = 20
print(f'Nous vendons une {nom}, au prix de {prix} euros et il y a {quantite} exemplaire(s) disponible(s)')
nb_achat = int(input("Combien de produits voulez-vous acheter ? "))
quantite = quantite - nb_achat
if quantite < 0:
    quantite = 0
print(f'Après votre achat, il reste {quantite} poignée(s) en vente.')
prix = prix * 1.10
print(f'Après inflation et achat, nous vendons une {nom}, au prix de {prix} euros et il y a {quantite} exemplaire(s) disponible(s)')
