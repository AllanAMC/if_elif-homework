print("-"*75)
print("Este programa solicitara la calificacion y evaluara\ntomando como minimo 60")
print("-"*75)

nota = int(input("Ingrese su calificacion: "))
if nota > 100 or nota < 0:
    print("Error: calificacion fuera del rango definido.")
elif nota >= 60:
    print("Usted aprobó.")
elif nota < 60:
    print("Usted reprobó.")
else:
    print("Caracter incorrecto.")
