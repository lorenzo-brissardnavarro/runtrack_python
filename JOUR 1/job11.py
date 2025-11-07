chaine = input("Saisissez une chaine de caractères : ")
presence_e = False
for lettre in chaine:
    if lettre == "e":
        presence_e = True
        break
if presence_e == True:
    print(f'La chaine de caractères {chaine} contient bien un "e".')
else:
    print(f'La chaine de caractères {chaine} ne contient pas de "e".')
