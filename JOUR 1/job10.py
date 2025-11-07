montant_initial = int(input("Saisissez le montant initial de votre investissement : "))
taux_rendement = float(input("Saisissez le taux de rendement : "))
gain = montant_initial * taux_rendement
print(f'Avec un montant initial de {montant_initial} euros et un taux de rendement de {taux_rendement}, le gain annuel est de {round(gain,2)} euros')
montant_initial = montant_initial + 5000
taux_rendement = taux_rendement + 0.02
gain = montant_initial * taux_rendement
print(f'Après une augmentation de 5000 euros et de 2%, le capital est désormais de {montant_initial}, le taux est de {round(taux_rendement,3)} et le gain annuel est de {round(gain,2)} euros')
montant_initial = montant_initial * 0.90
taux_rendement = taux_rendement - 0.01
gain = montant_initial * taux_rendement
print(f'Après une diminution de 10% du capital et de 1% du rendement, le capital est désormais de {montant_initial}, le taux est de {round(taux_rendement,3)} et le gain annuel est de {round(gain,2)} euros')
