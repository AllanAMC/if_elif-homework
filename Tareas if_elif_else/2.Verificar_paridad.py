print("-"*75)
print("Este programa verificara la paridad del\nnumero ingresado")
print("-"*75)

while True:

    numero = int(input("Ingrese el numero a veficar: "))

    if numero == 0:
        print("Su numero es cero.")
    elif numero % 2 == 0:
        print(f"El numero {numero}, es par")
    elif numero % 2 != 0:
        print(f"El numero {numero}, es impar")
