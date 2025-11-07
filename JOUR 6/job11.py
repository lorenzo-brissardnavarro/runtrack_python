L = [7, 11, 42, 39, 2]

def incrementer(liste):
    print(f"La liste actuelle est : {liste}")
    for i in range(len(liste)):
        liste[i] = liste[i]+1
    print(f"La liste après incrémentation est {liste}")

incrementer(L)

