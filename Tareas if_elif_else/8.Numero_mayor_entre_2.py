print("-"*75)
print("""Este programa te ayudara a saber que numero es
mayor entre dos""")
print("-"*75)

while True:

    try:

        numero1 = int(input("Ingrese el primer numero: "))
        numero2 = int(input("Ingrese el segundo numero: "))
    except ValueError:
        print("Debes ingresar un valor numerico")
        continue
    if numero1 == numero2:
        print("Los numeros son iguales.")
    elif numero1 != numero2:
        print(f"El numero mayor es {max(numero1, numero2)}")
        break
