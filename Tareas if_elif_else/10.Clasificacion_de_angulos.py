print("-"*75)
print("""Este programa te ayudara a identificar la
clasificacion de los angulos""")
print("-"*75)

angulo = int(input("Ingrese el valor del angulo: "))

if angulo == 180:
    print("Su angulo es llano.")
elif angulo > 90:
    print("Su angulo es obtuso.")
elif angulo == 90:
    print("Su angulo es recto.")
elif angulo < 90:
    print("Su angulo es agudo.")
