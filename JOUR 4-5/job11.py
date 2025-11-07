def time_to_text(nb):
    heures = nb//60
    minutes = nb%60
    print(f"{heures} heure(s) et {minutes} minute(s)")

nb = int(input("Choisissez le nombre de minutes : "))
time_to_text(nb)
