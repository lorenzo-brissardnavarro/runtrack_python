n = int(input("Entrez un entier supérieur à zéro (N) : "))
for k in range(1, n+1):
    print("\nTable de multiplication de " + str(k))
    for i in range(1, 11):
        print(str(k) + " X " + str(i) + " = " + str(k*i))
