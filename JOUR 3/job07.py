chaine = "abcdefghijklmnopqrstuvwxyz"
for k in range(1, 35, 2):
    if k <= len(chaine):
        print(chaine[0:k])
    else:
        print(f"{chaine[0:k]}{chaine[0:k-len(chaine)]}")

