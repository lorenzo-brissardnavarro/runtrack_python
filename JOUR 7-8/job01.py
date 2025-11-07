def draw_ligne(width, height, extremity):
    ligne = "|"
    if extremity != 0 and extremity != height-1:
        for i in range(width-2):
            ligne+= " "
    else:
        for i in range(width-2):
            ligne+= "-"
    ligne+= "|"
    print(ligne)

def draw_rectangle(width, height):
    for i in range(height):
        draw_ligne(width, height, i)

draw_rectangle(10,6)

