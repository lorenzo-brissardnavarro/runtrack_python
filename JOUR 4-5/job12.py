def chaine_inversee(chaine):
    nouvelle_chaine = ""
    for lettre in chaine:
        nouvelle_chaine = lettre + nouvelle_chaine
    return nouvelle_chaine

print(chaine_inversee("nikana"))
print(chaine_inversee("ceci est une chaine"))