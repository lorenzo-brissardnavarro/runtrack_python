def moyenne(note1,note2,note3):
    moyenne_etudiant = round((note1+note2+note3)/3,2)
    print(f"Votre moyenne est de {moyenne_etudiant}")
    if 15 <= moyenne_etudiant <= 20:
        print("Très bon élève !")
    elif 10 <= moyenne_etudiant < 15:
        print("Bon élève !")
    elif 8 <= moyenne_etudiant < 10:
        print("Elève moyen")
    elif 0 <= moyenne_etudiant < 8:
        print("Elève devant faire des efforts")

valeur1 = float(input(f"Saisissez votre première note : "))
valeur2 = float(input(f"Saisissez votre deuxième note : "))
valeur3 = float(input(f"Saisissez votre troisième note : "))
moyenne(valeur1,valeur2,valeur3)

