def aliments_saison(type, saison):
    if type.lower() == "fruits" and saison.lower() == "hiver":
        print("orange, mandarine et kiwi")
    elif type.lower() == "fruits" and saison.lower() == "été":
        print("poire, fraise et cassis")
    elif type.lower() == "légume" and saison.lower() == "hiver":
        print("carotte, topinambour et endive")
    elif type.lower() == "légume" and saison.lower() == "été":
        print("artichaut, aubergine et navet")

aliments_saison("fruits","hiver")
aliments_saison("fruits","été")
aliments_saison("légume","hiver")
aliments_saison("légume","été")

