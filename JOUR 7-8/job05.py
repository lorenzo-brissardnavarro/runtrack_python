def distance_gardien(nb_marches, hauteur):
    hauteur_m = hauteur / 100
    distance = round(nb_marches * hauteur_m * 70,2)
    print(f"Pour {nb_marches} marches de {hauteur} cm, le gardien parcourt {distance} m par semaine.")

distance_gardien(320, 21)

