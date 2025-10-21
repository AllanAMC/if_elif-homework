print("-"*75)
print("""Este programa te ayudara a identificar el dia.
Ingrese un numero del 1 al 7""")
print("-"*75)

while True:

    numero = input("Ingrese el numero: ")

    if numero == "1":
        print("Es lunes!")
    elif numero == "2":
        print("Es martes!")
    elif numero == "3":
        print("Es miercoles!")
    elif numero == "4":
        print("Es jueves!")
    elif numero == "5":
        print("Es viernes!")
    elif numero == "6":
        print("Es sabado!!")
    elif numero == "7":
        print("Es domingo!!")
    else:
        print("El numero esta fuera de rango.")
        continue
    break
