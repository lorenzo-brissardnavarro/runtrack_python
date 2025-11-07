def draw_ligne_triangle(height, extremity):
    ligne = ""
    for i in range(0, height-extremity):
        ligne+= " "
    ligne+= "/"
    if extremity == height-1 :
        for k in range(extremity*2):
            ligne+= "_"
    else:
        for k in range(extremity*2):
            ligne+= " "
    ligne+="\\"
    for i in range(0, height-extremity):
        ligne+= " "
    print(ligne)

def draw_triangle(height):
    for i in range(height):
        draw_ligne_triangle(height, i)

draw_triangle(25)

