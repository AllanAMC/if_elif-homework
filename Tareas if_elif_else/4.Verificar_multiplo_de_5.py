print("-"*75)
print("Este programa verificara si el numero\ningresado es multiplo de 5")
print("-"*75)

numero = int(input("Ingrese el numero: "))
if numero % 5 == 0:
    print("Su numero es multiplo de 5.")
elif numero % 5 != 0:
    print("Su numero no es multiplo de 5.")
