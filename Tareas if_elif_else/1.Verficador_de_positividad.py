print("-"*75)
print("""Con este programa verificaras si un numero es positivo,
negativo o si es cero.""")
print("-"*75)

numero = int(input("Ingrese el numero a verificar: "))

if numero > 0 and numero % 2 == 0:
    print("Su numero es positivo. ademas es par.")
elif numero > 0:
    print("Su numero es positivo.")
elif numero < 0 and numero % 2 == 0:
    print("Su numero es negativo, ademas es par.")
elif numero < 0:
    print("Su numero es negativo.")
else:
    print("Su numero es cero.")
