print("-"*75)
print("Este programa evaluara el tiempo actual por medio\n de la hora ingresada. (Formato 24h)")
print("-"*75)

hora = int(input("Ingrese la hora: "))

if hora >= 0 and hora <= 5:
    print("Es de madrugada.")
elif hora >= 6 and hora <= 11:
    print("Es de mañana.")
elif hora >= 12 and hora <= 17:
    print("Es de tarde.")
elif hora >= 18 and hora <= 23:
    print("Es de noche.")
else:
    print("La hora es invalida.")
