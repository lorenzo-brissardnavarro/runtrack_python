def draw_tapis(n):
    ligne = ""
    ligne+= "+"
    for i in range(n+1):
        ligne+= "-"
    ligne+= "+"
    print(ligne)
    for i in range(n+1,0,-1):
        draw_motif_tapis(n,i)
    print(ligne)

def draw_motif_tapis(n,i):
    ligne = ""
    ligne+= "|"
    for j in range(i-1):
        ligne+= "#"
    ligne+= " "
    for k in range(n-(i-1)):
        ligne+= "#"
    ligne+= "|"
    print(ligne)

draw_tapis(10)

