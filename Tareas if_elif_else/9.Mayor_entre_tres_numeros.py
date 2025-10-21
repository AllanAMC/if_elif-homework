print("-"*75)
print("""Este programa te ayudara a saber que numero es
mayor entre tres""")
print("-"*75)
while True:

    try:
        numero1 = int(input("Ingrese el primer numero: "))
        numero2 = int(input("Ingrese el segundo numero: "))
        numero3 = int(input("Ingrese el tercero numero: "))

        if numero1 == numero2 == numero3:
            print("Los numeros son iguales.")
        else:
            print(f"El numero mayor es {max(numero1, numero2, numero3)}")
    except ValueError:
        print("Ingrese un valor numerico")
        continue
    break
