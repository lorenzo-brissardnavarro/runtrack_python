import random
liste_notes = []
for i in range(8):
    liste_notes.append(random.randint(0, 100))
print(f"Liste de départ : {liste_notes}")

def note_maths(liste):
    nouvelle_liste = []
    for note in liste:
        multiple = note
        while multiple % 5 != 0:
            multiple +=1
        if multiple - note > 2:
            nouvelle_liste.append(note)
        else:
            nouvelle_liste.append(multiple)
    return nouvelle_liste

def resultat_test(liste):
    liste_reussite = []
    liste_echec = []
    for note in liste:
        if note < 40:
            liste_echec.append(note)
        else:
            liste_reussite.append(note)
    print(f"Examens réussis : {liste_reussite}\nExamens ratés : {liste_echec}")

print(f"Liste d'arrivée : {note_maths(liste_notes)}")
resultat_test(note_maths(liste_notes))

