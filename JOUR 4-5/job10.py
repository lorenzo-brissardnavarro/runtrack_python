def parite(nombre):
    if nombre % 2 == 0:
        print(f"Le nombre {nombre} est pair")
    else:
        print(f"Le nombre {nombre} est impair")

nombre = -1
while nombre < 0:
    try:
        nombre = int(input("Choisissez un nombre entier et positif : "))
        if nombre < 0:
            print("Attention, le nombre doit être positif !")
    except ValueError:
        print("Attention, le nombre n'est pas un entier !")
parite(nombre)


